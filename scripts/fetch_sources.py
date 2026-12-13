#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build iptv-sources/sources.json — the upstream registry used by the daily run —
and download every listed playlist into ../src/.

The registry is the single source of truth: test_streams.py reads it, so adding
or retiring an upstream only means editing sources.json.

    python3 scripts/fetch_sources.py            # refresh metadata + download
    python3 scripts/fetch_sources.py --meta     # only refresh repo metadata

Every repo below is either one of Cavio's GitHub stars (marked star:true) or a
global reference feed (iptv-org). Metadata (pushed_at, stars, license) is
re-read from the GitHub API on each refresh, so the daily job can report which
upstreams went stale.
"""

import argparse
import json
import os
import subprocess
import sys
import time
import urllib.request
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
REG = os.path.join(ROOT, "sources.json")
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")

# (repo, star, [ (path, fmt, stack, note) ])
CATALOG = [
    # ---- global reference ----
    ("iptv-org/iptv", False, [
        ("streams/cn.m3u", "m3u", "ipv4", "中国大陆全部频道"),
        ("streams/cn_cctv.m3u", "m3u", "ipv4", "央视"),
        ("streams/cn_cgtn.m3u", "m3u", "ipv4", "CGTN 系列"),
        ("streams/cn_112114.m3u", "m3u", "ipv4", "112114 源"),
        ("streams/hk.m3u", "m3u", "ipv4", "香港"),
        ("streams/tw.m3u", "m3u", "ipv4", "台湾"),
        ("streams/mo.m3u", "m3u", "ipv4", "澳门"),
        ("streams/us.m3u", "m3u", "ipv4", "美国（CNN/CNBC/Bloomberg…）"),
        ("streams/uk.m3u", "m3u", "ipv4", "英国（BBC/Sky…）"),
        ("streams/jp.m3u", "m3u", "ipv4", "日本（NHK…）"),
        ("streams/de.m3u", "m3u", "ipv4", "德国（DW…）"),
        ("streams/fr.m3u", "m3u", "ipv4", "法国（France24…）"),
        ("streams/qa.m3u", "m3u", "ipv4", "卡塔尔（Al Jazeera）"),
        ("streams/kr.m3u", "m3u", "ipv4", "韩国（Arirang/KBS…）"),
        ("streams/sg.m3u", "m3u", "ipv4", "新加坡（CNA…）"),
        ("streams/ca.m3u", "m3u", "ipv4", "加拿大"),
        ("streams/au.m3u", "m3u", "ipv4", "澳大利亚（ABC…）"),
    ]),
    # ---- ★ fanmingming/live ----
    ("fanmingming/live", True, [
        ("tv/m3u/index.m3u", "m3u", "ipv4", "央视+卫视 直连源"),
        ("tv/m3u/itv.m3u", "m3u", "ipv4", "运营商 itv 源"),
        ("tv/m3u/ipv6.m3u", "m3u", "ipv6", "IPv6 央视/卫视"),
    ]),
    # ---- ★ vbskycn/iptv ----
    ("vbskycn/iptv", True, [
        ("tv/iptv4.txt", "txt", "ipv4", "IPv4 txt"),
        ("tv/iptv4.m3u", "m3u", "ipv4", "IPv4 m3u"),
        ("tv/iptv6.m3u", "m3u", "ipv6", "IPv6 m3u"),
    ]),
    # ---- ★ hujingguang/ChinaIPTV ----
    ("hujingguang/ChinaIPTV", True, [
        ("Global.m3u8", "m3u", "ipv4", "国际频道"),
        ("HongKong.m3u8", "m3u", "ipv4", "香港"),
        ("Macao.m3u8", "m3u", "ipv4", "澳门"),
        ("TaiWan.m3u8", "m3u", "ipv4", "台湾"),
        ("Japan.m3u8", "m3u", "ipv4", "日本"),
        ("Singapore.m3u8", "m3u", "ipv4", "新加坡"),
        ("Russia.m3u8", "m3u", "ipv4", "俄罗斯"),
        ("HunanTV_AutoUpdate.m3u8", "m3u", "ipv4", "湖南"),
    ]),
    # ---- ★ wnhhh/iptv-list ----
    ("wnhhh/iptv-list", True, [
        ("iptv.m3u", "m3u", "ipv4", "聚合 m3u"),
        ("iptv.txt", "txt", "ipv4", "聚合 txt"),
    ]),
    # ---- ★ cyccdma-jim/cinema-config ----
    ("cyccdma-jim/cinema-config", True, [
        ("best_sorted.m3u", "m3u", "ipv4", "TVBox 直播镜像"),
        ("assets/js/lf_live.txt", "txt", "ipv4", "lf 直播源"),
    ]),
    # ---- ★ dickens0904/crab-tv-live ----
    ("dickens0904/crab-tv-live", True, [
        ("merged.m3u", "m3u", "ipv4", "蟹老板TV 合并源"),
        ("fan.txt", "txt", "ipv4", "番外 txt"),
    ]),
    # ---- ★ Titancar98/hk-iptv (港澳台专精) ----
    ("Titancar98/hk-iptv", True, [
        ("hk_full.m3u", "m3u", "ipv4", "港澳台完整 m3u"),
        ("hk_full.txt", "txt", "ipv4", "港澳台完整 txt"),
        ("playlist_full.m3u", "m3u", "ipv4", "全量 m3u"),
        ("verified.m3u", "m3u", "ipv4", "上游已验证"),
    ]),
    # ---- ★ losaikit0923-cyber/mylist.m3u ----
    ("losaikit0923-cyber/mylist.m3u", True, [
        ("mylist.m3u", "m3u", "ipv4", "个人列表"),
        ("hklivetv.m3u", "m3u", "ipv4", "香港直播"),
        ("hkdrama.m3u", "m3u", "ipv4", "港剧台"),
    ]),
    # ---- ★ will2w/auto-m3u ----
    ("will2w/auto-m3u", True, [
        ("playlist.m3u", "m3u", "ipv4", "自动合并"),
    ]),
    # ---- ★ yy-niuma/live-tv ----
    ("yy-niuma/live-tv", True, [
        ("output/all_merged.m3u", "m3u", "ipv4", "全量合并"),
        ("output/hk_merged.m3u", "m3u", "ipv4", "港澳台合并"),
    ]),
    # ---- ★ NotYoungLang/tvbox-live-simple ----
    ("NotYoungLang/tvbox-live-simple", True, [
        ("live_result.m3u", "m3u", "ipv4", "TVBox 精简直播"),
    ]),
    # ---- ★ raymondchanzip-cell/IPTV-Auto-Update ----
    ("raymondchanzip-cell/IPTV-Auto-Update", True, [
        ("IPTV.m3u", "m3u", "ipv4", "6 小时自动更新"),
    ]),
    # ---- ★ tinyproductlab/yimu-m3u-auto ----
    ("tinyproductlab/yimu-m3u-auto", True, [
        ("out/merged.m3u", "m3u", "ipv4", "一幕播单合并"),
        ("out/site/cctv.m3u", "m3u", "ipv4", "央视专页"),
    ]),
    # ---- ★ kf129378/iptv-playlist (台湾运营商源) ----
    ("kf129378/iptv-playlist", True, [
        ("4GTV", "m3u", "ipv4", "4GTV"),
        ("Hami", "m3u", "ipv4", "Hami Video"),
        ("tvbus", "m3u", "ipv4", "tvbus"),
        ("SMT", "m3u", "ipv4", "SMT"),
        ("BlueMountainHotel", "m3u", "ipv4", "BlueMountainHotel"),
        ("TWiz211", "m3u", "ipv4", "TWiz211"),
    ]),
    # ---- ★ doulinwan/aptv-live ----
    ("doulinwan/aptv-live", True, [
        ("out/tv.m3u", "m3u", "ipv4", "每日 05:30 重建"),
        ("out/tv.txt", "txt", "ipv4", "同上 txt"),
        ("out/verified.m3u", "m3u", "ipv4", "上游已验证"),
    ]),
    # ---- ★ best-fan/iptv-sources ----
    ("best-fan/iptv-sources", True, [
        ("cn_all.m3u8", "m3u", "ipv4", "中国全部"),
        ("cn_cctv.m3u8", "m3u", "ipv4", "央视"),
        ("cn_province.m3u8", "m3u", "ipv4", "地方台"),
    ]),
    # ---- ★ CCSH/IPTV ----
    ("CCSH/IPTV", True, [
        ("live.m3u", "m3u", "ipv4", "自动采集测速"),
        ("live.txt", "txt", "ipv4", "同上 txt"),
    ]),
    # ---- ★ kakaxi-1/IPTV ----
    ("kakaxi-1/IPTV", True, [
        ("iptv.txt", "txt", "ipv4", "神源收集站"),
        ("ipv4.txt", "txt", "ipv4", "IPv4"),
        ("ipv6.m3u", "m3u", "ipv6", "IPv6"),
    ]),
    # ---- ★ kimwang1978/collect-txt ----
    ("kimwang1978/collect-txt", True, [
        ("bbxx365_lite.m3u", "m3u", "ipv4", "每日清洗合集（精简）"),
    ]),
    # ---- ★ svefnz/IPTVN ----
    ("svefnz/IPTVN", True, [
        ("IPV4.m3u", "m3u", "ipv4", "IPv4"),
        ("CCTV-IPV4.m3u", "m3u", "ipv4", "央视 IPv4"),
        ("phoenix.m3u", "m3u", "ipv4", "凤凰"),
    ]),
    # ---- ★ suxuag/myIPTV ----
    ("suxuang/myIPTV", True, [
        ("ipv4.m3u", "m3u", "ipv4", "典藏版 IPv4"),
        ("榴芒电视.txt", "txt", "ipv4", "榴芒电视"),
        ("移动IPTV.m3u", "m3u", "ipv4", "移动 IPTV"),
    ]),
    # ---- ★ Metruee/IPTV4self ----
    # ---- sting2k1/iptv-aggregator（Cavio 2026-12-13 19:00 第二个新源）
    # 只收 IPTV_Nodes/CCSH.m3u 这一个文件：4830 条 / 4737 唯一地址，其中 4267 条与我们
    # 已有的 CCSH/IPTV/live.m3u 完全重合（同一个 CCSH 池的镜像），470 条是这边独有的；
    # 其余节点文件（IPTV_Nodes/*）是同一批人的分省/分运营商切片，先只跟这一个。
    ("sting2k1/iptv-aggregator", False, [
        ("IPTV_Nodes/CCSH.m3u", "m3u", "ipv4", "CCSH 聚合镜像节点"),
    ]),
    # ---- LiuQ780/m3utv（Cavio 2026-12-13 19:00 发来的源，要求「取长补短」）
    # 4473 条 / 4413 唯一地址，其中 1291 条走国内非标端口（808/8081/9003/9000/1935/998…），
    # 云端测不了、但和 wnhhh 那批国内直连是同一类；https 部分是境外频道聚合。
    ("LiuQ780/m3utv", False, [
        ("iptv.m3u8", "m3u", "ipv4", "国内非标端口直连 + 补充台"),
    ]),
    ("Metruee/IPTV4self", True, [
        ("output/cn.m3u", "m3u", "ipv4", "自测央视/卫视"),
        ("output/iptv.m3u", "m3u", "ipv4", "全量含国际"),
    ]),
]


def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stdout.strip()


def repo_meta(repo):
    out = sh(["gh", "api", f"repos/{repo}",
              "--jq", "{pushed_at,default_branch,stargazers_count,license:.license.spdx_id,archived}"])
    try:
        return json.loads(out) if out else {}
    except Exception:  # noqa: BLE001
        return {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--meta", action="store_true")
    a = ap.parse_args()
    os.makedirs(SRC, exist_ok=True)

    old = {}
    if os.path.exists(REG):
        try:
            with open(REG, encoding="utf-8") as f:
                for r in json.load(f)["repos"]:
                    old[r["repo"]] = r
        except Exception:  # noqa: BLE001
            pass

    repos, total_files, total_bytes = [], 0, 0
    for repo, star, files in CATALOG:
        m = repo_meta(repo)
        branch = m.get("default_branch") or "main"
        entry = {
            "repo": repo,
            "url": f"https://github.com/{repo}",
            "starred_by_user": star,
            "default_branch": branch,
            "pushed_at": m.get("pushed_at"),
            "stars": m.get("stargazers_count"),
            "license": m.get("license"),
            "archived": m.get("archived", False),
            "files": [],
        }
        for path, fmt, stack, note in files:
            qpath = quote(path, safe="/")
            url = f"https://raw.githubusercontent.com/{repo}/{branch}/{qpath}"
            local = os.path.join(SRC, f"{repo.replace('/', '__')}__{path.replace('/', '_')}")
            entry["files"].append({"path": path, "url": url, "fmt": fmt,
                                   "stack": stack, "note": note,
                                   "local": os.path.relpath(local, ROOT)})
            if not a.meta:
                try:
                    req = urllib.request.Request(url, headers={"User-Agent": UA})
                    t0 = time.time()
                    with urllib.request.urlopen(req, timeout=45) as r:
                        body = r.read()
                    with open(local, "wb") as f:
                        f.write(body)
                    total_files += 1
                    total_bytes += len(body)
                    print(f"  ok {len(body):>9,} {time.time()-t0:5.1f}s  {repo}/{path}")
                except Exception as e:  # noqa: BLE001
                    print(f"  FAIL          {repo}/{path}: {e}", file=sys.stderr)
        repos.append(entry)

    payload = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "reference_feeds": [
            {"name": "iptvs.hacks.tools（用户 2026-12-13 推荐的全球直播源搜索站）",
             "note": "页面受 Cloudflare 人机校验保护，脚本侧 curl 一律 403，浏览器内可直接浏览；"
                     "分类列表页给出形如 https://iptv.hacks.tools/domestic/IPv4 直播源/category/<分类>/m3u "
                     "的预览地址，真实订阅文件放在 live.hacks.tools。抽查香港分类可见其 #EXTINF 频道名与流"
                     "并不对应（如 tvg-name=Animax(HK) 却指向 cctv-5），质量参差，因此未并入自动测速。",
             "verified_urls": {
                 "站点首页": "https://iptvs.hacks.tools/",
                 "香港频道订阅（页面显示）":
                     "https://live.hacks.tools/tv/ipv4/categories/hong_kong.m3u"},
             "unverified_pattern":
                 "https://iptv.hacks.tools/domestic/IPv4 直播源/category/<分类名称>/m3u"},
        ],
        "note": "Upstream IPTV playlist registry. star:true entries are repos "
                "Cavio starred on GitHub; iptv-org is the global reference feed.",
        "source_count": len(repos),
        "file_count": sum(len(r["files"]) for r in repos),
        "repos": repos,
    }
    with open(REG, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    print(f"\nsources.json: {len(repos)} repos / {payload['file_count']} files; "
          f"downloaded {total_files} ({total_bytes/1e6:.1f} MB)")


if __name__ == "__main__":
    main()
