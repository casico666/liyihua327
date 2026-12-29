#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
IPTV live-source collector, prober and playlist builder.

Stages
------
  fetch  : download every upstream playlist in SOURCES into ../src/
  probe  : parse all local playlists, de-duplicate URLs, then probe each URL
           concurrently (status code, TTFB, whether the payload is a real HLS
           playlist / real media bytes rather than an HTML error page), and for
           HLS also resolve the variant playlist down to the first media segment.
           Results are written incrementally to ../work/results.json so the run
           is resumable.
  build  : from results, keep the sources that actually work and are fast,
           canonicalise channel names, pick the best线路 per channel, and write
           the dist/ playlists (m3u + txt + README).

Usage
-----
    python3 scripts/test_streams.py --stage all
    python3 scripts/test_streams.py --stage probe --conc 150 --ttfb 2500
    python3 scripts/test_streams.py --stage build

Notes
-----
The probe is run from a cloud host (see README) — it filters dead links and slow
hosts, it does not reproduce a mainland-China home connection.

Two lists are applied after every build / on `--stage priority`, bypassing the
probe result on purpose:
  HK_TW_PRIORITY     8 Hong-Kong/Taiwan channels pinned to domestic direct links
  LIUQ_CCTV_TARGETS  the whole 央视 group taken from LiuQ780/m3utv (Cavio's request)
"""

import argparse
import asyncio
import json
import os
import re
import socket
import sys
import subprocess
import time
from collections import defaultdict
from urllib.parse import urljoin, urlparse

import aiohttp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
WORK = os.path.join(ROOT, "work")
DIST = os.path.join(ROOT, "dist")

# ---------------------------------------------------------------------------
# upstream playlists: read from sources.json (see scripts/fetch_sources.py)
# ---------------------------------------------------------------------------
REGISTRY = os.path.join(ROOT, "sources.json")


def load_registry():
    with open(REGISTRY, encoding="utf-8") as f:
        return json.load(f)["repos"]

# ---------------------------------------------------------------------------
# channel canonicalisation
# ---------------------------------------------------------------------------
# value = (canonical id, display name, category, sub-group)
ALIASES = {}


def _alias(ids, canon, display, cat, sub):
    for i in ids:
        ALIASES[i] = (canon, display, cat, sub)


# ---- CCTV / 央视 ----
for n in range(1, 18):
    _alias({f"cctv{n}", f"cctv-{n}", f"cctv{n}综合" if n == 1 else f"cctv{n}"},
           f"cctv{n}", f"CCTV-{n}", "cn", "央视")
_alias({"cctv5+", "cctv5plus", "cctv5+"}, "cctv5p", "CCTV-5+ 体育赛事", "cn", "央视")
_alias({"cctv4k", "cctv-4k"}, "cctv4k", "CCTV-4K 超高清", "cn", "央视")
_alias({"cctv8k"}, "cctv8k", "CCTV-8K", "cn", "央视")
_alias({"cctv16", "cctv16奥林匹克"}, "cctv16", "CCTV-16 奥林匹克", "cn", "央视")
# LiuQ780 没有、但 Cavio 要求保留的央视台：显式归到「央视」子组，
# 免得被 classify 当成未知 cn 台（sub=地方台）时撞上 160 条地方台上限而被挤掉。
_alias({"cctv文化精品", "文化精品", "cctv文化精品频道"},
       "cctv_culture", "CCTV文化精品", "cn", "央视")
_alias({"cgtn", "cgtn英语", "cgtn主频道"}, "cgtn", "CGTN", "intl", "中国国际")
_alias({"cgtn纪录", "cgtndocumentary"}, "cgtn_doc", "CGTN 纪录", "intl", "中国国际")
_alias({"cgtn法语", "cgtnfrancais", "cgtnfrench"}, "cgtn_fr", "CGTN 法语", "intl", "中国国际")
_alias({"cgtn西语", "cgtnespanol"}, "cgtn_es", "CGTN 西语", "intl", "中国国际")
_alias({"cgtn俄语", "cgtnrussian"}, "cgtn_ru", "CGTN 俄语", "intl", "中国国际")
_alias({"cgtn阿语", "cgtnarabic"}, "cgtn_ar", "CGTN 阿语", "intl", "中国国际")

# ---- 卫视 ----
SATELLITE = {
    "湖南卫视": ("hunan", "湖南卫视"), "浙江卫视": ("zhejiang", "浙江卫视"),
    "江苏卫视": ("jiangsu", "江苏卫视"), "东方卫视": ("dragon", "东方卫视"),
    "北京卫视": ("beijing", "北京卫视"), "深圳卫视": ("shenzhen", "深圳卫视"),
    "广东卫视": ("guangdong", "广东卫视"), "天津卫视": ("tianjin", "天津卫视"),
    "山东卫视": ("shandong", "山东卫视"), "安徽卫视": ("anhui", "安徽卫视"),
    "湖北卫视": ("hubei", "湖北卫视"), "四川卫视": ("sichuan", "四川卫视"),
    "河南卫视": ("henan", "河南卫视"), "河北卫视": ("hebei", "河北卫视"),
    "江西卫视": ("jiangxi", "江西卫视"), "辽宁卫视": ("liaoning", "辽宁卫视"),
    "黑龙江卫视": ("heilongjiang", "黑龙江卫视"), "吉林卫视": ("jilin", "吉林卫视"),
    "陕西卫视": ("shaanxi", "陕西卫视"), "山西卫视": ("shanxi", "山西卫视"),
    "广西卫视": ("guangxi", "广西卫视"), "云南卫视": ("yunnan", "云南卫视"),
    "贵州卫视": ("guizhou", "贵州卫视"), "甘肃卫视": ("gansu", "甘肃卫视"),
    "青海卫视": ("qinghai", "青海卫视"), "宁夏卫视": ("ningxia", "宁夏卫视"),
    "新疆卫视": ("xinjiang", "新疆卫视"), "西藏卫视": ("tibet", "西藏卫视"),
    "内蒙古卫视": ("neimenggu", "内蒙古卫视"), "海南卫视": ("hainan", "海南卫视"),
    "东南卫视": ("southeast", "东南卫视"), "重庆卫视": ("chongqing", "重庆卫视"),
    "厦门卫视": ("xiamen", "厦门卫视"), "海峡卫视": ("haixia", "海峡卫视"),
    "兵团卫视": ("bingtuan", "兵团卫视"), "延边卫视": ("yanbian", "延边卫视"),
    "农林卫视": ("nonglin", "农林卫视"), "三沙卫视": ("sansha", "三沙卫视"),
    "康巴卫视": ("kangba", "康巴卫视"), "安多卫视": ("anduo", "安多卫视"),
    "南方卫视": ("nanfang", "南方卫视"), "嘉佳卡通": ("jiajia", "嘉佳卡通"),
    "金鹰卡通": ("jinying", "金鹰卡通"), "卡酷少儿": ("kaku", "卡酷少儿"),
    "优漫卡通": ("youman", "优漫卡通"), "哈哈炫动": ("haha", "哈哈炫动"),
    "山东教育卫视": ("sdjy", "山东教育卫视"),
}
for k, (cid, disp) in SATELLITE.items():
    _alias({k, k.replace("卫视", ""), k.replace("卫视", "tv")}, cid, disp, "cn", "卫视")

# ---- 港澳台 ----
_alias({"翡翠台", "jade", "tvbjade", "无线翡翠台", "tvb翡翠台"}, "tvb_jade", "翡翠台 (TVB)", "hktw", "香港")
_alias({"明珠台", "pearl", "tvbpearl", "无线明珠台"}, "tvb_pearl", "明珠台 (TVB)", "hktw", "香港")
_alias({"无线新闻台", "tvb新闻台", "tvbnews", "无线新闻", "tvb无线新闻"},
       "tvb_news", "无线新闻台", "hktw", "香港")
_alias({"无线财经资讯台", "tvbfinance", "无线财经"}, "tvb_finance", "无线财经资讯台", "hktw", "香港")
_alias({"tvbplus", "tvbplus明珠"}, "tvb_plus", "TVB Plus", "hktw", "香港")
# 2026-12-28 早：TVB經典台 2022-04-11 起改名「千禧經典台」（indevs /stream/live/tvbc/）
_alias({"tvb经典台", "tvb千禧经典", "tvb千禧經典", "千禧经典台", "千禧經典台", "tvb经典"},
       "tvb_classic", "TVB经典台", "hktw", "香港")
_alias({"凤凰卫视中文台", "凤凰中文", "phoenixtv", "凤凰卫视"}, "phoenix_cn", "凤凰卫视中文台", "hktw", "香港")
_alias({"凤凰卫视资讯台", "凤凰资讯", "phoenixinfo"}, "phoenix_info", "凤凰卫视资讯台", "hktw", "香港")
_alias({"凤凰卫视香港台", "凤凰香港", "phoenixhk"}, "phoenix_hk", "凤凰卫视香港台", "hktw", "香港")
_alias({"viutv", "viu tv", "viutv99"}, "viutv", "ViuTV", "hktw", "香港")
_alias({"viutv6", "viutv6台", "viutvsix"}, "viutv6", "ViuTVsix", "hktw", "香港")  # 2026-12-27 晚增 viutvsix：wnhhh「ViuTVsix」之前被归到 viutv（ViuTV 第 2 路错播 ViuTVsix）
_alias({"hoytv", "hoy77", "香港开电视", "开电视"}, "hoy", "HOY TV (77)", "hktw", "香港")
_alias({"hoyi", "hoy76", "hoyinfotainment"}, "hoy_i", "HOY IBC (76)", "hktw", "香港")
_alias({"rthk31", "港台31"}, "rthk31", "RTHK 31", "hktw", "香港")
_alias({"rthk32", "港台32"}, "rthk32", "RTHK 32", "hktw", "香港")
_alias({"rthk33", "港台33"}, "rthk33", "RTHK 33", "hktw", "香港")
_alias({"rthk34", "港台34"}, "rthk34", "RTHK 34", "hktw", "香港")
# 2026-12-22 晚：Now新聞台 被 raymondchanzip-cell/IPTV-Auto-Update 的 cn 文件提示误归大陆，
# 这里显式归港澳台（之前只有 losaikit 等 hk 文件里的同名条目被归对）。
_alias({"now新聞台", "now新闻台", "now新聞", "now新闻", "nownews"},
       "now_news", "Now新聞台", "hktw", "香港")
_alias({"澳视澳门", "澳门澳视", "tdm", "澳视"}, "tdm", "澳视澳门", "hktw", "澳门")
_alias({"澳门莲花", "莲花卫视", "lotus"}, "lotus", "澳门莲花卫视", "hktw", "澳门")
_alias({"中天新闻", "ctinews", "中天新闻台"}, "cti_news", "中天新闻台", "hktw", "台湾")
_alias({"中天综合", "cti"}, "cti", "中天综合台", "hktw", "台湾")
_alias({"东森新闻", "ebcnews"}, "ebc_news", "东森新闻台", "hktw", "台湾")
_alias({"东森财经", "ebcfinance"}, "ebc_fin", "东森财经新闻台", "hktw", "台湾")
_alias({"三立新闻", "setnews"}, "set_news", "三立新闻台", "hktw", "台湾")
_alias({"三立台湾", "settaiwan"}, "set_tw", "三立台湾台", "hktw", "台湾")
_alias({"民视新闻", "ftvnews", "民视新闻台", "民視新聞台", "民視新聞"},
       "ftv_news", "民视新闻台", "hktw", "台湾")
# 2026-12-14：繁体写法的民视各台（民視第一台 / 民視台灣台）原来各自成台，
# 和简体名重复出现；统一归到一个台，显示名用简体。
_alias({"民视第一台", "民視第一台", "民视一台", "民視一台"},
       "ftv_first", "民视第一台", "hktw", "台湾")
_alias({"民视台湾台", "民視台灣台", "民视台湾", "民視台灣"},
       "ftv_tw", "民视台湾台", "hktw", "台湾")
_alias({"民视", "ftv", "民视无线"}, "ftv", "民视无线台", "hktw", "台湾")
_alias({"台视", "ttv"}, "ttv", "台视", "hktw", "台湾")
_alias({"中视", "ctv"}, "ctv_tw", "中视", "hktw", "台湾")
_alias({"华视", "cts"}, "cts", "华视", "hktw", "台湾")
_alias({"公视", "pts", "公视主频"}, "pts", "公视", "hktw", "台湾")
_alias({"公视新闻", "ptsnews"}, "pts_news", "公视新闻", "hktw", "台湾")
_alias({"tvbs新闻", "tvbsnews"}, "tvbs_news", "TVBS 新闻台", "hktw", "台湾")
_alias({"tvbs", "tvbs欢乐台"}, "tvbs", "TVBS 欢乐台", "hktw", "台湾")
_alias({"tvbs亚洲台", "tvbs亞洲台", "tvbsasia"}, "tvbs_asia", "TVBS 亚洲台", "hktw", "台湾")
_alias({"年代新闻", "eranews"}, "era_news", "年代新闻台", "hktw", "台湾")
_alias({"非凡新闻", "ubnnews"}, "ubn_news", "非凡新闻台", "hktw", "台湾")
_alias({"纬来体育", "vlsports"}, "vl_sports", "纬来体育台", "hktw", "台湾")
_alias({"纬来日本", "vljapan"}, "vl_japan", "纬来日本台", "hktw", "台湾")
_alias({"东森幼幼", "yoyo"}, "yoyo", "东森幼幼台", "hktw", "台湾")
_alias({"卫视中文台", "startv"}, "star_ch", "卫视中文台", "hktw", "台湾")
_alias({"大爱", "daai"}, "daai", "大爱电视台", "hktw", "台湾")
_alias({"好消息", "goodtv", "好消息电视台"}, "goodtv", "好消息电视台", "hktw", "台湾")
_alias({"寰宇新闻", "globalnews"}, "global_news", "寰宇新闻台", "hktw", "台湾")
# 新唐人亚太台：官方 aplive200 直链（Cavio 2026-12-13 指定）。只认亚太台这一路，
# 新唐人中国版 / 美东 / 加拿大等是另外的台，不映射到这个名字上。
_alias({"新唐人亚太台", "新唐人亚太", "新唐人亚太电视台", "ntdtvasiapacific"},
       "ntd_aptv", "新唐人亚太台", "hktw", "台湾")
# 新唐人美东（纽约版 HD-NY，1080p）：Cavio 2026-12-13 指定单独成台、紧挨亚太台放。
# 上游 iptv-org 里它的名字是英文「NTD TV (1080p)」(tvg-id NTDTV.us@East)，
# 上面只认亚太台，所以这里必须单独映射，不能并进 ntd_aptv。
_alias({"新唐人美东", "新唐人美东台", "新唐人纽约", "ntd tv east", "ntdtv east",
        "ntdtveast", "ntdtvuseast"},
       "ntd_east", "新唐人美东", "hktw", "台湾")

# ---- international ----
_alias({"cnn", "cnn国际", "cnnnews"}, "cnn", "CNN International", "intl", "美国")
_alias({"cnnheadline", "cnn头条"}, "cnn_hl", "CNN Headline News", "intl", "美国")
_alias({"bloomberg", "bloombergtv", "彭博"}, "bloomberg", "Bloomberg TV", "intl", "美国")
_alias({"cnbc", "cnbc美国"}, "cnbc", "CNBC", "intl", "美国")
_alias({"cnbcasia", "cnbcasia"}, "cnbc_asia", "CNBC Asia", "intl", "新加坡")
_alias({"foxnews", "fox news"}, "fox_news", "Fox News", "intl", "美国")
_alias({"msnbc"}, "msnbc", "MSNBC", "intl", "美国")
_alias({"nbcnewsnow", "nbc news now"}, "nbc_news", "NBC News NOW", "intl", "美国")
_alias({"abcnews", "abc news live", "abcnews美国"}, "abc_news", "ABC News Live", "intl", "美国")
_alias({"cbsnews", "cbs news"}, "cbs_news", "CBS News", "intl", "美国")
_alias({"bbcnews", "bbcworldnews", "bbc世界新闻", "bbcnews台"}, "bbc_news", "BBC News", "intl", "英国")
_alias({"bbcone", "bbc1"}, "bbc_one", "BBC One", "intl", "英国")
_alias({"bbctwo", "bbc2"}, "bbc_two", "BBC Two", "intl", "英国")
_alias({"bbcworldservice", "bbc world service"}, "bbc_ws", "BBC World Service", "intl", "英国")
_alias({"skynews", "sky news"}, "sky_news", "Sky News", "intl", "英国")
_alias({"nhk", "nhkworld", "nhkworldjapan", "nhk国际"}, "nhk_world", "NHK World-Japan", "intl", "日本")
_alias({"nhk综合", "nhkg"}, "nhk_g", "NHK 综合", "intl", "日本")
_alias({"voa", "voatv", "voanews", "美国之音"}, "voa", "VOA", "intl", "美国")
_alias({"dwnews", "dwenglishnews"}, "dw", "DW English", "intl", "德国")
_alias({"cnninternational", "cnninternationalnorthamerica"}, "cnn", "CNN International", "intl", "美国")
_alias({"bbcnewschannel", "bbcnews24"}, "bbc_news", "BBC News", "intl", "英国")
_alias({"france24english", "france24en"}, "france24", "France 24 English", "intl", "法国")
_alias({"aljazeeraenglish", "ajeenglish"}, "aje", "Al Jazeera English", "intl", "卡塔尔")
_alias({"dw", "dwenglish", "德国之声"}, "dw", "DW English", "intl", "德国")
_alias({"aljazeera", "aljazeeraenglish", "半岛"}, "aje", "Al Jazeera English", "intl", "卡塔尔")
_alias({"france24", "france24english"}, "france24", "France 24 English", "intl", "法国")
_alias({"euronews", "euronewsenglish"}, "euronews", "Euronews", "intl", "欧洲")
_alias({"trtworld", "trt"}, "trt", "TRT World", "intl", "土耳其")
# 2026-12-28 晚增：TRT 2（土耳其娱乐台，停 2 日后 12-28 恢复可播；上游 yy-niuma 标「TRT2」）
_alias({"trt2", "trt 2"}, "trt2", "TRT 2", "intl", "土耳其")
_alias({"rt", "russia today"}, "rt", "RT", "intl", "俄罗斯")
_alias({"cna", "channelnewsasia"}, "cna", "CNA (Channel NewsAsia)", "intl", "新加坡")
_alias({"abcnews24", "abc australia", "abcnews澳大利亚"}, "abc_au", "ABC News 24 (AU)", "intl", "澳大利亚")
_alias({"sbs", "sbs世界"}, "sbs", "SBS World", "intl", "澳大利亚")
_alias({"tv5monde", "tv5"}, "tv5", "TV5Monde", "intl", "法国")
_alias({"arirang", "阿里郎"}, "arirang", "Arirang TV", "intl", "韩国")
_alias({"kbs world", "kbsworld"}, "kbs_world", "KBS World", "intl", "韩国")
_alias({"凤凰北美"}, "phoenix_us", "凤凰卫视美洲台", "intl", "香港")
_alias({"tvbanywhere", "tvb anywhere"}, "tvb_anywhere", "TVB Anywhere", "hktw", "香港")

INTL_KEYWORDS = [
    "cnn", "bbc", "nhk", "bloomberg", "al jazeera", "aljazeera", "dw ", "deutsche welle",
    "france24", "france 24", "cnbc", "sky news", "euronews", "msnbc", "fox news",
    "abc news", "cbs", "nbc", "trt", "rt ", "cna", "channel newsasia", "arirang",
    "kbs", "tv5", "cgtn", "abc australia", "sbs", "france", "italia", "rai",
]
HK_TW_KEYWORDS = [
    "翡翠", "明珠", "无线", "tvb", "香港", "港台", "澳门", "澳视", "澳視", "莲花", "蓮花",
    "台湾", "台灣", "中天", "东森", "東森", "三立", "民视", "民視", "台视", "台視",
    "华视", "華視", "中视", "中視", "公视", "公視", "tvbs", "非凡", "年代", "纬来",
    "緯來", "寰宇", "八大", "龙华", "龍華", "凤凰", "鳳凰", "hoy", "viutv", "rthk",
    "开电视", "開電視", "大爱", "大愛", "好消息", "东亚", "東亞", "龙祥", "龍祥",
    "靖天", "星卫", "星衛", "高点", "高點", "镜电视", "鏡電視", "客家", "原民",
]
CN_KEYWORDS = [
    "cctv", "央视", "央視", "卫视", "衛視", "cgtn", "湖南", "浙江", "江苏", "江蘇",
    "东方", "東方", "北京", "广东", "廣東", "深圳", "山东", "山東", "安徽", "湖北",
    "四川", "河南", "河北", "江西", "辽宁", "遼寧", "黑龙江", "黑龍江", "吉林", "陕西",
    "陝西", "山西", "广西", "廣西", "云南", "雲南", "贵州", "貴州", "甘肃", "甘肅",
    "青海", "宁夏", "寧夏", "新疆", "西藏", "内蒙古", "內蒙古", "海南", "东南", "東南",
    "重庆", "重慶", "厦门", "廈門", "海峡", "海峽", "兵团", "兵團", "延边", "延邊",
    "农林", "農林", "三沙", "康巴", "安多", "南方", "嘉佳", "金鹰", "金鷹", "卡酷",
    "优漫", "優漫", "哈哈", "chc", "cctv", "中国", "中國", "记录", "紀錄",
]

ENGLISH_CN = {
    "anhuitv": "anhui", "beijingtv": "beijing", "brtv": "beijing",
    "chongqingtv": "chongqing", "cqtv": "chongqing", "fujiantv": "fujian",
    "gansutv": "gansu", "guangdongtv": "guangdong", "gdtv": "guangdong",
    "guangxitv": "guangxi", "guizhoutv": "guizhou", "hainantv": "hainan",
    "hebeitv": "hebei", "heilongjiangtv": "heilongjiang", "henantv": "henan",
    "hubeitv": "hubei", "hunantv": "hunan", "jiangsuchtv": "jiangsu",
    "jiangtv": "jiangxi", "jiangxitv": "jiangxi", "jilintv": "jilin",
    "liaoningtv": "liaoning", "neimongoltv": "neimenggu",
    "innermongoliatv": "neimenggu", "ningxiatv": "ningxia",
    "qinghaitv": "qinghai", "shaanxitv": "shaanxi", "shandongtv": "shandong",
    "shanghaitv": "dragon", "dragontv": "dragon", "shanxitv": "shanxi",
    "sichuantv": "sichuan", "tianjintv": "tianjin", "tibettv": "tibet",
    "xizangtv": "tibet", "xinjiangtv": "xinjiang", "yunnantv": "yunnan",
    "zhejiangtv": "zhejiang", "shenzhentv": "shenzhen",
    "southeasttv": "southeast", "haixiatv": "haixia",
    "dragontvinternational": "dragon", "cctv4k超高清": "cctv4k",
}

NOISE_RE = re.compile(r"\[[^\]]*\]")
QUALITY_RE = re.compile(r"(?i)(\d{3,4}[pi]\b|\b4k\b|\b8k\b|\buhd\b|\bhd\b|\bsd\b|\bfhd\b|hevc|h\.?265|h\.?264)")
QUALITY_TAIL = re.compile(
    r"(?i)(1080p|720p|576p|480p|2160p|4k|8k|uhd|fhd|hd|sd|hq|"
    r"高清|超清|蓝光|藍光|标清|標清|高清版|超高清)$")


def norm(name: str) -> str:
    """normalise a channel name for alias lookup"""
    s = name.lower()
    s = s.replace("＋", "+").replace("（", "(").replace("）", ")")
    s = re.sub(r"\(.*?\)", "", s)
    s = re.sub(r"\[.*?\]", "", s)
    s = re.sub(r"[\s_\-·•\.\,，、\|/]+", "", s)
    s = re.sub(r"(高清|超清|蓝光|藍光|标清|標清|备用|備用|测试|測試)$", "", s)
    return s.strip()


CANON = {}
for _v in ALIASES.values():
    CANON.setdefault(_v[0], _v)


def _lookup(n: str):
    """exact alias, then strip quality suffixes, then longest-prefix match"""
    if n in ALIASES:
        return ALIASES[n]
    if n in ENGLISH_CN:
        return CANON.get(ENGLISH_CN[n])
    cand = n
    for _ in range(3):
        m = QUALITY_TAIL.sub("", cand)
        if m == cand:
            break
        cand = m
        if cand in ALIASES:
            return ALIASES[cand]
        if cand in ENGLISH_CN:
            return CANON.get(ENGLISH_CN[cand])
    for k, v in ALIASES.items():
        if len(k) >= 5 and n.startswith(k):
            return v
    return None


def file_hint(repo: str, path: str):
    """category implied by the upstream file when the channel name is unknown"""
    p, r = path.lower(), repo.lower()
    if repo == "iptv-org/iptv":
        code = path.rsplit("/", 1)[-1].split(".")[0]
        if code in ("hk", "tw", "mo"):
            return "hktw"
        if code.startswith("cn"):
            return "cn"
        return "intl"
    if r == "kf129378/iptv-playlist":
        return "hktw"
    if r == "titancar98/hk-iptv" and p.startswith("hk_"):
        return "hktw"
    if r == "losaikit0923-cyber/mylist.m3u" and p.startswith("hk"):
        return "hktw"
    if any(k in p for k in ("hongkong", "macao", "taiwan")):
        return "hktw"
    if any(k in p for k in ("global", "japan", "singapore", "russia")):
        return "intl"
    return "cn"


def classify(name: str, url: str, repo: str = "", path: str = ""):
    """-> (canon_id, display, category, subgroup)"""
    raw = name.strip()
    clean = NOISE_RE.sub("", raw).strip()
    n = norm(clean)
    hit = _lookup(n)
    if hit:
        return hit
    low = clean.lower()
    if any(k in low for k in HK_TW_KEYWORDS):
        return (f"x_{n}", clean, "hktw", "港澳台")
    if any(k in low for k in INTL_KEYWORDS):
        return (f"x_{n}", clean, "intl", "国际")
    if any(k in clean for k in CN_KEYWORDS):
        return (f"x_{n}", clean, "cn", "地方台")
    hint = file_hint(repo, path) if repo else None
    if hint == "cn" and not re.search(r"[\u4e00-\u9fff]", clean):
        # an ASCII-only name in a mixed playlist is almost always a foreign feed
        hint = "intl"
    if hint and n:
        sub = {"cn": "地方台", "hktw": "港澳台", "intl": "国际"}[hint]
        return (f"y_{hint}_{n}", clean, hint, sub)
    return (None, clean, None, None)  # unclassified -> dropped from dist


# ---------------------------------------------------------------------------
# playlist parsing
# ---------------------------------------------------------------------------
def parse_m3u(text: str):
    """yield (name, group, url, logo, source_attrs)"""
    out = []
    attrs = {}
    name = ""
    group = ""
    logo = ""
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("#EXTINF"):
            name = line.split(",", 1)[1].strip() if "," in line else ""
            g = re.search(r'group-title="([^"]*)"', line)
            group = g.group(1) if g else ""
            l = re.search(r'tvg-logo="([^"]*)"', line)
            logo = l.group(1) if l else ""
        elif line.startswith("#"):
            continue
        elif name:
            out.append((name, group, line, logo))
            name = ""
    return out


def parse_txt(text: str):
    """TVBox .txt : '分组,#genre#' followed by 'name,url'"""
    out = []
    group = ""
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.endswith(",#genre#"):
            group = line[:-8]
            continue
        if "," in line:
            name, url = line.split(",", 1)
            if url.startswith("http"):
                out.append((name.strip(), group, url.strip(), ""))
    return out


def load_entries():
    entries = []
    meta = {}
    for repo in load_registry():
        for f in repo["files"]:
            local = os.path.join(ROOT, f["local"])
            if not os.path.exists(local):
                continue
            with open(local, "r", encoding="utf-8", errors="ignore") as fh:
                text = fh.read()
            rows = parse_txt(text) if f.get("fmt") == "txt" else parse_m3u(text)
            meta[f["local"]] = {"repo": repo["repo"], "path": f["path"],
                                "url": f["url"], "stack": f.get("stack", "ipv4"),
                                "count": len(rows)}
            for name, group, u, logo in rows:
                entries.append({"name": name, "group": group, "url": u,
                                "logo": logo, "repo": repo["repo"],
                                "src": f["path"], "stack": f.get("stack", "ipv4")})
    return entries, meta


# ---------------------------------------------------------------------------
# probing
# ---------------------------------------------------------------------------
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
HDRS = {"User-Agent": UA, "Accept": "*/*"}
HTML_MARKERS = (b"<!doctype", b"<html", b"<head", b"<?xml", b"{\"", b"error")


def _is_playlist(b: bytes) -> bool:
    return b.lstrip()[:12].upper().startswith(b"#EXTM3U") or b"#EXTM3U" in b[:512]


def _looks_html(b: bytes, ctype: str) -> bool:
    if "html" in (ctype or "").lower():
        return True
    head = b[:400].lstrip().lower()
    return any(head.startswith(m) for m in (b"<!doctype", b"<html", b"<head"))


PLAYER_UA = "VLC/3.0.20 LibVLC/3.0.20"


async def _player_redirect_ok(session, url):
    """浏览器 UA 被防盗链 302 到 aad/add.mp4 的源，用播放器 UA 再看一次：
    302 目标是真流（非 .mp4）则 True，否则（仍 .mp4 / 空 Location / 出错）False。"""
    try:
        async with session.get(url, headers={"User-Agent": PLAYER_UA, "Accept": "*/*"},
                               allow_redirects=False,
                               timeout=aiohttp.ClientTimeout(total=8, connect=5,
                                                             sock_read=5)) as r:
            loc = r.headers.get("Location") or r.headers.get("location") or ""
            if r.status in (301, 302, 303, 307, 308) and loc:
                return not re.search(r"\.mp4(?:[?#]|$)", loc.lower())
            return False
    except Exception:  # noqa: BLE001
        return False


async def _get(session, url, read_bytes=65536, timeout_total=10):
    t0 = time.perf_counter()
    async with session.get(url, headers=HDRS, allow_redirects=True,
                           timeout=aiohttp.ClientTimeout(total=timeout_total,
                                                         connect=6, sock_read=8)) as r:
        ctype = r.headers.get("Content-Type", "")
        data = await r.content.read(read_bytes)
        ttfb = (time.perf_counter() - t0) * 1000
        return {"status": r.status, "ctype": ctype, "data": data,
                "ttfb_ms": round(ttfb), "final_url": str(r.url)}


async def _get_all(session, url, cap=2_000_000, timeout_total=20):
    # 2026-12-28 晚增：对流式大播放列表（如 TRT 2 一天长窗口的 EVENT 列表 792 KB）
    # 逐块读到 EOF，避免 _get(n) 提前返回半截。
    t0 = time.perf_counter()
    async with session.get(url, headers=HDRS, allow_redirects=True,
                           timeout=aiohttp.ClientTimeout(total=timeout_total,
                                                         connect=6, sock_read=10)) as r:
        ctype = r.headers.get("Content-Type", "")
        buf = []
        got = 0
        while got < cap:
            chunk = await r.content.read(min(65536, cap - got))
            if not chunk:
                break
            buf.append(chunk)
            got += len(chunk)
        data = b"".join(buf)
        ttfb = (time.perf_counter() - t0) * 1000
        return {"status": r.status, "ctype": ctype, "data": data,
                "ttfb_ms": round(ttfb), "final_url": str(r.url)}


def _pick_variant(text: str, base: str):
    """first variant URI of a master playlist"""
    lines = [l.strip() for l in text.splitlines()]
    for i, l in enumerate(lines):
        if l.startswith("#EXT-X-STREAM-INF"):
            for nxt in lines[i + 1:]:
                if nxt and not nxt.startswith("#"):
                    return urljoin(base, nxt)
    return None


def _first_segment(text: str, base: str):
    for l in text.splitlines():
        l = l.strip()
        if l and not l.startswith("#"):
            return urljoin(base, l)
    return None


def _last_segment(text: str, base: str):
    # 2026-12-28 晚增：TRT 2 的 EVENT 播放列表把一天前的老分片也列在最前（首个分片 404），
    # 真正的直播在列表末尾；首分片非 200 时回退到最后一个分片再判。
    for l in reversed(text.splitlines()):
        l = l.strip()
        if l and not l.startswith("#"):
            return urljoin(base, l)
    return None


# 占位流（2026-12-17 早间新增）：两类上游占位能拉到播放列表和分片，原 probe 会误判 ok。
#   epg.pw  全站转 nosignal：master 变体指向 files4.ott.pm/media/video/nosignal_h264/playlist.m3u8
#   yang-1989 的 VOD 占位：#EXT-X-PLAYLIST-TYPE:VOD + /__assets/…/seg_00000.bmp 单张静态图
PLACEHOLDER_HINTS = ("nosignal_h264", "nosignal.m3u8", "/nosignal/", "yang-1989.xyz", "error_account_pirated", "darwinchow.com/status")  # 2026-12-19 晚增 yang-1989.xyz：「Relay」占位流分片是轮换静态图；2026-12-26 晚增 darwinchow 报错片（live.264788.xyz 整站 302）
IMG_SEG_RE = re.compile(r"\.(bmp|svg|ico|gif|avif)(?:[?#]|$)", re.I)  # 2026-12-19 晚增 ico/gif/avif：yang-1989「Relay」占位分片（.jpg 不能按后缀拦，indevs fct/mzt 的真分片也叫 .jpg）


def _placeholder_reason(text, *urls):
    """这个播放列表/地址是不是占位流（不是真直播）"""
    for u in urls:
        if u and any(h in u.lower() for h in PLACEHOLDER_HINTS):
            return "placeholder_nosignal"
    if not text:
        return None
    low = text.lower()
    if any(h in low for h in PLACEHOLDER_HINTS):
        return "placeholder_nosignal"
    up = text.upper()
    for u in urls:
        if u and "/bs3/video-hls" in u.lower():
            return "placeholder_vod"   # 快手点播 CDN 录播（kwimgs；2026-12-27 晚扩到 yximgs 同名路径）
    if "#EXT-X-PLAYLIST-TYPE:VOD" in up:
        if "/__ASSETS/" in up:
            return "placeholder_vod"
        if up.count("#EXTINF") <= 1 and "#EXT-X-ENDLIST" in up and IMG_SEG_RE.search(text):
            return "placeholder_vod"
    return None


def precheck(url):
    """reasons this sandbox cannot judge a URL at all (recorded, not called dead)"""
    try:
        p = urlparse(url)
    except Exception:  # noqa: BLE001
        return "invalid_url"
    if p.scheme not in ("http", "https"):
        return "unsupported_scheme"
    host = p.hostname or ""
    if not host:
        return "invalid_url"
    if ":" in host:
        return "unsupported_ipv6"
    try:
        port = p.port or (443 if p.scheme == "https" else 80)
    except ValueError:
        return "invalid_url"
    if port not in (80, 443):
        return "unsupported_port"
    return None


async def probe(session, url, ttfb_limit=2500, retries=2):
    res = {"url": url, "ok": False}
    why = precheck(url)
    if why:
        res["err"] = why
        res["skipped"] = True
        return res
    r = None
    last_exc = None
    for attempt in range(retries + 1):
        try:
            r = await _get(session, url)
            break
        except asyncio.TimeoutError:
            last_exc = "timeout"
        except aiohttp.ClientConnectorError as e:
            last_exc = "connect_refused" if "refused" in str(e).lower() else "connect_error"
        except aiohttp.ClientSSLError:
            last_exc = "ssl_error"
        except aiohttp.ClientResponseError as e:
            last_exc = f"http_{e.status}"
        except Exception as e:  # noqa: BLE001
            last_exc = f"other:{type(e).__name__}"
        if last_exc in ("ssl_error",) or str(last_exc).startswith("http_"):
            break
        await asyncio.sleep(0.4 * (attempt + 1))
    if r is None:
        res["err"] = last_exc or "unknown"
        return res
    try:
        pass
    except Exception:  # noqa: BLE001
        pass
    except aiohttp.ClientSSLError:
        res["err"] = "ssl_error"
        return res
    except aiohttp.ClientResponseError as e:
        res["err"] = f"http_{e.status}"
        return res
    res.update(code=r["status"], ctype=r["ctype"][:40], ttfb_ms=r["ttfb_ms"],
               ttl_ms=r["ttfb_ms"], final=r["final_url"])
    if r["status"] not in (200, 206):
        res["err"] = f"http_{r['status']}"
        return res

    # 占位/报错 mp4 重定向：如 lskk.top 的 token 失效后 301 到 pan.dfkj.live/tokenerror.mp4
    # （10 秒报错短片，不是直播）；旧 probe 只看原始 URL 是否 .mp4 会把它判成 ok。
    # 8.134.101.151 自家路径命中占位 aad.mp4 是浏览器 UA 被防刷（播放器 UA 会 302 到真流），
    # 只有别的中转（如 8.138.7.223/tv/migu3.php）跳到 aad.mp4 才是真占位。
    final_low = (r["final_url"] or "").lower()
    if "tokenerror" in final_low:
        res["err"] = "placeholder_tokenerror"
        return res
    if "aad.mp4" in final_low and "8.134.101.151/" not in url:
        res["err"] = "placeholder_vod"
        return res
    # 2026-12-26 晚增：live.264788.xyz 整站 302 到 error_account_pirated.mp4（任何 UA 都是报错片）
    if "error_account_pirated" in final_low or "darwinchow.com/status/" in final_low:
        res["err"] = "placeholder_pirated"
        return res

    data = r["data"]
    if _is_playlist(data):
        if data and not data.endswith(b"\n"):
            # 2026-12-28 晚增：大播放列表可能被单次 read(n) 截断，补一次完整读取
            try:
                rf = await _get_all(session, r["final_url"] or url)
                if rf["status"] in (200, 206) and rf["data"]:
                    data = rf["data"]
            except Exception:  # noqa: BLE001
                pass
        res["kind"] = "hls"
        text = data.decode("utf-8", "ignore")
        ph = _placeholder_reason(text, r["final_url"])
        if ph:
            res["err"] = ph
            return res
        variant = _pick_variant(text, r["final_url"])
        media_text, media_base, extra_ms = text, r["final_url"], 0
        if variant:
            try:
                vr = await _get(session, variant)
                extra_ms += vr["ttfb_ms"]
                if vr["status"] in (200, 206) and _is_playlist(vr["data"]):
                    if vr["data"] and not vr["data"].endswith(b"\n"):
                        try:
                            vf = await _get_all(session, vr["final_url"] or variant)
                            if vf["status"] in (200, 206) and vf["data"]:
                                vr["data"] = vf["data"]
                        except Exception:  # noqa: BLE001
                            pass
                    media_text = vr["data"].decode("utf-8", "ignore")
                    media_base = vr["final_url"]
                    if "#EXT-X-STREAM-INF" in media_text:  # nested master
                        v2 = _pick_variant(media_text, media_base)
                        if v2:
                            vr2 = await _get(session, v2)
                            extra_ms += vr2["ttfb_ms"]
                            if vr2["status"] in (200, 206):
                                media_text = vr2["data"].decode("utf-8", "ignore")
                                media_base = vr2["final_url"]
                else:
                    res["err"] = f"variant_http_{vr['status']}"
                    return res
            except Exception:  # noqa: BLE001
                res["err"] = "variant_fail"
                return res
        ph = _placeholder_reason(media_text, media_base)
        if ph:
            res["err"] = ph
            return res
        seg = _first_segment(media_text, media_base)
        if not seg:
            res["err"] = "no_segment"
            return res
        if IMG_SEG_RE.search(seg):      # 分片是 .bmp/.svg 静态图，不是 TS
            res["err"] = "placeholder_image"
            return res
        seg_tries = [seg]
        last_seg = _last_segment(media_text, media_base)
        if last_seg and last_seg != seg:
            seg_tries.append(last_seg)
        sr = None
        for ti, s_try in enumerate(seg_tries):
            last_try = ti == len(seg_tries) - 1
            try:
                sr_try = await _get(session, s_try, read_bytes=32768, timeout_total=12)
            except Exception:  # noqa: BLE001
                if last_try:
                    res["err"] = "segment_fail"
                    return res
                continue
            if sr_try["status"] in (200, 206) or last_try:
                sr = sr_try
                extra_ms += sr["ttfb_ms"]
                sdata = sr["data"]
                break
            # 首分片过期（404/410 等）→ 试列表末尾的直播分片
        if sr["status"] not in (200, 206):
            res["err"] = f"segment_http_{sr['status']}"
            return res
        if _looks_html(sdata, sr["ctype"]) or len(sdata) < 188:
            res["err"] = "segment_bogus"
            return res
        res.update(ok=True, seg_ms=sr["ttfb_ms"], seg_bytes=len(sdata),
                   seg_ctype=sr["ctype"][:40], ttl_ms=r["ttfb_ms"] + extra_ms,
                   bandwidth=_bw(text))
        return res

    # direct media stream
    if _looks_html(data, r["ctype"]):
        res["err"] = "html_page"
        return res
    if re.search(r"\.mp4(?:[?#]|$)", url, re.I):
        # 直链 mp4 是点播文件（春晚 / 歌单 / 旧宣传片），不是直播；上游常拿它冒充卫视
        res["err"] = "vod_video"
        return res
    if len(data) < 188:
        res["err"] = "too_few_bytes"
        return res
    # 2026-12-26 晚增：原始 URL 不是 .mp4，但重定向后落到 .mp4 直链——快手点播片段
    # （206.187.210.30/sf/yt.php → djvod.ndcimgs.com 12s 样片，所有台同一条）、
    # GitHub raw new.mp4 30s 循环（my5353.com/dsxw）等都是点播占位，不是直播。
    # 例外：同主机的 aad.mp4/add.mp4（8.134.101.151、8.138.7.223）只是桌面浏览器 UA 的
    # 防盗链占位——用播放器 UA 再请求一次，302 到真流（非 .mp4）才算 ok，否则占位。
    final_low2 = (r["final_url"] or "").lower()
    if re.search(r"\.mp4(?:[?#]|$)", final_low2):
        same_host = (urlparse(url).hostname == urlparse(r["final_url"]).hostname)
        if not (same_host and await _player_redirect_ok(session, url)):
            res["err"] = "placeholder_vod"
            return res
    res.update(ok=True, kind="direct", seg_bytes=len(data), seg_ms=r["ttfb_ms"],
               seg_ctype=r["ctype"][:40])
    return res


def _bw(text):
    m = re.search(r"BANDWIDTH=(\d+)", text)
    return int(m.group(1)) if m else 0


# ---------------------------------------------------------------------------
# stages
# ---------------------------------------------------------------------------
def stage_fetch():
    subprocess.run([sys.executable,
                    os.path.join(ROOT, "scripts", "fetch_sources.py")], check=False)


async def stage_probe(conc=60, ttfb_limit=2500, limit=None, only=None,
                      retry_failed=False):
    os.makedirs(WORK, exist_ok=True)
    resfile = os.path.join(WORK, "results.json")
    entries, meta = load_entries()
    with open(os.path.join(WORK, "entries.json"), "w", encoding="utf-8") as f:
        json.dump({"entries": entries, "meta": meta}, f, ensure_ascii=False)

    # unique URLs, first-seen name kept
    uniq = {}
    for e in entries:
        u = e["url"]
        if u not in uniq:
            uniq[u] = e

    done = {}
    if os.path.exists(resfile):
        try:
            with open(resfile, encoding="utf-8") as f:
                done = json.load(f)
        except Exception:  # noqa: BLE001
            done = {}
    cached = dict(done)

    if retry_failed:
        transient = ("connect_error", "connect_refused", "timeout", "variant_fail",
                     "segment_fail", "other:")
        done = {u: v for u, v in done.items()
                if not (not v.get("ok") and v.get("tries", 0) < 3
                        and any(str(v.get("err", "")).startswith(t)
                                for t in transient))}
    todo = [u for u in uniq if u not in done]
    if only:
        todo = [u for u in todo if only in u]
    if limit:
        todo = todo[:limit]
    print(f"unique urls={len(uniq)}  cached={len(done)}  to probe={len(todo)}")

    sem = asyncio.Semaphore(conc)
    lock = asyncio.Lock()
    results = dict(cached)
    counter = {"n": 0, "ok": 0}
    t_start = time.time()
    # 本测速机没有 IPv6 出口；对双栈域名（如 iptv.yang-1989.xyz、piccpndali）
    # 默认会先试 AAAA 并一直挂到超时，把活源误判成 timeout。强制 IPv4。
    connector = aiohttp.TCPConnector(family=socket.AF_INET, limit=conc * 2,
                                     ttl_dns_cache=600, force_close=False,
                                     enable_cleanup_closed=True)

    async def one(session, u):
        async with sem:
            r = await probe(session, u, ttfb_limit)
            r["tries"] = done.get(u, {}).get("tries", 0) + 1
        async with lock:
            results[u] = r
            counter["n"] += 1
            if r.get("ok"):
                counter["ok"] += 1
            if counter["n"] % 100 == 0:
                _flush(resfile, results)
                el = time.time() - t_start
                rate = counter["n"] / max(el, 0.01)
                eta = (len(todo) - counter["n"]) / max(rate, 0.01)
                print(f"  {counter['n']}/{len(todo)} ok={counter['ok']} "
                      f"{rate:.1f}/s eta={eta:.0f}s", flush=True)

    async with aiohttp.ClientSession(connector=connector,
                                     trust_env=True) as session:
        tasks = [asyncio.create_task(one(session, u)) for u in todo]
        for i in range(0, len(tasks), 200):
            await asyncio.gather(*tasks[i:i + 200])

    _flush(resfile, results)
    ok_n = sum(1 for r in results.values() if r.get("ok"))
    print(f"probe done: {len(results)} urls, ok={ok_n}, "
          f"elapsed={time.time()-t_start:.0f}s")


def _flush(path, results):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False)
    os.replace(tmp, path)


# ---------------------------------------------------------------------------
# build
# ---------------------------------------------------------------------------
def _host(url):
    try:
        return urlparse(url).hostname or ""
    except Exception:  # noqa: BLE001
        return ""


CN_CDN_HINTS = ("cztv", "cmvideo", "kwimgs", "gitee.com", "zbds", "metshop.top",
                "264788.xyz", "0472.org", "xn--rgv465a.top", "chinamobile",
                "cgtn.com", "cn", "bilibili", "qq.com", "aliyun", "myqcloud",
                "migu", "wasu", "gitv", "bestzb", "m3u8.cn")


def cn_friendly(url):
    h = _host(url).lower()
    return any(k in h for k in CN_CDN_HINTS)


INTL_BRANDS = {
    "cnn", "cnn_hl", "bbc_news", "bbc_one", "bbc_two", "bbc_ws", "sky_news",
    "nhk_world", "nhk_g", "dw", "aje", "france24", "euronews", "cnbc",
    "cnbc_asia", "bloomberg", "fox_news", "msnbc", "nbc_news", "abc_news",
    "cbs_news", "cna", "abc_au", "sbs", "trt", "trt2", "rt", "tv5", "arirang",
    "kbs_world", "voa", "cgtn", "cgtn_doc", "cgtn_fr", "cgtn_es", "cgtn_ru",
    "cgtn_ar", "phoenix_us", "tvb_anywhere",
}

HK_TW_KEEP = {
    "tvb_jade", "tvb_pearl", "tvb_news", "tvb_finance", "tvb_plus",
    "tvb_classic",
    "phoenix_cn", "phoenix_info", "phoenix_hk", "viutv", "viutv6", "hoy",
    "hoy_i", "rthk31", "rthk32", "rthk33", "rthk34", "tdm", "lotus",
    "cti_news", "cti", "ebc_news", "ebc_fin", "set_news", "set_tw",
    "ftv_news", "ftv", "ttv", "ctv_tw", "cts", "pts", "pts_news",
    "tvbs_news", "tvbs", "era_news", "ubn_news", "vl_sports", "vl_japan",
    "yoyo", "star_ch", "daai", "goodtv", "global_news", "ntd_aptv",
    "ntd_east",
}

VOD_RELAY = ("/huya/", "live.ottiptv.cc/yy", "metshop.top/huya",
             "/yy/135", "/yy/13", "ottiptv.cc/huya",
              # 2026-12-27 早：快手点播 CDN（txmov2.a.kwimgs.com/bs3/video-hls/…）
             # 被 dickens0904 / NotYoungLang / kimwang1978 标成「湖南卫视」——
             # 实测是 2,096 个分片、约 3.5 小时、带 #EXT-X-ENDLIST 的录播视频，不是直播。
             # 2026-12-27 晚：同族 yximgs.com/bs3/video-hls（jsmov2.a.yximgs.com）一并拦。
             "kwimgs.com/bs3/video-hls", "/bs3/video-hls")
JUNK_RE = re.compile(
    r"(测试|テスト|4K60|HEVC|EAC3|H264|HDR|SDR|AAC|大片|剧场|未删|福利|"
    r"午夜|轮播|~24H|私服|试用|广告|推广|节目单|更新时间|关于本|请|每日一首|"
    r"支持作者|赞赏|打赏)")

STATION_HINT = re.compile(
    r"(台$|电视台|频道|综合|新闻|公共|都市|科教|文旅|生活|经济|影视|体育|"
    r"少儿|纪实|纪录|戏曲|文艺|交通|农业|法治|法制|民生|珠江|卫视|CCTV|"
    r"广播|导视|国际)")


# 串台屏蔽：某些上游把「延边卫视」错指到浙江新昌的 SXxinchang2 流（12-13 / 12-15 / 12-16 反复回带）。
# 只按「频道+地址」这一对剔除，不动真正叫新昌休闲影视的那条。
CROSS_CONTAM = {"yanbian": ("SXxinchang2",),
                # vbskycn / suxuang 等把 CGTN Spanish 的 espanol-liveali 错标成「CGTN法语」（12-23 核过）
                "cgtn_fr": ("espanol-liveali",),
                # 12-25 早：cyccdma-jim / suxuang 又把同一条 espanol-liveali 标成「CGTN阿语」，
                # 去重后把真正的「CGTN 西语」挤掉；阿语用它自己的 0472.org/hls/cgtna.m3u8
                "cgtn_ar": ("espanol-liveali",),
                # iptv-org uk.m3u / Metruee 的「Sky News Weather」是另一个台（天气频道轮播），
                # 被前缀别名 sky_news 归进 Sky News；12-25 早把它的 2 路挤掉了（真正的 Sky News 只留 cloudfront 那条）
                # 12-26 早：Metruee 的「Sky News Arabia」(skynewsarabia.com) 是阿拉伯语台，被前缀别名归进 Sky News → 屏蔽
                "sky_news": ("weather_loop", "skynewsarabia"),
                # iptv-org 的 NOW News USA/Spanish/Arabic（nowtelly.com）被前缀别名 now_news 误归成 Now新聞台
                # （12-23 核实不是 Now TV 新闻台）；只留 163189 的 Now新聞台
                "now_news": ("nowtelly.com",),
                # 12-29 早：LiuQ780 新增的大量外台里，iptv-org 的「Al Jazeera (1080p)」其实是阿语台
                # （getaj.net/AJA…），前缀别名 aljazeera → aje 把 AJA 英语台的第 1 路挤成 43 ms 阿语流；
                # Al Jazeera Mubasher（/AJM…）同样被前缀归进来 → 只留 AJE 英语线路
                "aje": ("/AJA", "/AJM", "al_jazeera_arabic"),
                # 12-29 早：LiuQ780 的「BBCNewsPashto720p」是 BBC Afghan TV（bbc_afghan_tv），
                # 前缀别名 bbcnews → bbc_news 让它以 330 ms 抢了 BBC News 第 1 路；BBC 各语种子台一律不进 BBC News
                "bbc_news": ("bbc_afghan", "bbc_arabic", "bbc_pashto", "bbc_hindi", "bbc_bangla",
                             "bbc_urdu", "bbc_tamil", "bbc_telugu", "bbc_marathi", "bbc_gujarati",
                             "bbc_punjabi", "bbc_nepali", "bbc_sinhala", "bbc_somali", "bbc_swahili",
                             "bbc_kyrgyz", "bbc_uzbek", "bbc_azerbaijani", "bbc_turkish", "bbc_mundo",
                             "bbc_brasil", "bbc_russian", "bbc_persian", "bbc_zhongwen", "bbc_korean",
                             "bbc_indonesia"),
                # 12-28 晚 ffprobe 核实：LiuQ780 的 CBSNewsBaltimore/Sacramento（lineup.cbsivideo.com）
                # 分片全走 /h/slate/ 占位（301 空分片），不是真直播 → 12-29 早又混进 CBS News 第 2 路，屏蔽
                "cbs_news": ("lineup.cbsivideo.com",),
                # 12-29 早：iptv-org 的「TV5MONDE Chefs」「TV5Monde Info」是 TV5Monde 的主题子台（厨艺/资讯），
                # 被前缀别名 tv5monde → tv5 归进 TV5Monde 正台并占了第 1、2 路；skygo.mn 的「TV5HD」是蒙古 TV5，
                # 不是 TV5Monde → 一并屏蔽，正台用 Europe/Africa/FBS feed
                "tv5": ("tv5ch", "tvfm", "skygo.mn/live/disk1/TV5"),
                # 12-30 早：dickens0904 的「凤凰资讯」「凤凰中文」是 ifeng 纯音频流（`…_audio.m3u8`，
                # 分片名 06OLEEWQKN4_audio-*.ts，实测 3 秒音频、无视频），96 ms 抢了 凤凰资讯台 第 2 路；
                # ifeng 的真视频主列表是同 id 不带 `_audio` 的 `06OLEEWQKN4.m3u8`（HLS 变体 720p/540p）。
                # 两个凤凰台统一屏蔽 `_audio`，其余走云端可测的正规直播线。
                "phoenix_info": ("_audio.",), "phoenix_cn": ("_audio.",)}

BAD_URL_RE = re.compile(
    r"(\.swf($|\?)|player\.cntv\.cn|live_HLSDRM|\.html?($|\?)|/about1080p|"
    r"\.jpg($|\?)|testvideo|/test/)", re.I)

# ---------------------------------------------------------------------------
# 港台「国内直连优先」白名单（wnhhh/iptv-list）
# ---------------------------------------------------------------------------
# 云端测速节点在美西，只能连 80/443，而国内 IPTV 内网 CDN 的港台源用的多是
# 9901 / 50085 / 8445 这类非标端口，在这里一律 precheck 成 unsupported_port，
# 于是会被踢进 unverified 备用池。2026-12-13 Cavio 明确选择：这几个频道直接用
# wnhhh 里的国内直连源作「主力第 1 路」，云端测通的线路退为第 2 路备用。
# 所以 build 阶段不看探测结果，每次从 wnhhh 列表里重新取最新地址置顶；
# 列表里找不到时退回下面写死的地址，保证这几个台的第 1 路不会丢。
# 每项可带：
#   fixed   —— 第 1 路写死的地址（优先于 wnhhh 列表，每日更新不会把它换掉）
#   backups —— 跟在第 1 路后面的固定备用顺序（可选）
#   pick / fallback —— 从 wnhhh 列表取国内直连地址的匹配规则（没有 fixed 时就是第 1 路）
HK_TW_PRIORITY = [
    # Cavio 2026-12-13 实测最流畅，指定为翡翠台第 1 路主力；原国内直连留作第 2 路。
    # 2026-12-15 19:00 轮实测旧入口 /stream/live/hlt/ 已 404，Cavio 同意换成同一服务商
    # 的新入口 /stream/tvb/fct/（200 → stream_0.php → 4.4 MB 真 TS，TTFB ≈ 0.1 s，1080p25）。
    {"canon": "tvb_jade", "name": "翡翠台 (TVB)",
     "keys": ("翡翠台", "tvb翡翠台"),
     "fixed": "https://cdn3.indevs.in/stream/tvb/fct/",
     "backups": ("https://cdn.qd.je/163189.php?id=fct",),
     "pick": r"tsfile/live/1079_1\.m3u8",
     "fallback": "http://218.13.139.26:9901/tsfile/live/1079_1.m3u8?key=txiptv&playlive=1&authid=0"},
    {"canon": "tvb_pearl", "name": "明珠台 (TVB)",
     "keys": ("明珠台", "tvb明珠台"),
     "pick": r"tsfile/live/0018_1\.m3u8",
     "fallback": "http://183.62.8.58:50085/tsfile/live/0018_1.m3u8?key=txiptv&playlive=1&authid=0"},
    {"canon": "phoenix_cn", "name": "凤凰卫视中文台",
     "keys": ("凤凰中文", "凤凰卫视中文台"),
     "pick": r"tsfile/live/1020_1\.m3u8",
     "fallback": "http://221.7.175.154:8445/tsfile/live/1020_1.m3u8?key=txiptv&playlive=1&authid=0"},
    {"canon": "phoenix_info", "name": "凤凰卫视资讯台",
     "keys": ("凤凰资讯", "凤凰卫视资讯台"),
     "pick": r"tsfile/live/1021_1\.m3u8",
     "fallback": "http://221.7.175.154:8445/tsfile/live/1021_1.m3u8?key=txiptv&playlive=1&authid=0"},
    {"canon": "tvb_plus", "name": "TVB Plus",
     "keys": ("tvbplus", "tvb plus"),
     "pick": r"live/tvbp\.flv",
     "fallback": "http://128.14.206.166/pull-f5.flive.douyincdn.com/live/tvbp.flv"},
    {"canon": "tvb_news", "name": "无线新闻台",
     "keys": ("无线新闻台", "无线新闻", "tvb新闻台"),
     "pick": r"live/wxxw\.flv",
     # 2026-12-17 早间：wnhhh 把无线新闻改指到 cdn.metvbox.stream 的 HLS（不再是 douyincdn 的 flv），
     # Cavio 2026-12-13 指定的第 1 路是 douyincdn flv（今早实测仍 200、持续出流），所以 pick 没命中时
     # 保留 fallback 作第 1 路，wnhhh 的新地址退到第 2 路。
     "keep_fallback_first": True,
     "backups": ("https://cdn.qd.je/163189.php?id=wxxw",),
     "fallback": "http://128.14.206.166/pull-f5.flive.douyincdn.com/live/wxxw.flv"},
    # Cavio 2026-12-13 指定要看「新唐人亚太台」：官方 aplive200 直链写死作第 1 路
    # （云端实测 200 + 480p H.264 TS 分片可拉）。美东 HD-NY 1080p 是另一套节目表，
    # 不作本台备用，避免播放器把纽约版当亚太台播；官方源若失效再人工换。
    {"canon": "ntd_aptv", "name": "新唐人亚太台",
     "keys": ("新唐人亚太台", "新唐人亚太", "ntdtvasiapacific"),
     "logo": "https://i.imgur.com/iyFXcDy.png",
     "fixed": "https://live.ntdtv.com/aplive200/playlist.m3u8",
     "pick": r"aplive200",
     "fallback": "https://live.ntdtv.com/aplive200/playlist.m3u8"},
    # Cavio 2026-12-13 17:50 指定「想看 1080p」：新唐人美东（纽约版）单独成台，
    # 紧挨亚太台的下一条。官方 HD-NY master 里最高一档就是 1920x1080；
    # fixed 写死、只此一条（不挂备用，避免被换成 360p/720p 的同名流）。
    {"canon": "ntd_east", "name": "新唐人美东",
     "keys": ("新唐人美东", "ntd tv east", "ntdtv east"),
     "logo": "https://i.imgur.com/iyFXcDy.png",
     "fixed": "https://ntd02.akamaized.net/HD-NY/index.m3u8",
     "pick": r"HD-NY",
     "fallback": "https://ntd02.akamaized.net/HD-NY/index.m3u8"},
]

# 每天 fetch_sources.py 会刷新 src/ 里的 wnhhh 列表；work/wnhhh-fresh.m3u
# 是人工对比时留的一份快照，作为次选。
PRIORITY_SOURCES = ("src/wnhhh__iptv-list__iptv.m3u", "work/wnhhh-fresh.m3u")


def clean_url(u: str) -> str:
    """去掉播放列表里的展示后缀（$LR…）与 '#'/';' 拼接的备用地址"""
    u = u.split("$", 1)[0]
    u = re.split(r"[#;](?=https?://)|#$", u, 1)[0]
    # 2026-12-28 早：上游把字面转义符 `\r\n` 粘在 URL 末尾（如 `?zzhed\r\n`），清掉
    u = re.sub(r"(?:\\[rn])+$", "", u.strip())
    # 2026-12-29 晚：http 默认端口 :80 归一化（`http://host:80/x` → `http://host/x`），
    # 否则同一条流只差一个 `:80` 就绕过去重（东森新闻美洲 vs 东森美洲卫视、台视新闻 等）
    u = re.sub(r"^(http://[^/:]+):80(?=/|$)", r"\1", u)
    return u.strip()


def load_priority_streams():
    """从 wnhhh 列表取每个白名单频道的最新国内直连地址（取不到就用 fallback）"""
    blocks = []
    for rel in PRIORITY_SOURCES:
        path = os.path.join(ROOT, rel)
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8", errors="ignore") as f:
            name, urls = None, []
            for line in f:
                line = line.strip()
                if line.startswith("#EXTINF"):
                    if name:
                        blocks.append((name, urls))
                    name = line.split(",", 1)[1].strip() if "," in line else ""
                    urls = []
                elif line and not line.startswith("#") and name:
                    # 一个台下面可以挂多条线路（wnhhh 就是这么排的）
                    urls.append(clean_url(line))
            if name:
                blocks.append((name, urls))
        if blocks:
            break
    out = []
    for rank, spec in enumerate(HK_TW_PRIORITY):
        keys = {norm(k) for k in spec["keys"]}
        urls = [u for n, us in blocks if norm(n) in keys for u in us
                if u.startswith("http")]
        domestic = None
        if spec.get("pick"):
            domestic = next((u for u in urls if re.search(spec["pick"], u)), None)
        if not domestic and urls and not spec.get("keep_fallback_first"):
            domestic = urls[0]
        domestic = clean_url(domestic or spec["fallback"])
        # fixed 的第 1 路永远优先；国内直连与附加备份按顺序排在第 2/3 路
        primary = clean_url(spec["fixed"]) if spec.get("fixed") else domestic
        backups = []
        pool = (domestic,)
        for u in pool + tuple(spec.get("backups", ())):
            u = clean_url(u)
            if u and u != primary and u not in backups:
                backups.append(u)
        out.append({"canon": spec["canon"], "name": spec["name"],
                    "url": primary, "backups": backups, "rank": rank,
                    "logo": spec.get("logo", ""),
                    "fixed": bool(spec.get("fixed")),
                    "from_list": bool(domestic)})
    return out


def all_priority_urls(priority=None):
    """白名单频道的全部地址（第 1 路 + 固定备用），这些不再进备用池"""
    priority = load_priority_streams() if priority is None else priority
    return {clean_url(u) for p in priority
            for u in [p["url"]] + list(p.get("backups") or []) if u}


# ---------------------------------------------------------------------------
# 央视 CCTV 整组改用 LiuQ780/m3utv 的对应频道（Cavio 2026-12-13 指定）
# ---------------------------------------------------------------------------
# 原话：「你把直播源里的央视频道，都换成这条直播源里的对应频道」。
# LiuQ780 的 CCTV 全是国内移动 / 联通 IPTV 内网直连（端口 808 / 9003 / 9000 / 998 / 8088），
# 云端测速机只能连 80/443，probe 里一律记成 unsupported_port —— 和港台白名单同一个道理：
# 不看探测结果，每次 build / priority 直接从最新列表取地址置顶，取不到就用下面写死的兜底。
# 这些线路永远不进淘汰逻辑，也不留在 iptv-unverified.m3u 里重复。
# 每台最多 2 路：第 1 路按 LiuQ780 自己的排列顺序（多为移动 110.72.66.224:808），
# 第 2 路取列表里第一个「不同 IP 段」的源（移动 → 联通山西 / 北京 / 山东），跨运营商兜底。
# LiuQ780 没有的台（CCTV-17、CCTV文化精品）保持原线路不动；4K / 8K 两边都没有。
LIUQ_CCTV_SOURCES = ("src/LiuQ780__m3utv__iptv.m3u8",)

LIUQ_CCTV_TARGETS = (
    ("CCTV1", "CCTV-1"), ("CCTV2", "CCTV-2"), ("CCTV3", "CCTV-3"),
    ("CCTV4", "CCTV-4"), ("CCTV5", "CCTV-5"), ("CCTV5+", "CCTV-5+ 体育赛事"),
    ("CCTV6", "CCTV-6"), ("CCTV7", "CCTV-7"), ("CCTV8", "CCTV-8"),
    ("CCTV9", "CCTV-9"), ("CCTV10", "CCTV-10"), ("CCTV11", "CCTV-11"),
    ("CCTV12", "CCTV-12"), ("CCTV13", "CCTV-13"), ("CCTV14", "CCTV-14"),
    ("CCTV15", "CCTV-15"), ("CCTV16", "CCTV-16 奥林匹克"),
)

# 2026-12-13 首次换源时锁定的兜底线路（LiuQ780 列表缺失 / 改格式时也不会丢台）
LIUQ_CCTV_FALLBACK = {
    "CCTV1": ("http://110.72.66.224:808/hls/54/index.m3u8",
               "http://60.220.167.66:9003/hls/1/index.m3u8"),
    "CCTV2": ("http://110.72.66.224:808/hls/97/index.m3u8",
               "http://60.220.167.66:9003/hls/2/index.m3u8"),
    "CCTV3": ("http://110.72.66.224:808/hls/37/index.m3u8",
               "http://60.220.167.66:9003/hls/3/index.m3u8"),
    "CCTV4": ("http://110.72.66.224:808/hls/113/index.m3u8",
               "http://60.220.167.66:9003/hls/4/index.m3u8"),
    "CCTV5": ("http://110.72.66.224:808/hls/38/index.m3u8",
               "http://60.220.167.66:9003/hls/5/index.m3u8"),
    "CCTV6": ("http://110.72.66.224:808/hls/39/index.m3u8",
               "http://60.220.167.66:9003/hls/6/index.m3u8"),
    "CCTV7": ("http://110.72.66.224:808/hls/98/index.m3u8",
               "http://60.220.167.66:9003/hls/7/index.m3u8"),
    "CCTV8": ("http://110.72.66.224:808/hls/40/index.m3u8",
               "http://60.220.167.66:9003/hls/8/index.m3u8"),
    "CCTV9": ("http://110.72.66.224:808/hls/119/index.m3u8",
               "http://221.221.137.78:9000/tsfile/live/0009_1.m3u8?key=txiptv&playlive=1&authid=0"),
    "CCTV10": ("http://110.72.66.224:808/hls/99/index.m3u8",
                "http://60.220.167.66:9003/hls/10/index.m3u8"),
    "CCTV11": ("http://110.72.66.224:808/hls/100/index.m3u8",
                "http://60.220.167.66:9003/hls/11/index.m3u8"),
    "CCTV12": ("http://110.72.66.224:808/hls/101/index.m3u8",
                "http://60.220.167.66:9003/hls/12/index.m3u8"),
    "CCTV13": ("http://110.72.66.224:808/hls/106/index.m3u8",
                "http://60.220.167.66:9003/hls/13/index.m3u8"),
    "CCTV14": ("http://110.72.66.224:808/hls/105/index.m3u8",
                "http://60.220.167.66:9003/hls/14/index.m3u8"),
    "CCTV15": ("http://110.72.66.224:808/hls/102/index.m3u8",
                "http://60.220.167.66:9003/hls/15/index.m3u8"),
    "CCTV16": ("http://221.221.137.78:9000/tsfile/live/1001_1.m3u8?key=txiptv&playlive=1&authid=0",
                "http://61.162.52.6:8088/newlive/live/hls/17/live.m3u8"),
    "CCTV5+": ("http://110.72.66.224:808/hls/14/index.m3u8",
                "http://221.221.137.78:9000/tsfile/live/0016_1.m3u8?key=txiptv&playlive=1&authid=0"),
}


def liuq_cctv_key(name):
    """频道名 → LiuQ780 的台号键（CCTV1 / CCTV5+ / CCTV16…）；认不出返回 None

    只认「台号后面没有拉丁字母数字」的名字，所以 CCTV-4 America、CCTV+ 1 这类
    补充分支的海外 CCTV 不会顶掉国内 CCTV-4。
    """
    s = re.sub(r"[^0-9A-Za-z+]", "", name or "").upper()
    m = re.match(r"CCTV(\d{1,2})(\+)?", s)
    if not m:
        return None
    if re.search(r"[0-9A-Z]", s[m.end():]):
        return None
    return ("CCTV%d+" % int(m.group(1))) if m.group(2) else ("CCTV%d" % int(m.group(1)))


# LiuQ780 列表 2026-12-22 起在每台最前面放了它自己本机 Docker 代理的地址
# （http://host.docker.internal:5000/stream/default/<hash>/index.m3u8），
# 出了那台机器就解析不了 / 连不上，不能当 Cavio 家电视的第 1 路，挑线时跳过。
_LIUQ_LOCAL_HOSTS = ("localhost", "host.docker.internal", "0.0.0.0", "::1")


def _liuq_usable(u):
    h = _host(u).lower()
    if not h or h in _LIUQ_LOCAL_HOSTS:
        return False
    if h.startswith("127.") or h.endswith((".localhost", ".local", ".internal")):
        return False
    return True


def load_liuq_cctv():
    """{台号: {"urls": [...], "logo": ""}}，按 LiuQ780 列表原顺序、按 URL 去重"""
    out = {}
    for rel in LIUQ_CCTV_SOURCES:
        path = os.path.join(ROOT, rel)
        if not os.path.exists(path):
            continue
        state = {"name": None, "logo": "", "urls": []}

        def _flush():
            key = liuq_cctv_key(state["name"] or "")
            if not key:
                return
            e = out.setdefault(key, {"urls": [], "logo": ""})
            for u in state["urls"]:
                u = clean_url(u)
                if (u.startswith("http") and u not in e["urls"]
                        and _liuq_usable(u)):
                    e["urls"].append(u)
            if not e["logo"] and state["logo"]:
                e["logo"] = state["logo"]

        with open(path, encoding="utf-8", errors="ignore") as f:
            for line in f:
                line = line.strip()
                if line.startswith("#EXTINF"):
                    _flush()
                    state["name"] = line.split(",", 1)[1].strip() if "," in line else ""
                    m = re.search(r'tvg-logo="([^"]*)"', line)
                    state["logo"] = m.group(1) if m else ""
                    state["urls"] = []
                elif line and not line.startswith("#") and state["name"]:
                    state["urls"].append(line.split("$", 1)[0])
            _flush()
        if out:
            break
    return out


def _pick_two_networks(urls):
    """第 1 路取列表第一个；第 2 路取第一个不同 IP 段（换运营商）的源"""
    seq = []
    for u in urls:
        u = clean_url(u)
        if u.startswith("http") and u not in seq:
            seq.append(u)
    if not seq:
        return []
    prim = seq[0]
    net = ".".join(_host(prim).split(".")[:2])
    sec = next((u for u in seq[1:]
                if _host(u) != _host(prim)
                and ".".join(_host(u).split(".")[:2]) != net), None)
    if sec is None:
        sec = next((u for u in seq[1:] if _host(u) != _host(prim)), None)
    return [prim] + ([sec] if sec else [])


def liuq_cctv_picks():
    """央视每个台要用的 LiuQ780 线路（每台最多 2 条）"""
    ent = load_liuq_cctv()
    picks = []
    for key, disp in LIUQ_CCTV_TARGETS:
        e = ent.get(key) or {}
        live = e.get("urls") or []
        urls = _pick_two_networks(live) if live else _pick_two_networks(
            LIUQ_CCTV_FALLBACK.get(key, ()))
        if not urls:
            continue
        picks.append({"key": key, "name": disp, "urls": urls,
                      "logo": e.get("logo", ""), "from_list": bool(live)})
    return picks


def _keep(cand):
    name, url = cand["name"], cand["url"]
    if any(k in url for k in VOD_RELAY) or BAD_URL_RE.search(url):
        return False
    if JUNK_RE.search(name):
        return False
    cat = cand["cat"]
    if cat == "intl":
        return cand["canon"] in INTL_BRANDS
    if cat == "hktw":
        if cand["canon"] in HK_TW_KEEP:
            return True
        return bool(re.search(r"[\u4e00-\u9fff]", name)) and bool(STATION_HINT.search(name))
    if cat == "cn":
        if cand["sub"] in ("央视", "卫视"):
            return True
        return bool(STATION_HINT.search(name)) or bool(
            re.search(r"[\u4e00-\u9fff]", name) and len(name) <= 8)
    return False


def stage_build(ttfb_limit=2500, per_channel=2, cap_local=160):
    with open(os.path.join(WORK, "entries.json"), encoding="utf-8") as f:
        blob = json.load(f)
    with open(os.path.join(WORK, "results.json"), encoding="utf-8") as f:
        results = json.load(f)

    priority = load_priority_streams()
    prio_urls = all_priority_urls(priority)

    best = defaultdict(list)      # canon -> [cand]
    unverified = defaultdict(list)
    stats = {"urls": len(results), "ok": 0, "classified": 0, "dropped": 0,
             "channels": defaultdict(int)}

    for e in blob["entries"]:
        u = e["url"]
        r = results.get(u)
        if not r:
            continue
        canon, disp, cat, sub = classify(e["name"], u, e["repo"], e["src"])
        if not canon or not cat:
            stats["dropped"] += 1
            continue
        if any(bad in u for bad in CROSS_CONTAM.get(canon, ())):
            stats["dropped"] += 1
            continue
        stats["classified"] += 1
        if not r.get("ok"):
            if clean_url(u) in prio_urls:      # 白名单源已在主力第 1 路，不重复进备用池
                continue
            keep = (canon in INTL_BRANDS or canon in HK_TW_KEEP
                    or sub in ("央视", "卫视")
                    or (cat == "hktw" and re.search(r"[\u4e00-\u9fff]", disp)))
            if keep:
                unverified[cat].append({
                    "canon": canon, "name": disp, "url": clean_url(u),
                    "reason": r.get("err", "?"), "repo": e["repo"],
                    "stack": e.get("stack", "ipv4")})
            continue
        stats["ok"] += 1
        lat = r.get("ttfb_ms", 9999)
        ttl = r.get("ttl_ms", lat)
        if lat > ttfb_limit:
            continue
        bw = r.get("bandwidth") or 0
        score = ttl + (0 if cn_friendly(u) else 250) - min(bw / 1e6, 8) * 20
        cand = {"canon": canon, "name": disp, "url": clean_url(u), "cat": cat, "sub": sub,
                "ttfb": lat, "ttl": ttl, "bw": bw, "repo": e["repo"],
                "logo": e.get("logo", ""), "score": round(score),
                "dirty": clean_url(u) != u,
                "cn_friendly": cn_friendly(u), "stack": e.get("stack", "ipv4")}
        if not _keep(cand):
            stats["dropped"] += 1
            continue
        best[canon].append(cand)

    picked, local_n = [], 0
    for canon, cands in best.items():
        cands.sort(key=lambda c: (c.get("dirty", False), c["score"]))
        seen_urls, n = set(), 0
        for c in cands:
            if c["url"] in seen_urls:
                continue
            seen_urls.add(c["url"])
            if c["cat"] == "cn" and c["sub"] == "地方台":
                if local_n >= cap_local:
                    continue
                local_n += 1
            picked.append(c)
            n += 1
            if n >= per_channel:
                break
    picked.sort(key=lambda c: ({"cn": 0, "hktw": 1, "intl": 2}[c["cat"]], c["score"]))

    for c in picked:
        stats["channels"][c["cat"]] += 1

    os.makedirs(DIST, exist_ok=True)
    write_m3u(os.path.join(DIST, "liyihua327-cool.m3u"), picked, "all")
    write_txt(os.path.join(DIST, "liyihua327-cool.txt"), picked)
    write_m3u(os.path.join(DIST, "iptv-all.m3u"), picked, "all")
    write_m3u(os.path.join(DIST, "iptv-cn.m3u"),
              [c for c in picked if c["cat"] == "cn"], "cn")
    write_m3u(os.path.join(DIST, "iptv-hktw.m3u"),
              [c for c in picked if c["cat"] == "hktw"], "hktw")
    write_m3u(os.path.join(DIST, "iptv-intl.m3u"),
              [c for c in picked if c["cat"] == "intl"], "intl")
    write_txt(os.path.join(DIST, "iptv-all.txt"), picked)
    write_unverified(os.path.join(DIST, "iptv-unverified.m3u"), unverified)

    # 港台国内直连白名单：无条件置为第 1 路（云端测不到非 80/443 端口，这里不看探测结果）
    final = enforce_hk_tw_priority(priority)
    # 央视整组换成 LiuQ780 对应频道（同样不看探测结果，每台最多 2 路）
    final = enforce_cctv_from_liuq()
    stats["channels"] = final["lines_by_cat"]
    stats["final_lines"] = final["lines"]
    stats["final_channels"] = final["channels"]
    stats["lines_by_group"] = final["lines_by_group"]
    stats["channels_by_group"] = final["channels_by_group"]

    with open(os.path.join(WORK, "build-stats.json"), "w", encoding="utf-8") as f:
        json.dump({k: v for k, v in stats.items()}, f, ensure_ascii=False,
                  default=dict, indent=1)
    with open(os.path.join(WORK, "picked.json"), "w", encoding="utf-8") as f:
        json.dump(picked, f, ensure_ascii=False, indent=1)

    print(f"built: {stats['final_lines']} lines, channels={dict(stats['channels'])}, "
          f"ok urls={stats['ok']}, classified={stats['classified']}, "
          f"dropped={stats['dropped']}")
    print("  港台第 1 路(国内直连): " + ", ".join(
        f'{p["name"]}{"" if p["from_list"] else "(fallback)"}' for p in priority))
    return picked, unverified, stats


# ---------------------------------------------------------------------------
# 输出分组：央视 → 地方台 → 港澳台 → 国际频道 → 其他（Cavio 2026-12-13 指定顺序）
# ---------------------------------------------------------------------------
# cat 仍是地区桶（cn / hktw / intl），分组标题由 group_of() 细算：
#   cn   → 央视（CCTV 系）或 地方台（各省卫视 + 各省市地方频道）
#   其他 → 任何落不进前四组的频道（兜底，当前成品里为 0 条）
GROUP_ORDER = ("央视", "地方台", "港澳台", "国际频道", "其他")
GROUP_INDEX = {g: i for i, g in enumerate(GROUP_ORDER)}
GROUP_CAT = {"央视": "cn", "地方台": "cn", "港澳台": "hktw",
             "国际频道": "intl", "其他": "other"}
CAT_GROUP = {"cn": "地方台", "hktw": "港澳台", "intl": "国际频道", "other": "其他"}
GROUPS = GROUP_CAT          # 兼容旧名字（读 group-title 回推 cat 用）
EPG_CN = "https://live.fanmingming.cn/e.xml"

CCTV_NAME_RE = re.compile(r"(?i)^\s*cctv")
SATELLITE_IDS = {cid for cid, _disp in SATELLITE.values()}


def group_of(cat, sub=None, name="", canon=""):
    """一个频道该进哪个输出分组（五组之一）"""
    cat = cat or ""
    if cat in ("hktw", "intl", "other"):
        return CAT_GROUP[cat]
    if (sub == "央视" or CCTV_NAME_RE.match(name or "")
            or (canon or "").startswith("cctv")):
        return "央视"
    if cat == "cn":
        return "地方台"
    # 没分类的中文台按地方台收，非中文的才是真「其他」
    return "地方台" if re.search(r"[\u4e00-\u9fff]", name or "") else "其他"


def item_group(c):
    grp = c.get("grp")
    if grp in GROUP_INDEX:
        return grp
    return group_of(c.get("cat"), c.get("sub"), c.get("name", ""),
                    c.get("canon", ""))


def _cctv_rank(name, canon=""):
    """央视组内按台号排：CCTV-1 … CCTV-17、5+ 紧跟 5、4K/8K 排最后"""
    n = name or ""
    # 4K / 8K 要先判：否则 CCTV-4K 会被下面的台号正则当成 CCTV-4
    if re.search(r"cctv[-_ ]?4k", n, re.I) or (canon or "") == "cctv4k":
        return 17.3
    if re.search(r"cctv[-_ ]?8k", n, re.I) or (canon or "") == "cctv8k":
        return 17.4
    m = re.search(r"cctv[-_ ]?(\d+)", n, re.I)
    if m:
        return int(m.group(1)) + (0.1 if re.search(r"cctv[-_ ]?5\s*\+", n, re.I) else 0)
    return 99


def _is_satellite(c):
    """地方台组内：各省卫视（含金鹰/卡酷/哈哈等上星频道）排在各省市地方频道前面"""
    if c.get("sub") == "卫视":
        return True
    if (c.get("canon") or "") in SATELLITE_IDS:
        return True
    return (c.get("name") or "").endswith("卫视")


def sort_items(items):
    """按五分组顺序稳定排序（组内相对顺序不变；央视按台号、地方台卫视在前）"""
    def key(pair):
        i, c = pair
        grp = item_group(c)
        gi = GROUP_INDEX.get(grp, len(GROUP_ORDER) - 1)
        if grp == "央视":
            return (gi, _cctv_rank(c.get("name"), c.get("canon")), i)
        if grp == "地方台":
            return (gi, 0 if _is_satellite(c) else 1, i)
        return (gi, 0, i)
    rows = sorted(enumerate(items), key=key)
    for _i, c in rows:
        c["grp"] = item_group(c)
    return [c for _i, c in rows]


def order_items(items):
    """按 URL 去重后再按五分组顺序排序"""
    seen, uniq = set(), []
    for c in items:
        if c["url"] in seen:
            continue
        seen.add(c["url"])
        uniq.append(c)
    return sort_items(uniq)


def _write_txt_sorted(path, ordered):
    lines = []
    for grp in GROUP_ORDER:
        group = [c for c in ordered if item_group(c) == grp]
        if not group:
            continue
        lines.append(f"{grp},#genre#")
        for c in group:
            lines.append(f'{c["name"]},{c["url"]}')
        lines.append("")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"  wrote {os.path.basename(path)}")


def ext_with_group(ext, grp):
    """只换 group-title，其它属性（tvg-name / tvg-logo）原样保留"""
    if 'group-title="' in ext:
        return re.sub(r'group-title="[^"]*"', 'group-title="' + grp + '"', ext, count=1)
    head, _sep, tail = ext.partition(",")
    return head + ' group-title="' + grp + '",' + tail


def write_dist_bundle(final):
    """把重排后的条目写回成品：m3u ×4（cool/all/cn/hktw/intl）与 txt ×2"""
    for kind in ("all", "cn", "hktw", "intl"):
        items = final if kind == "all" else [c for c in final if c["cat"] == kind]
        outs = (["liyihua327-cool.m3u", "iptv-all.m3u"] if kind == "all"
                else ["iptv-" + kind + ".m3u"])
        head = "#EXTM3U" + (' x-tvg-url="' + EPG_CN + '"' if kind in ("cn", "all") else "")
        for out in outs:
            with open(os.path.join(DIST, out), "w", encoding="utf-8") as f:
                f.write(head + "\n")
                for c in items:
                    f.write(ext_with_group(c["ext"], item_group(c)) + "\n" + c["url"] + "\n")
            print("  wrote " + out + ": " + str(len(items)) + " entries")
    for out in ("liyihua327-cool.txt", "iptv-all.txt"):
        _write_txt_sorted(os.path.join(DIST, out), final)


def write_m3u(path, items, kind):
    lines = []
    head = '#EXTM3U'
    if kind in ("cn", "all"):
        head += f' x-tvg-url="{EPG_CN}"'
    lines.append(head)
    ordered = order_items(items)
    for c in ordered:
        logo = c.get("logo") or ""
        base = logo.rsplit("/", 1)[-1]
        stem = base.rsplit(".", 1)[0]
        ok_logo = (logo.startswith("http") and len(stem) >= 2
                   and re.search(r"[A-Za-z0-9]", stem)
                   and base.lower().endswith((".png", ".jpg", ".jpeg", ".webp")))
        logo_s = f' tvg-logo="{logo}"' if ok_logo else ""
        name = c["name"]
        lines.append(f'#EXTINF:-1 tvg-name="{name}"{logo_s} '
                     f'group-title="{item_group(c)}",{name}')
        lines.append(c["url"])
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"  wrote {os.path.basename(path)}: {len(ordered)} entries")


def write_txt(path, items):
    _write_txt_sorted(path, order_items(items))


def write_unverified(path, unverified, cap=3):
    """备用线路：在云端测不通、但在国内可能可用的源（geo 限制 / 非标端口 / IPv6）"""
    lines = ['#EXTM3U']
    rows = []
    for cat, lst in unverified.items():
        for c in lst:
            grp = group_of(cat, c.get("sub"), c["name"], c.get("canon"))
            rows.append((GROUP_INDEX[grp], c["name"], c["url"], cat, grp,
                         c["reason"], c.get("stack", "ipv4")))
    rows.sort()
    seen, per = set(), defaultdict(int)
    n = 0
    for _gi, name, url, cat, grp, reason, stack in rows:
        if url in seen or per[(cat, name)] >= cap:
            continue
        seen.add(url)
        per[(cat, name)] += 1
        lines.append(f'#EXTINF:-1 tvg-name="{name}" '
                     f'group-title="{grp}",{name}')
        lines.append(url)
        n += 1
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"  wrote {os.path.basename(path)}: {n} entries")


# ---------------------------------------------------------------------------
def _ext_name(ext):
    return ext.split(",", 1)[1].strip() if "," in ext else ""


def _ext_attr(ext, key):
    m = re.search(key + r'="([^"]*)"', ext)
    return m.group(1) if m else ""


def _extinf(name, group, logo=""):
    logo_s = ' tvg-logo="' + logo + '"' if logo else ""
    return ('#EXTINF:-1 tvg-name="' + name + '"' + logo_s
            + ' group-title="' + group + '",' + name)


def read_dist(path):
    """读出 dist m3u 的 (EXTINF, url) 对（Extinf 属性原样保留）"""
    rows, ext = [], None
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#EXTM3U"):
                continue
            if line.startswith("#EXTINF"):
                ext = line
            elif line.startswith("#"):
                continue
            elif ext:
                rows.append({"ext": ext, "url": line})
                ext = None
    return rows


def enforce_hk_tw_priority(priority=None):
    """把港台国内直连白名单强制放在对应频道的第 1 路，原云端最佳线路留作第 2 路。

    直接改 dist/liyihua327-cool.m3u 并重写全部输出文件；可重复执行（幂等）。
    build 末尾会自动调一次；也可单独跑 `--stage priority` 补一刀。
    """
    priority = load_priority_streams() if priority is None else priority
    path = os.path.join(DIST, "liyihua327-cool.m3u")
    if not os.path.exists(path):
        print("  ! dist/liyihua327-cool.m3u 不存在，跳过港台白名单")
        return {"lines": 0, "channels": 0, "lines_by_cat": defaultdict(int)}
    rows = read_dist(path)

    prio_map = {p["canon"]: p for p in priority}
    tgt = defaultdict(list)          # 白名单频道在现文件里的全部线路（保持原顺序）
    for r in rows:
        name = _ext_name(r["ext"])
        canon, _disp, cat, _sub = classify(name, r["url"])
        r["name"] = name
        r["cat"] = cat or GROUP_CAT.get(_ext_attr(r["ext"], "group-title")) or "cn"
        r["sub"] = _sub
        r["canon"] = canon or "name:" + name
        if r["canon"] in prio_map:
            tgt[r["canon"]].append(r)

    # 只在频道第一次出现的位置改写：第 1 路国内直连 + 原最佳 1 条备用，其余频道完全不动
    final, done = [], set()
    for r in rows:
        canon = r["canon"]
        if canon not in prio_map:
            final.append(r)
            continue
        if canon in done:
            continue
        done.add(canon)
        p = prio_map[canon]
        grp = tgt[canon]
        logo = next((_ext_attr(g["ext"], "tvg-logo") for g in grp
                     if _ext_attr(g["ext"], "tvg-logo")), "")
        # 第 1 路 + 固定备用顺序（翡翠台是 3 路：indevs → 国内直连 → cdn.qd.je）
        emitted = []
        for u in [p["url"]] + list(p.get("backups") or []):
            u = clean_url(u)
            if u and u not in emitted:
                emitted.append(u)
        if len(emitted) == 1:            # 没给 backups：维持原逻辑，留现文件里一条最佳备用
            extra = next((g["url"] for g in grp
                          if clean_url(g["url"]) not in emitted), None)
            if extra:
                emitted.append(clean_url(extra))
        for u in emitted:
            final.append({"ext": _extinf(p["name"], group_of("hktw"), logo),
                          "url": u, "name": p["name"], "cat": "hktw",
                          "canon": canon})
    missing = [p for p in priority if p["canon"] not in done]
    order = [p["canon"] for p in priority]
    for p in missing:                # 现文件里根本没有这个台：补到它该在的位置
        # 优先紧跟在白名单里前一个「已在成品中」的台后面（美东要挨着亚太台），
        # 前一个台也没有时退回「港澳台」分组开头。
        anchor = None
        for prev in reversed(order[:order.index(p["canon"])]):
            last = [i for i, c in enumerate(final) if c.get("canon") == prev]
            if last:
                anchor = last[-1] + 1
                break
        if anchor is None:
            anchor = next((i for i, c in enumerate(final) if c["cat"] == "hktw"),
                          len(final))
        final.insert(anchor, {"ext": _extinf(p["name"], group_of("hktw"), p.get("logo", "")),
                              "url": p["url"], "name": p["name"],
                              "cat": "hktw", "canon": p["canon"]})

    # 按 Cavio 指定的五分组顺序重排：央视 → 地方台 → 港澳台 → 国际频道 → 其他
    final = sort_items(final)
    lines_by_cat = defaultdict(int)
    lines_by_group = defaultdict(int)
    for g in final:
        lines_by_cat[g["cat"]] += 1
        lines_by_group[item_group(g)] += 1

    def _ext_with_group(ext, grp):
        """只换 group-title，其它属性（tvg-name / tvg-logo）原样保留"""
        return ext_with_group(ext, grp)

    write_dist_bundle(final)

    # 已在主力第 1 路的国内直连源不再重复列在备用池
    unv = os.path.join(DIST, "iptv-unverified.m3u")
    if os.path.exists(unv):
        prio_urls = all_priority_urls(priority)
        prio_bare = {u.split("?", 1)[0] for u in prio_urls}
        keep = [r for r in read_dist(unv)
                if clean_url(r["url"]) not in prio_urls
                and r["url"].split("?", 1)[0] not in prio_bare]
        def _pool_group(ext, name):
            """备用池也按五分组标签走：原来是「中国大陆」的按名字分央视/地方台"""
            old_grp = _ext_attr(ext, "group-title")
            if old_grp == "中国大陆":
                grp = "央视" if CCTV_NAME_RE.match(name) else "地方台"
            elif old_grp in GROUP_INDEX:
                grp = old_grp
            else:
                grp = group_of("cn", None, name)
            return _ext_with_group(ext, grp)

        with open(unv, "w", encoding="utf-8") as f:
            f.write("#EXTM3U\n")
            for r in keep:
                # 上游偶尔有坏行（名字里自带 group-title 片段），原样保留、不要越改越花
                if r["ext"].count('group-title="') != 1:
                    f.write(r["ext"] + "\n" + r["url"] + "\n")
                    continue
                f.write(_pool_group(r["ext"], _ext_name(r["ext"])) + "\n" + r["url"] + "\n")
        print("  wrote iptv-unverified.m3u: " + str(len(keep)) + " entries")

    names = defaultdict(set)
    for c in final:
        names[c["cat"]].add(c["name"])
    names_by_group = defaultdict(set)
    for c in final:
        names_by_group[item_group(c)].add(c["name"])
    print("  final: " + str(len(final)) + " lines, "
          + str(len(names["cn"]) + len(names["hktw"]) + len(names["intl"])) + " channels")
    print("  groups: " + ", ".join(
        f"{g} {lines_by_group.get(g, 0)} 条/{len(names_by_group.get(g, ()))} 频道"
        for g in GROUP_ORDER))
    return {"lines": len(final),
            "channels": len(names["cn"]) + len(names["hktw"]) + len(names["intl"]),
            "lines_by_cat": lines_by_cat,
            "lines_by_group": {g: lines_by_group.get(g, 0) for g in GROUP_ORDER},
            "channels_by_group": {g: len(names_by_group.get(g, ())) for g in GROUP_ORDER}}


def enforce_cctv_from_liuq():
    """把「央视」分组整组换成 LiuQ780 对应频道的线路（每台最多 2 路）。可重复执行（幂等）。

    接在 `enforce_hk_tw_priority()` 后面跑：build 末尾与 `--stage priority` 都会调。
    不在文件里的 LiuQ780 台（以后可能补的 CCTV-17 之类）自动补到央视组；
    LiuQ780 没有的台（CCTV-17、CCTV文化精品）原样不动。
    """
    path = os.path.join(DIST, "liyihua327-cool.m3u")
    if not os.path.exists(path):
        print("  ! dist/liyihua327-cool.m3u 不存在，跳过央视 LiuQ780 替换")
        return {"lines": 0, "channels": 0, "lines_by_cat": defaultdict(int),
                "lines_by_group": {}, "channels_by_group": {}}
    rows = read_dist(path)
    picks = {p["key"]: p for p in liuq_cctv_picks()}

    logo_of = {}
    for r in rows:
        k = liuq_cctv_key(_ext_name(r["ext"]))
        lg = _ext_attr(r["ext"], "tvg-logo")
        if k and lg and k not in logo_of:
            logo_of[k] = lg

    final, done, dropped = [], set(), 0
    for r in rows:
        name = _ext_name(r["ext"])
        key = liuq_cctv_key(name) if _ext_attr(r["ext"], "group-title") == "央视" else None
        if key not in picks:
            final.append(r)
            continue
        if key in done:               # 同一个台原来剩下的备用线路，整条拿掉
            dropped += 1
            continue
        done.add(key)
        p = picks[key]
        logo = p["logo"] or logo_of.get(key, "")
        for u in p["urls"]:
            final.append({"ext": _extinf(p["name"], "央视", logo), "url": u,
                          "name": p["name"], "cat": "cn",
                          "canon": "liuq_" + key, "grp": "央视"})

    for key, p in picks.items():      # 成品里还没有这个台：补上，sort_items 会排到央视组里
        if key in done:
            continue
        for u in p["urls"]:
            final.append({"ext": _extinf(p["name"], "央视", p["logo"]), "url": u,
                          "name": p["name"], "cat": "cn",
                          "canon": "liuq_" + key, "grp": "央视"})

    for r in final:                 # read_dist 读回来的行只带 ext/url，先把 cat 补回去
        if "cat" not in r:
            r["cat"] = GROUP_CAT.get(_ext_attr(r["ext"], "group-title")) or "cn"
        r.setdefault("name", _ext_name(r["ext"]))
    final = sort_items(final)
    lines_by_cat, lines_by_group = defaultdict(int), defaultdict(int)
    for g in final:
        lines_by_cat[g["cat"]] += 1
        lines_by_group[item_group(g)] += 1
    write_dist_bundle(final)

    # 提到主力的地址从备用池里删掉，避免同一个流出现两次
    unv = os.path.join(DIST, "iptv-unverified.m3u")
    if os.path.exists(unv):
        promoted = {u for p in picks.values() for u in p["urls"]}
        bare = {u.split("?", 1)[0] for u in promoted}
        keep = [r for r in read_dist(unv)
                if clean_url(r["url"]) not in promoted
                and r["url"].split("?", 1)[0] not in bare]
        with open(unv, "w", encoding="utf-8") as f:
            f.write("#EXTM3U\n")
            for r in keep:
                f.write(r["ext"] + "\n" + r["url"] + "\n")
        print("  wrote iptv-unverified.m3u: " + str(len(keep)) + " entries")

    names_by_group = defaultdict(set)
    for c in final:
        names_by_group[item_group(c)].add(c["name"])
    print("  央视 LiuQ780（替掉原有 " + str(dropped) + " 条）: " + ", ".join(
        f'{p["name"]}{"" if p["from_list"] else "(fallback)"}' for p in picks.values()))
    print("  final: " + str(len(final)) + " lines, " + ", ".join(
        f"{g} {lines_by_group.get(g, 0)} 条/{len(names_by_group.get(g, ()))} 频道"
        for g in GROUP_ORDER))
    return {"lines": len(final),
            "channels": sum(len(v) for v in names_by_group.values()),
            "lines_by_cat": lines_by_cat,
            "lines_by_group": {g: lines_by_group.get(g, 0) for g in GROUP_ORDER},
            "channels_by_group": {g: len(names_by_group.get(g, ())) for g in GROUP_ORDER}}


# ---------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", default="all",
                    choices=["all", "fetch", "probe", "build", "priority"])
    ap.add_argument("--conc", type=int, default=60)
    ap.add_argument("--retry-failed", action="store_true")
    ap.add_argument("--ttfb", type=int, default=2500)
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--only", default=None)
    ap.add_argument("--per-channel", type=int, default=2)
    a = ap.parse_args()

    if a.stage in ("all", "fetch"):
        stage_fetch()
    if a.stage in ("all", "probe"):
        asyncio.run(stage_probe(a.conc, a.ttfb, a.limit, a.only, a.retry_failed))
    if a.stage in ("all", "build"):
        stage_build(a.ttfb, a.per_channel)
    if a.stage == "priority":
        enforce_hk_tw_priority()
        enforce_cctv_from_liuq()


if __name__ == "__main__":
    main()
