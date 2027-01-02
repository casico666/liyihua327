# liyihua327-cool · 每日实测 IPTV 直播源

> 自动搜集 GitHub 上近期活跃维护的公开直播源，逐条本地实测延迟与可播放性，
> 只保留真正拉得动流的线路，按 **央视 → 地方台 → 港澳台 → 国际频道 → 其他** 五组顺序输出。
> （2026-12-13 19:42 起按本人要求由原来的「中国大陆 / 港澳台 / 国际频道」三分类改为这五组，
> 线路一条没增没减，只是重新分组、重新排序。）

- **本次生成时间**：2027-01-02 19:00 **晚间检查换源轮**（Asia/Shanghai；在 06:00 早间成品 448 条 / 274 频道（`e259503`）的基线上，
  对现有 448 条线路逐条强制 IPv4 重测（并发 24，40 s：首轮可拉 333 / 非标端口跳过 30 / 失败 85）→ 低并发（并发 6）复测 2 轮（`work/recheck-0102e.py`：204 条 → 185 可拉 89 s；118 条 → 112 可拉 63 s）→ `work/merge-0102e.py` 取中位数 → 可拉 412 / 非标端口跳过 30 / 失败 6 →
  `work/verify-dead-0102e.py`（并发 3、5 轮）复核 6 条：中天亞洲台 5/5 613 ms 恢复；东森洋片台 hrtv 0/5 → 后 4/4 2,747 ms、八大娱乐台 hrtv 0/5 → 后 4/4 2,767 ms；**确认失效 3 条**：八大第一台 hrtv（0/5 + 0/4 timeout）、CCTV-9 第 2 路 `192.151.150.154` 与 CCTV-16 第 2 路 `173.208.234.146`（均 0/5 connect_error）。
  `python3 scripts/fetch_sources.py`（**77/79 成功，14.9 MB**；`doulinwan/aptv-live/out/tv.m3u`、`out/tv.txt` 仍 404 沿用旧缓存，第 15 日）→
  `work/e0102e-cands.py --conc 16` 对 4 条死线 + 60 个 >1000 ms 首路收集 1,603 条候选（90 可拉，多被 `catvod.com` 占位污染，已剔除）+ `work/srcsearch-0102e.py` 扫新抓 `src/` 给 15 个目标台收集 567 条候选（34 可拉）→ `work/verify-list-0102e.py`（并发 4、4 轮）复核 16 条 → 采纳 3 条（CCTV-9 / CCTV-16 第 2 路按 LiuQ780 19:10 新版同台另挑，BBC One 新入口 4/4 779 ms）→ `work/apply-0102e.py`（未跑 `--stage build` / `--stage priority`，按 plan 手工改写 dist）→ **448 条 / 274 频道**（换 2、删 1、新增 1；URL 集合 445 不变 / 3 换掉或删除 / 3 新增）。
  最终产物用 `work/spotcheck-0102e.py` 抽查 3 轮 20 条（seed 20261230 / 20261231 / 20270101）→ **55/60 = 92%**。
- **上游**：25 个 GitHub 仓库 / 79 个播放列表（其中 22 个是仓库主人加星的活跃源），本次 77/79 下载成功（14.9 MB；`doulinwan/aptv-live` 的 `out/tv.m3u`、`out/tv.txt` 404 第 15 日）；`wnhhh/iptv-list` 19:07:18 版（1,249 频道 / 1,389 条）、`LiuQ780/m3utv` 11:31 CST 版（14,999 条 / 3.52 MB）
- **本轮 `scripts/test_streams.py` 改动**：无（与早间版相同，md5 `8f8c8ff38b83b3d08dd30651109288a0`）
- **抽查**：随机 20 条三轮（跳过央视 LiuQ780 组与 8 条港台白名单第 1 路，候选池 402 条）→ seed 20261230 **19/20 = 95%**（浙江数码时代 `ali-m-l.cztv.com` `segment_fail`）、seed 20261231 **18/20 = 90%**（浙江公共新闻、浙江经济，均 `ali-m-l.cztv.com` `segment_fail`）、seed 20270101 **18/20 = 90%**（之江纪录、中国蓝新闻，均 `ali-m-l.cztv.com` `segment_fail`），合计 **55/60 = 92%**；5 条失败全是晚高峰 `ali-m-l.cztv.com` 抖动，低并发 3 轮复测：浙江数码时代 / 浙江公共新闻 / 浙江经济 仍 0/3，之江纪录 3/3 650 ms、中国蓝新闻 3/3 1,748 ms 恢复
- **与上一版对比**（2027-01-02 06:00 早间全量轮：448 条 / 274 频道，`e259503`）：**448 条 / 274 个频道**（线路 0、频道 0；445 条 URL 不变、3 条换掉或删除、3 条新增）
- **各组变化**：央视 38 条 / 20 频道（数量持平；**CCTV-9 第 2 路** 死线 `192.151.150.154` → `http://112.123.243.37:50085/tsfile/live/0010_1.m3u8?key=txiptv&playlive=0&authid=0`、**CCTV-16 第 2 路** 死线 `173.208.234.146` → `http://122.136.195.178:8085/hls/16/index.m3u8`（均按 LiuQ780 19:10 新版列表同台另挑，非标端口同属国内直连，按规则不参与云端淘汰）；其余 36 条 LiuQ780 线路未动）、
  地方台 230 条 / 133 频道（持平；海峡卫视 `168.sryze.cc` 早间抽查 timeout，本轮 4/4 59 ms 恢复，第 2 路 `by4.nty.tv189.cn` 在位；>1000 ms 首路 60 个留观未换，多为 `cztvcloud` / `jlntv` / `shangyan` 晚高峰）、
  港澳台 131 条 / 94 频道（−1 条 / 持平：**删 八大第一台 第 2 路 hrtv**（0/5 + 0/4 timeout；第 1 路 `176868.cloud` 846 ms 在位）；hrtv 其余 6 条在晚间低并发复核全部可拉但偏慢（东森电影台 4/4 918 ms、TVB少儿 4/4 2,201 ms、公视 4/4 2,381 ms、民视影剧台 2nd 4/4 2,732 ms、东森洋片台 4/4 2,747 ms、八大娱乐台 4/4 2,767 ms），均留观；中天亞洲台 `176868.cloud` 5/5 613 ms 稳定）、
  国际频道 49 条 / 27 频道（+1 条 / 持平：**BBC One 新增第 2 路** `https://n-5-2.eu.cdn-redge.media/livehls/oeu/mt/live/bbc_one/live.livx/playlist.m3u8`（来自 `nmww/iptv-hunter`，并发 4、4 轮 779 ms，严格复核真直播 720p h264，截帧与现役 `r.eu.cdn-redge.media` 同一画面、同一后端）；现役第 1 路 `r.eu` 4/4 997 ms 在位；**TRT 2 仍缺**（`tv-trt2.medya.trt.com.tr` 0/4 `http_403`）；CNBC Asia、农林卫视、CCTV文化精品 仍缺）
- **Kenji 第 11 份报告（2027-01-02 18:13–18:17）独立复核**：
  ① **`catvod.com` 仍是占位假直播**：19:10 CST 实测 `https://iptv.catvod.com/catvod.php?id=gdws`、`https://iptv.catvod.com/live.php?id=CCTV5%2B&line=2`、`https://iptv.catvod.com/catvod.php?id=szws` 全部 HTTP 302 → `https://www.catvod.com/backup.m3u8`——仍是 5 个 2 秒分片、`#EXT-X-PLAYLIST-TYPE:VOD` + `#EXT-X-ENDLIST` 的 10 秒占位片；报告与附件 `0-verified-playable-2027-01-02.m3u` 里的 8 条 `iptv.catvod.com` 线路（CCTV5+ 及 7 个卫视）全部不采用，成品 0 条 catvod。
  ② **BBC One 新入口** `n-5-2.eu.cdn-redge.media/…bbc_one…` 4/4 779 ms、严格复核 live（720p h264，15 段、无 ENDLIST）；截帧与现役 `r.eu.cdn-redge.media/…bbc_one…` 完全同一画面（同一后端同一流）→ 采纳为 BBC One 第 2 路。`one.st23.lol/hls/bbc/index.m3u8` 上游今日已改名 BBC Earth Turkiye，继续排除出 BBC One。
  ③ **TRT 2** `tv-trt2.medya.trt.com.tr/master.m3u8`：本节点 0/4 + 0/1 `http_403`（Kenji us-west-2 报 574 ms，疑地区差异）→ 未恢复，仍缺。
  ④ **hrtv**：本成品 7 条 hrtv 线路（无凤凰 hrtv；凤凰中文 / 资讯 / 香港 用 8445 白名单 + `cdn.qd.je` 163189 289–357 ms、`cdn5.163189.xyz` 68 ms）。晚间 19:2x 实测除 八大第一台 hrtv 0/5 + 0/4 timeout（已删）外，其余 6 条 4/4 可拉但 0.9–2.8 s 偏慢（晚高峰），未删未换（候选中无更优替代）。
  ⑤ **海峡卫视 `168.sryze.cc`**：早间唯一抽查失败项，本轮 4/4 59 ms 恢复，两路皆在位。
  ⑥ **`akiralereal/iptv` / `nmww/iptv-hunter`**：`akiralereal/iptv`（`IPTV.m3u` 20 条 + `IPTV-overseas.m3u` 41 条 = 61 条）核对无本表需要的掉线台（多为境外 FAST 体育 / 时尚与苏州等地方台，且苏州等已在本表）→ 未取用；`nmww/iptv-hunter`（25,402 条）扫到并实测仅取 BBC One 新入口 1 条，无 东森洋片台 / 八大娱乐台 / 公视 等更优线路（只另有一条 `211.72.174.95:8116/0.ts` 非标端口）→ 未改 `sources.json`。
- **白名单 8 条第 1 路逐条核对在位、未参与比较替换**：翡翠台 `https://cdn3.indevs.in/stream/tvb/fct/`（446 ms；第 2 路 `http://cdn3.indevs.in/stream/live/hlt/` 614 ms 本轮通过；第 3 路 `https://cdn.qd.je/163189.php?id=fct` 356 ms）；
  明珠台第 1 路 `183.62.8.58:50085/…0018_1`（wnhhh，非标端口）+ 第 2 路 `https://cdn.qd.je/163189.php?id=mzt` 359 ms；
  凤凰中文第 1 路 `221.7.175.154:8445/…1020_1`（非标端口）+ 第 2 路 `https://cdn.qd.je/163189/fhzw` 289 ms；凤凰资讯第 1 路 `221.7.175.154:8445/…1021_1` + 第 2 路 `https://cdn.qd.je/163189.php?id=fhzx` 357 ms；
  TVB Plus `pull-f5…tvbp.flv` 158 ms + `cdn5.163189.xyz/163189/tvbp` 276 ms；无线新闻台 `pull-f5…wxxw.flv` 162 ms + `https://cdn.qd.je/163189.php?id=wxxw` 346 ms；新唐人亚太 `aplive200` 375 ms；新唐人美东 `HD-NY` 1,531 ms（写死第 1 路不动）
- **央视 38 条 / 20 频道**：整组仍来自 LiuQ780 国内直连（29 条非标端口跳过，9 条可测：CCTV-4K 775 / 1,638 ms、CCTV-17 964 / 1,687 ms、CCTV-5+ 1,272 ms、CCTV-11 1,350 ms、CCTV-6 1,382 ms、CCTV-8 2,325 ms、CCTV-8K 2,693 ms）；按规则不参与云端淘汰，仅对 2 条确认死掉的第 2 路按 LiuQ780 新版同台另挑替换

## 文件说明

| 文件 | 内容 | 条目 |
|---|---|---|
| `liyihua327-cool.m3u` | **主文件**：全部测通线路，按 央视 → 地方台 → 港澳台 → 国际频道 → 其他 五组排列 | 448 |
| `liyihua327-cool.txt` | 主文件的 TXT 版（TVBox / 影视仓直接导入，`#genre#` 分组同上） | 448 |
| `iptv-cn.m3u` | 仅中国大陆（同一文件内先 央视 38 条、再 地方台 230 条） | 268 |
| `iptv-hktw.m3u` | 仅港澳台 | 131 |
| `iptv-intl.m3u` | 仅国际频道（CNN / BBC / NHK 等） | 49 |
| `iptv-all.m3u` / `iptv-all.txt` | 与主文件内容一致（兼容旧文件名） | 448 |
| `iptv-unverified.m3u` | 备用池：云端测不通、但国内网络有机会可用的源（已去掉提到央视主力的线路，分组标签同五组） | 972 |

### 分组口径（2026-12-13 19:42 起）

| 顺序 | 分组 | 内容 | 当前 |
|---|---|---|---|
| 1 | `央视` | CCTV 系（CCTV-1 ~ 17、CCTV-4K、CCTV-5+，以及带 CCTV 名头的付费频道）；线路全部来自 `LiuQ780/m3utv`，组内按台号排 | 20 频道 / 38 条 |
| 2 | `地方台` | 各省卫视（含金鹰卡通、卡酷少儿、哈哈炫动等上星频道）+ 各省市地方频道；组内卫视排前面 | 133 频道 / 230 条 |
| 3 | `港澳台` | 香港、澳门、台湾频道（含 8 个白名单台，第 1 路国内直连 / 官方直链优先） | 94 频道 / 131 条 |
| 4 | `国际频道` | CNN、BBC、NHK、Arirang、TRT World 等，以及 CGTN 英/纪录/法/西/俄/阿 | 27 频道 / 49 条 |
| 5 | `其他` | 落不进前四组的频道（兜底位；当前 0 条，所以 m3u/txt 里暂不出现这一组） | 0 频道 / 0 条 |

- 分组顺序与规则写在 `scripts/test_streams.py`（`GROUP_ORDER` / `group_of()`），`--stage build`
  和 `--stage priority` 每次都会按这个顺序重排，`--stage priority` 幂等（连跑两次文件不变）。
- 央视组内按台号排（CCTV-1 → 17，5+ 紧跟 5，4K/8K 排末尾）；港澳台、国际频道组内保持原有线路顺序，
  白名单 8 条（翡翠台、新唐人亚太台、新唐人美东等）的线路与先后完全没变。

## 直接使用

播放器里填订阅地址即可（TiviMate / iPlayTV / APTV / Kodi / TVBox / 影视仓 都支持）：

```
https://raw.githubusercontent.com/casico666/liyihua327/main/liyihua327-cool.m3u
```

TXT 格式（TVBox、影视仓「直播源」栏）：

```
https://raw.githubusercontent.com/casico666/liyihua327/main/liyihua327-cool.txt
```

分地区：

```
https://raw.githubusercontent.com/casico666/liyihua327/main/iptv-cn.m3u
https://raw.githubusercontent.com/casico666/liyihua327/main/iptv-hktw.m3u
https://raw.githubusercontent.com/casico666/liyihua327/main/iptv-intl.m3u
```

## 频道覆盖

**央视（20 个频道 / 38 条线路）** —— 2026-12-13 20:05 起整组改用 `LiuQ780/m3utv` 的对应频道
- CCTV-1 ~ CCTV-15、CCTV-5+ 体育赛事：除 CCTV-4 外每台 2 条，全部是 LiuQ780 里的国内 IPTV 直连
  （2026-12-27 这版（LiuQ780 12-27 03:00 CST 更新）：第 1 路按台在 `221.221.137.78:8000/tsfile/live/000N_1.m3u8?key=txiptv&playlive=1&authid=0`
  （CCTV-1/2/5/5+/6/7/9/10/12/13/16）与 `110.241.189.123:808/hls/N/index.m3u8`（CCTV-3/8/11/14/15）之间分工；
  第 2 路取第一个不同 IP 段的 `122.141.60.94:8888/tsfile/live/000N_1.m3u8?key=txiptv&playlive=1&authid=0`
  （CCTV-3/8/11/14/15）或 `110.241.189.123:808/hls/N/index.m3u8`（其余台）；
  **CCTV-4** 仅有 1 条公网线 `221.221.137.78:8000/tsfile/live/0004_1.m3u8`——LiuQ780 里它的 `host.docker.internal:5000` 本机代理仍被 `_liuq_usable()` 过滤）
- CCTV-16 奥林匹克：LiuQ780 给了 2 条，LiuQ780 线路共 33 条。
- CCTV-17：LiuQ780 里没有这个台，保留 2 条云端测通线路（`http://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-17-HQ/G_CCTV-17-HQ.m3u8` 393 ms、`https://piccpndali.v.myalicdn.com/audio/cctv17_2.m3u8` 716 ms）。
- CCTV-4K 超高清：LiuQ780 里没有 4K，用云端实测通过的上游 2 条（`8.134.101.151/cctv4k` 631 ms、`8.134.101.151/cctvnews.php?id=cctv4k` 1,008 ms）。
- CCTV-8K：1 条——`8.134.101.151/cctv8k` 622 ms（浏览器 UA 防盗链 → `aad.mp4`，播放器 UA 302 到真流）。原第 2 条 `206.187.210.30/sf/yt.php?l=1&type=play&id=cctv8k` 12-26 晚核实为快手 12 秒点播样片（`djvod.ndcimgs.com`，所有台同一条）→ `placeholder_vod` 删除。
- CCTV文化精品：LiuQ780 里没有；原唯一源 `live.264788.xyz/.../yangshiwenhuajingpin` 12-26 晚整站 302 到 `static.tv.darwinchow.com/status/error_account_pirated.mp4`（任何 UA 都是报错片）→ `placeholder_pirated` 删除；12-27 早复核 12 条候选仍全败、暂无替代 → 仍缺台。


**地方台（133 个频道 / 230 条线路）**
- 01-02 早：3 轮复核救回 句容党建 / 句容生活（`jrlive.jrntv.com` 3/3 480 ms）、新沂生活（`live.xysrmt.cn` 3/3 356 ms）、汶川新闻综合（`ysxtv.cn` 3/3 412 ms）、安徽卫视（`piccpndks…anhui_2` 3/3 559 ms）、延边卫视（`srs.iybtv.cn` 3/3 516 ms）、南宁影视娱乐（`hls.nntv.cn` 3/3 625 ms）、怀仁综合（705 ms）、长春综合 / 松原新闻综合 / 前郭综合（`stream2.jlntv.cn` 3/3 455 / 477 / 480 ms）、吉林市新闻综合（625 ms）、农安新闻综合（665 ms）；**剔除 catvod.com 10 秒 VOD 占位 32 条**（31 个卫视各 1 条 + 三沙卫视 2 条）→ **三沙卫视 掉台**、卫视改用第 2 路真线；**康巴卫视 掉台**（`8.134.101.151/kangba` 变 `placeholder_vod`，71 条候选 0 可拉）；160 条地方台上限轮换：新增/回归 天祝综合、浙江留学、浙江民生休闲、河北农民、苏州4k、广西国际、平泉综合、任丘综合、福州少儿 (FZTV-少儿)、昌黎综合、津南一套、余姚新闻综合 (576p)、汾西综合、武进生活 (576p)、武进新闻 ×2、上虞1新闻综合 (720p)、嵊泗综合；挤出 萧山新闻综合、嵊州新闻综合、浙江经济生活（同流以「浙江经视」在位）、上虞文化影院、新沂新闻、东阳影视生活、普陀新闻综合、平湖民生休闲、永嘉新闻综合、新昌休闲影视 (1080p)、数码时代、延边-2、怀仁综合（已复核通过但配额所限）、古县综合、新闻综合 等；山东卫视 1→2 条，厦门卫视 / 黑龙江卫视 2→1 条
- 01-01 晚：**人间卫视 救回 2 条**（`http://4gtv.cnlive.club/channel/7ed5b6d3/index.m3u8?q=1782639885837` 4/4 180 ms + `https://5ddce30eb4b55.streamlock.net/bltvhd/bltv1/chunklist_w511254805.m3u8` 4/4 829 ms），今晨被 160 条上限挤出；其余 >1000 ms 首路留观未换（多为浙江 cztvcloud 晚高峰与 jlntv 系列，无 ≥30% 更快稳定替补）
- 01-01 早：全量重测 + 3 轮低并发复核：**山东教育卫视 救回**（`shangyan…G_SDETV` 3/3 437 ms）、**句容党建 / 句容生活 救回**（`jrlive.jrntv.com` 3/3 464 / 490 ms）、**怀仁综合 / 武进生活 救回**（810 / 877 ms）；160 条地方台上限轮换：新增上虞新闻综合、上虞文化影院、上虞新商都、兰溪新闻综合、云和新闻综合、东阳影视生活、汶川新闻综合、古县综合、南宁影视娱乐、嘉峪关综合、张掖新闻综合、延边2、新闻综合，挤出 人间卫视、浙江遂昌、嵊泗综合、浙江民生休闲、浙江经视、广西国际、浙江钱江都市、河北农民、清河经济综艺、滦平新闻、兴隆综合、昌黎综合、海宁新闻综合、祁门综合、福州生活、句容影院、平泉综合、睢宁综合 等（非死链，配额所限）
- 12-31 晚：**删 1 条死线 / 救回 人间卫视 2 条 / 换 2 台首路**：金鹰卡通 第 2 路 `phoneal.qing.mgtv.com/…` 令牌过期 `http_410` 0/5 → 删线留台（第 1 路 `shangyan…G_JINYING` 778 ms 在位）；人间卫视救回 `http://4gtv.cnlive.club/channel/7ed5b6d3/index.m3u8`（4/4 139 ms）+ `https://5ddce30eb4b55.streamlock.net/bltvhd/bltv1/playlist.m3u8`（4/4 1,019 ms）；浙江卫视 首路 → `http://ali-m-l.cztv.com/channels/lantian/channel01/1080p.m3u8`（4/4 682 ms，原 1,456 ms）；江苏卫视 两路互换：第 1 路 `shangyan…G_JIANGSU-HQ`（4/4 758 ms）、第 2 路 `8.138.7.223/tv/jsws4k.php`（4/4 1,179 ms）
- 12-30 晚：**掉 2 台 / 删 2 条死备线 / 换 3 条首路**：嘉峪关综合（`kankanlive` 双线 0/5 connect_error，无候选）、张掖新闻综合（唯一线同址 0/5，无候选）掉台；删 三沙卫视 第 2 路 `livessws.hnntv.cn/live/ssws_260111hnntv.m3u8`（404 0/5，第 1 路 `iptv.catvod.com?id=ssws` 108 ms 在位）、安多卫视 第 2 路 `play.kankanlive.com/live/1711956137852982.m3u8`（0/5，第 1 路 `8.134.101.151/anduo` 626 ms 在位）；换 延边卫视 → `https://srs.iyb983.cn/video/CYS/index.m3u8`（4/4 275 ms，原 1,124 ms）、延边2 → `https://srs.iybtv.cn/video/YBTV21/index.m3u8`（4/4 863 ms，原 1,305 ms）、延边-2 → `http://stream5.jlntv.cn/wq/playlist.m3u8`（4/4 1,317 ms，原 5,525 ms）。留观未换（>1000 ms 无 ≥30% 更快稳定替补）：南宁影视娱乐 4,859 ms、开化国家公园 4,381 ms、开化新闻综合 4,004 ms、庆元综合 3,506 ms、兰溪新闻综合 3,329 ms、余姚综合 3,308 ms 等（多为 `l.cztvcloud.com` 晚高峰偏慢）
- 12-30 早：全量重测后按延迟重排，160 条地方台上限轮换进出：新增/回归 **松阳综合、新昌生活、普陀新闻综合、嵊泗综合、数码时代、延边2、任丘综合、武进生活 (576p)、武进新闻 (576p)**；被上限挤出的有 嵊州综合（改名 嵊州新闻综合）、新昌休闲影视（并入 新昌生活，同一 `SXxinchang2`）、新沂新闻、天祝综合、苏州4k（旧线 probe 仍通过、非死链，配额所限），古县综合 0/4 timeout 确认失效；TW台视新闻 并入 台视新闻、好消息二台 并入 好消息电视台（上游同名同 URL 去重）。
- 12-29 晚：**换 3 条第 1 路 + 金鹰卡通 第 2 路**：浙江少儿 第 1 路 `http://ali-vl.cztv.com/channels/lantian/channel008/360p.m3u8`（1,180 ms）→ `http://ali-m-l.cztv.com/channels/lantian/channel008/1080p.m3u8`（4/4 716 ms，1080p）；浙江教科影视 第 1 路 `http://ali-vl.cztv.com/channels/lantian/channel004/360p.m3u8`（1,181 ms）→ `https://ali-xwl.cztv.com/live/channel041080Pnew.m3u8`（4/4 720 ms，1080p；第 2 路 `ali-m-l channel04` 1080p 699 ms 未动）；延边-2 第 1 路 `https://srs.iyb983.cn/video/ybtv2/index.m3u8`（3,655 ms）→ `http://stream5.jlntv.cn/wq/playlist.m3u8`（4/4 1,279 ms；第 2 路 `stream8.jlntv.cn/ljtv` 1,201 ms 未动）；金鹰卡通 第 2 路 mgtv 旧 token（`http_410` 0/5）→ 新 token `https://phoneal.qing.mgtv.com/nn_live/nn_x64/Y2RuZXhfaWQ9…/JYKTMPP360.m3u8`（4/4 224 ms；第 1 路 `shangyan G_JINYING` 786 ms 未动）；留观未换：张掖新闻综合 5,782 ms、嘉峪关综合 4,649 ms、南京新闻综合 3,728 ms、南宁影视娱乐 3,388 ms、井研综合 2,826 ms、古县综合 2,744 ms、昌黎综合 2,683 ms、太谷新闻综合 2,569 ms、句容系列 1–2 s 等（无 ≥30% 更快稳定替补或无候选）
- 12-29 早：全量重测后按延迟重排，160 条地方台上限轮换进出：新增/回归 **新沂生活、新沂新闻、中国蓝新闻、南宁都市生活、古县综合、怀仁综合、井研综合**（另 新昌休闲影视 即原来的 新昌生活 同一条 `SXxinchang2`，上游改名）；被上限挤出的有 永嘉新闻综合、武义新闻综合、松阳综合、洞头综合、新昌生活、汪清综合、河北农民、津南一套、梨园、泸县新闻综合、任丘综合（旧线 probe 仍通过、非死链，只是配额所限）；延边卫视 / 江苏卫视 2→1 条；延边-2 第 1 路回到 `https://srs.iyb983.cn/video/ybtv2/index.m3u8`（263 ms）。
- 12-28 晚：**换 4 条首路**：浙江卫视 第 1 路 `https://ali-xwl.cztv.com/live/channel011080Plxw.m3u8`（1,110 ms）→ http 同址 `http://ali-xwl.cztv.com/live/channel011080Plxw.m3u8`（4/4 中位 104 ms）；浙江国际 第 1 路 `https://ali-xwl.cztv.com/live/channel101080Plxw.m3u8`（1,589 ms）→ `http://ali-m-l.cztv.com/channels/lantian/channel010/1080p.m3u8`（4/4 689 ms）；安多卫视 第 1 路 `play.kankanlive.com`（2,541 ms）→ `http://8.134.101.151/anduo`（4/4 1,095 ms；浏览器 UA 302 到 aad.mp4，播放器 UA 302 到 `shangyan G_ANDUO` 真流）；延边-2 第 1 路 `https://srs.iyb983.cn/video/ybtv2/index.m3u8`（5,365 ms）→ `http://stream5.jlntv.cn/wq/playlist.m3u8`（4/4 1,231 ms）；
  **删 1 条 / 掉 1 台**：海绵宝宝 `https://live.metshop.top/douyu/3949681` 6 轮 0/6 `too_few_bytes`（上游同 URL 无其他候选）→ 该台从地方台移除；
  留观未换（>1000 ms 无 ≥30% 更快稳定替补）：张掖新闻综合 9,107 ms、津南一套 5,154 ms、嘉峪关综合 4,994 ms、新昌休闲影视 3,124 ms、南宁影视娱乐 2,936 ms、东莞新闻综合 1,197 ms 与浙江 cztvcloud / `stream2.jlntv.cn` 系列
- 12-28 早：全量重测后按延迟重排，160 条地方台上限轮换进出：新增/回归 **嵊州综合、嵊州综合 (720p)、嘉兴新闻综合、上虞1新闻综合 (720p)、新昌休闲影视 (1080p)、南京教科、南京新闻综合、南宁影视娱乐、名山综合、太谷新闻综合、广西国际、梨园、海绵宝宝、福州广播电视台新闻综合频道 (FZTV-1) (1080p)、福州广播电视台都市生活频道 (FZTV-3) (1080p)、福州电视台少儿频道 (FZTV-少儿) (1080p)、苏州4k、韩国EBS少儿、新闻综合 (×2)**；被 160 条上限挤出的有 浙江休闲台、浙江公共新闻、浙江教育、浙江数码时代、浙江留学、浙江经济生活、浙江经视、浙江遂昌、浙江钱江都市、浙江钱江频道、中国蓝新闻、古县综合、清河经济综艺、白银综合 等（旧线 probe 仍通过、非死链，只是配额所限；浙江系多为同一流的不同命名）；卫视 43 个全在、数量不变（多数换到 `cdn.metvbox.stream` / `shangyan G_*` / `iptv.catvod.com` 快线，快的 63–70 ms）。
- 12-27 晚：**换 3 条**：江苏卫视 快慢线对调（第 1 路改 `http://shangyan…/G_JIANGSU-HQ` 3/3 中位 731 ms，https 同址 1,049 ms 放第 2 路备用——原第 1 路 https 晚高峰 1,975 ms）；安多卫视 第 1 路 `play.kankanlive.com`（4 轮 2,478 ms）→ `http://8.134.101.151/anduo`（3/3 743 ms，VLC 302 真流；个别轮有 placeholder_vod 抖动）；海峡卫视 第 2 路 `cdn.qd.je?id=hxws2`（variant_fail 0/4）→ `https://10.fast.hidns.vip/163189/hxws/`（3/3 95 ms）；
  **删 4 条**：金鹰卡通 第 2 路旧 token 410（新 token phoneal 复核 3/3 158 ms 后很快 403，改删不换；第 1 路 `shangyan G_JINYING` 795 ms 在位）；上虞新商都 重复线 URL 带字面 `\r\n`（0/4）；余姚新闻综合 / 云和新闻综合 无 token 重复线（cztvcloud segment_fail 0/4，带 token 的第 1 路仍在）；
  留观未换（>1000 ms 无 ≥30% 更快替补）：津南一套 9,625 ms、嘉峪关综合 6,434 ms、白银综合 5,694 ms、余杭综合 5,726 ms、亳州农村 2,646 ms、东莞新闻综合 1,798 ms、泸县新闻综合 1,546 ms 与浙江 cztvcloud 系列
- 12-27 早：**康巴卫视 回归**（`http://8.134.101.151/kangba` 435 ms；昨夜因快手占位线删掉后，今天该 https 直链 probe 通过）；新增/回归 **之江纪录、古县综合、泸县新闻综合、浙江留学**；160 条地方台上限挤出 **缙云新闻综合、缙云综合、祁门综合**（旧线 probe 仍通过，非死链，只是配额所限）与 **新昌休闲影视 (1080p)**（https 版 connect_error；同流 http 版以「新昌生活」在位）；
  卫视大面积换快线（全量重测后按延迟重排）：**湖南卫视** 第 2 路 快手录播 → 芒果 `hlsal-ldvt.qing.mgtv.com/…/HNWSZGST.m3u8` 663 ms（第 1 路 `iptv.catvod.com?id=hunws` 79 ms 仍在）；**江苏卫视** 第 1 路 `8.138.7.223/tv/jsws4k.php` connect_error → `https://shangyan-livod-cdn.cmsrict.com/gitv_live/G_JIANGSU-HQ/G_JIANGSU-HQ.m3u8` 614 ms + http 同址 707 ms（原第 2 路 `xxqg1.php?id=jsws` 1,284 ms 退下）；浙江、东方、北京、广东、深圳、山东、安徽、湖北、四川、河南、江西 等台改走 `iptv.catvod.com/catvod.php?id=…` 或 `shangyan G_*` 快线（多为 50–430 ms）；**安多卫视** 第 1 路换 `play.kankanlive.com/live/1711956137852982.m3u8`（1,719 ms）；**湖南卫视/金鹰卡通** 第 2 路 `phoneal.qing.mgtv.com` 新 token；
  留观未换：东莞新闻综合 1,922 ms、云和新闻综合 1,893 ms、东阳影视生活 1,875 ms 等照旧；江苏 `jsws4k.php`（上轮 2,282 ms 的 litchi HLS）今晨 connect_error 未入选（按上轮口径留观）。
- 12-26 晚：**删 5 条假活占位 → 康巴卫视、农林卫视 掉台**：`206.187.210.30/sf/yt.php?type=play&id=...` 实为快手 12 秒点播样片（`djvod.ndcimgs.com`，所有台同一条）→ 安多卫视第 2 路 1 条、康巴卫视 2 条、农林卫视 2 条全部 `placeholder_vod` 删除（安多卫视第 1 路 `8.134.101.151/anduo` 仍在；康巴卫视仅剩候选 `8.134.101.151/kangba` 上游 `shangyan G_KANGBA` 空列表 no_segment、农林卫视 `shangyan G_NONGLIN` 空列表，均无可用替代）；
  换 6 条：**湖南卫视**第 2 路 `8.138.7.223/tv/api.php?id=hnws4k`（`add.mp4` 占位）→ 芒果 `hlsal-ldvt.qing.mgtv.com/.../HNWSZGST.m3u8`（3/3 957 ms）；**海峡卫视**第 1 路 `migu3.php?id=hxws`（→`aad.mp4` 占位）→ `http://cdn5.163189.xyz/163189/hxws`（3/3 约 64 ms）；**金鹰卡通**第 1 路 `live.264788.xyz/.../jinyingkatong`（报错片）→ `https://phoneal.qing.mgtv.com/.../JYKTMPP360.m3u8`（3/3 335 ms）、第 2 路 410 死链 → `shangyan G_JINYING`（3/3 521 ms）；**天津卫视**快慢线对调（第 1 路改 https shangyan 3/3 1,057 ms，原 qcloud 2,839 ms 放第 2 路留作备用）；**兵团五师双河**第 1 路 `?zxinjd` 2,743 ms → `?fbl=`（3/3 725 ms）；
  留观未换：江苏卫视 `jsws4k.php` 现回传 `litchi-play-encrypted.jstv.com/4klive/jsws4kpro.m3u8`（不是 Kenji 报告说的 MP4，4/4 可拉但 2,282 ms，无更快候选）；安徽卫视 restream 2,208 ms、东南卫视 1,884 ms、浙江 cztvcloud / `play.kankanlive.com`（津南一套 8,153 ms、嘉峪关综合 4,628 ms）、`jwcdnqx.hebyun.com.cn`、`stream2.jlntv.cn` 系列照旧留观
- 12-26 早：160 条上限轮换——回归/新增 津南一套、洞头综合、缙云新闻综合、缙云综合、浙江遂昌、浙江经济生活、浙江数码时代、嵊泗综合、浙江教育、浙江公共新闻、浙江钱江频道、浙江休闲台、浙江经视、祁门综合、清河经济综艺、浙江钱江都市、河北农民、白银综合；被挤出 新沂新闻、新沂生活、南宁都市生活、之江纪录、南京新闻综合、上虞1新闻综合、嘉兴新闻综合、福州少儿、韩国EBS少儿、新闻综合、南京教科、梨园、兵器科技、名山综合、太谷新闻综合、南宁影视娱乐 等（其中之江纪录 / 南宁都市生活 / 南京新闻综合 / 嘉兴新闻综合 / 新闻综合 / 南京教科 / 福州少儿 旧线 probe 仍通过，非死链，只是 160 条配额所限）；东南卫视第 2 路 2,057 ms 最慢照旧留观
- 12-25 晚：换 1 条首路——江苏卫视第 1 路 `http://8.138.7.223/tv/jsws4k.php`（5 轮中位 1,850 ms）→ `http://shangyan-livod-cdn.cmsrict.com/gitv_live/G_JIANGSU-HQ/G_JIANGSU-HQ.m3u8`（3/3，中位 791 ms）；第 2 路 `xxqg1.php?id=jsws` 1,470 ms 未动；其余 238 条无掉台，嘉峪关综合 7,728 ms、张掖新闻综合 3,644 ms、浙江 cztvcloud 晚高峰 1.0–7.7 s 照旧留观
- 12-25 早：160 条上限轮换——回归/新增 康巴卫视、农林卫视、武义新闻综合、永嘉新闻综合、浙江教科影视、汪清综合、福州少儿、亳州农村（2 条）、延边-2；被挤出 文成综合、长春综合、白山新闻综合、通化新闻、任丘综合、吉林市新闻综合、农安新闻综合、平泉综合、嘉兴新闻综合 等（旧线 probe 仍通过，非死链，只是 160 条配额所限）；东南卫视 2→1 条
- 12-24 早：160 条上限轮换——回归/新增 上虞新商都、庆元新闻综合、中国蓝新闻、兵团五师双河新闻综合；被挤出 永嘉新闻综合、汪清综合、沐川综合、汶川新闻综合、河北农民、延边-2、广西国际、亳州农村、福州少儿、泸县新闻综合（其中只有 亳州农村 2 路 404/variant_404 真失效，福州少儿旧线 TTFB 8.7 s；其余不是死链、上游仍在）
- 12-23 早：160 条上限轮换——回归 人间卫视、南京教科、南京新闻综合、南宁都市生活、泸县新闻综合、福州少儿、蕭山生活頻道 (720p)、韩国EBS少儿；被挤出 上虞新商都、中国蓝新闻、嵊泗综合、庆元新闻综合、洞头综合、津南一套、浙江休闲台、浙江公共新闻（不是死链，上游仍在）
- 12-22 晚：贵州卫视第 1 路 `live.264788.xyz`（1,070 ms）→ `cdn.metvbox.stream`（3/3，115 ms）；浙江国际第 1 路 `ali-xwl.cztv.com`（1,940 ms）→ `ali-m-l.cztv.com/channels/lantian/channel010/1080p.m3u8`（3/3，912 ms）；金鹰卡通第 1 路 mgtv 旧 token（410）→ wnhhh 新 token `phoneal.qing.mgtv.com/.../JYKTMPP360.m3u8`（3/3，253 ms）
- 12-22 早：回归 广德生活、武义 / 永嘉 / 汪清 / 洞头新闻综合、河北农民、浙江公共新闻 / 休闲台 等 8 个被地方台 160 条上限挤出的台；新增 名山综合、嵊泗综合、延边-2、汶川新闻综合、沐川综合、津南一套；余姚新闻综合 (576p)、蕭山生活頻道 (720p) 两个带码率后缀的旧名不再单列
- 12-21 晚：掉台 哈尔滨新闻综合 / 娱乐 / 资讯 / 都市咨询 / 影视 / 生活（`stream.hrbtv.net` DNS 无 A 记录，11 条全挂且无候选）、怀仁综合 1 条、古县综合 2 条（`*.live.sxmty.com` 404）；海峡卫视第 1 路换 `10.fast.hidns.vip`、金鹰卡通第 1 路换 mgtv 新 token
- 12-21 早：回归 / 新增 南宁影视娱乐、嘉峪关综合、天祝综合、怀仁综合、新沂新闻 / 新沂生活、新闻综合、梨园；掉台 兵团五师双河新闻综合（`liveout.btzx.com.cn` 404 死链）；另有 广德生活、武义 / 永嘉 / 汪清 / 洞头新闻综合、河北农民、武进生活、浙江公共新闻 / 教育 / 休闲台 因地方台 160 条上限、今天排序在前的新频道把配额占满而被挤出（不是死链，上游仍在，后续轮次可能再回来）
- 上星台 43 个：湖南、浙江、江苏、东方、北京、广东、深圳、山东、安徽、湖北、四川、
  河南、河北、江西、辽宁、黑龙江、吉林、陕西、山西、广西、云南、贵州、甘肃、
  青海、宁夏、新疆、西藏、内蒙古、海南、东南、重庆、厦门、海峡、兵团、延边、
  农林、三沙、康巴、安多，以及金鹰卡通、卡酷少儿、哈哈炫动（12-19 早新增 山东教育卫视、康巴卫视回归；12-20 早 人间卫视 暂缺；上星台 42 个）
- 省市地方台 95 个（12-20 早：新增 武义 / 永嘉 / 洞头 / 汪清新闻综合、余姚新闻综合 (576p)、蕭山生活頻道 (720p)、浙江公共新闻 / 教育 / 休闲台、河北农民、古县综合、武进生活；掉台 嵊州 / 嵊泗 / 天祝综合、苏州4k、南京新闻综合 / 南京教科、南宁影视娱乐、嘉峪关综合、名山综合、井研综合、韩国EBS少儿 等）：北京新闻、广东珠江、广州综合/新闻、哈尔滨系列、南京系列、
  浙江各市县台（浙江经视、浙江民生、浙江钱江、余姚、永嘉、洞头……）、吉林各县市台、
  福州/苏州等区县台等（12-19 早：新增/回归 东莞新闻综合、兵器科技、嘉兴新闻综合、太谷新闻综合、山东教育卫视、苏州4k、
  哈尔滨新闻综合、南京新闻 / 南京教科、南宁影视娱乐、韩国EBS少儿、井研综合、名山综合 等；
  掉台 河北农民、津南一套、延边-2、浙江休闲台 / 公共新闻 / 教育 / 数码时代 / 民生休闲 / 留学、武义 / 永嘉 / 汪清 / 洞头 / 平遥新闻综合、
  余姚新闻综合 (576p)、蕭山生活頻道 (720p) 等；浙江台名沿用上游的完整名：浙江经视 / 浙江新闻 / 浙江经济 / 浙江民生 / 浙江钱江都市等）
  （12-18 早：新增/回归 人间卫视、九台综合、广西国际、延边-2 / 延边2、敦化一套、德惠综合、句容党建、
  嘉峪关综合、天祝综合、平遥新闻综合、津南一套、广德生活、嵊泗综合、浙江民生休闲、浙江留学等；
  掉台 东莞新闻综合、兵器科技、嘉兴新闻综合、太谷新闻综合、康巴卫视、新沂生活、武进新闻 / 生活、
  永昌综合、沐川综合等（另有浙江遂昌等县级台因地方台 160 条上限被挤出））

**港澳台（94 个频道 / 131 条线路）**
- 01-02 晚：**删 八大第一台 第 2 路 hrtv**（0/5 + 0/4 timeout；第 1 路 `176868.cloud` 846 ms 在位）；中天亞洲台 `176868.cloud` 5/5 613 ms 稳定；hrtv 其余 6 条（东森电影台 918 ms、TVB少儿 2,201 ms、公视 2,381 ms、民视影剧台 2nd 2,732 ms、东森洋片台 2,747 ms、八大娱乐台 2,767 ms）4/4 可拉但偏慢留观；其余可测线路全部探通（3 条非标端口：凤凰中文 / 资讯 8445、明珠台 50085 跳过）
- 01-02 早：**3 条 `176868.cloud` 酒店源复核通过**（中天娱乐台 3/3 632 ms、中天亞洲台 2/3 306 ms、纬来电影台 3/3 926 ms）；**TVB少儿**（hrtv 3/3）回归、**八大娱乐台**、**中天新聞台**、**民视旅游台**、**明珠频道**（`10.fast.hidns.vip/163189/mzt/`）进入表内；hrtv 恢复（东森电影台 3/3 655 ms、东森洋片台 3/3 705 ms、靖天综合台、纬来电影台），4gtv 救回 中视 / 中视新闻 / 华视 / 华视新闻 / 东森新闻台 / 三立综合台 / 中天新闻台；**剔除 catvod.com 占位 4 条** → **纬来育乐台 掉台**（2 条全是占位）、东森洋片台 2→1 只留 hrtv；**卫视中文台 掉台**（`skygo.mn` 404）；TVBS 亚洲台 / 纬来电影台 / 靖天综合台 2→1 条；华视、民视综艺台、民视影剧台、东森美洲卫视、东森财经新闻台、八大第一台、华丽翡翠台 1→2 条
- 01-01 晚：**民视影剧台 救回**（`http://newtvsuper.com/play/sl3_vuhzClmRELuxF4twhjEZC3S7QKH5gbIsf7qOFtA` 4/4 301 ms）；**换 4 条第 2 路**（民视第一台 / 民视台湾台 → newtvsuper 4/4 298 / 300 ms，中天新闻台 → `8.134.101.151/ztxw` 4/4 733 ms，RTHK 31 → `cdn.metvbox.stream/…/708707.m3u8` 4/4 111 ms）；**删 4 条 hrtv 死线**：中天娱乐台 / 靖天电影台 第 2 路（第 1 路在位）、TVB少儿（掉台）、东森综合台（掉台，同流仍以「東森綜合2台」在表内 42 ms）；hrtv 其余 5 条 2.1–7.7 s 留观
- 01-01 早：**3 条 `176868.cloud` 酒店源 复核通过**（八大第一台 6/8 523 ms、中天娱乐台 7/8 487 ms、纬来电影台 8/8 825 ms）；**东森幼幼台 救回** `r.il.cdn-redge.media…yoyo` 3/3 1,126 ms；**香港C+频道 救回** `ottproxy2.ist.ooo` 3/3 310 ms；新增 TVB少儿（hrtv）、公视（hrtv）、中天亞洲台（176868 酒店源）；台视新闻 → 台视新闻台 + TW台视新闻；TVB娱乐新闻台 第 2 路 `tv.cloudcdn.me/live.ts?channelId=132168` 3/3 662 ms；澳视澳门 第 2 路 `live5.tdm.com.mo/ch1/ch1.live/playlist.m3u8` 3/3 551 ms；**民视影剧台 掉台**（hrtv 0/3 timeout）；东森美洲卫视 / 民视综艺台 2→1 条；凤凰中文 第 1 路回到 8445 `1020_1`（wnhhh 06:04 版重新列出）
- 12-31 晚：**无换无删（复核保留）**：3 条 `176868.cloud` 酒店源 4 轮复核通过（八大第一台 4/4 721 ms、中天娱乐台 3/4 632 ms、纬来电影台 3/4 1,056 ms）；东森洋片台 第 2 路 hrtv 4/4 1,101 ms；中天亚洲台 `tv.cloudcdn.me` 4/4 642 ms；ViuTV 两路 4/4 104 / 88 ms
- 12-30 晚：**ViuTV 两条旧线 segment_fail → 换 douyincdn 救回**：`cdn.qd.je/163189.php?id=viu`、`cdn5.163189.xyz/163189/viu` 均 0/5 `segment_fail` → 第 1 路换 `http://128.14.206.166/pull-f5.flive.douyincdn.com/live/viu.flv`（4/4 162 ms）、删旧第 2 路；**中天新闻台 第 2 路** `pull-f5…ztxw.flv` timeout 0/5 → `http://8.134.101.151/ztxw`（4/4 1,015 ms）；**三立新闻台 第 2 路** hrtv 0/5 timeout → 删线留台（第 1 路 `8.134.101.151/inews` 623 ms）；**东森洋片台 第 2 路** hrtv 5 轮复核 5/5 867 ms → 留；**3 条 `176868.cloud` 酒店源复核保留**（八大第一台 3/4 652 ms、中天娱乐台 4/4 711 ms、纬来电影台 4/4 1,074 ms，均为各自唯一线路）；留观未换：卫视中文台 1,627 ms（`startv`，实为土耳其 Star TV）、东森电影台 4,514 ms、非凡商業台 2,488 ms、澳视澳门 2,316 ms 等；东森新闻美洲 vs 东森美洲卫视 同一流（2015）留观
- 12-30 早：**东森新闻美洲 回到成品** `http://38.64.72.148/hls/modn/list/2015/chunklist0.m3u8`（62 ms；与东森美洲卫视 playlist/chunklist1 同一流，不同分片名未去重）、**东森电影台 新增** `https://hrtv.118138.xyz/hr/5Lic5qOu55S15b2x.m3u8`（1,389 ms）；东森财经新闻台、TVB经典台、中视、东森洋片台 等回归 / 回到前排；**3 条 `176868.cloud` 酒店源**（八大第一台 485 ms、中天娱乐台 518 ms、纬来电影台 709 ms）4 轮低并发复测 4/4 通过 → 原样补回本次 entries（不进 `sources.json`）；**凤凰中文 第 1 路换 wnhhh 今日新列的国内直连源** `http://120.238.84.45:9901/tsfile/live/1007_1.m3u8?key=txiptv&playlive=1&authid=0`（非标端口、云端不可测），第 2 路 `https://cdn.qd.je/163189/fhzw` 64 ms；**凤凰资讯 第 1 路回退写死 8445 1021_1**（wnhhh 未列），第 2 路屏蔽 ifeng `_audio` 音频流后回到 `https://cdn.qd.je/163189.php?id=fhzx` 96 ms；明珠台第 2 路 `https://cdn.qd.je/163189.php?id=mzt` 120 ms。
- 12-29 晚：**删 5 条 / 1 台掉出**：纬来电影台 第 2 路 `hrtv …/57qs5p2l55S15b2x.m3u8`、八大第一台 第 2 路 `hrtv …/5YWr5aSn56ys5LiA5Y-w.m3u8` 均 0/5 `http_520` → 删除（两台的 `176868.cloud` 酒店源复核 4/4 1,540 ms / 3/4 中位 826 ms 通过，仍作唯一线路；中天娱乐台 `176868.cloud` 4/4 739 ms 亦通过）；`clean_url()` 归一化 `:80` 后去重：台视新闻 重复线（`38.64.72.148:80/…/4013/playlist.m3u8` 与无端口同流）删 1 条、东森新闻美洲（`38.64.72.148:80/…/2015/chunklist0.m3u8` 与 东森美洲卫视 同流）删 1 条并掉台、华视 错标重复线（`38.64.72.148/…/4013/chunklist1.m3u8` 实为 台视新闻 流）删 1 条（华视 保留正确的 4gtv 第 1 路 135 ms；TW台视新闻 仍在）；留观未换：梅州客家生活 3,824 ms、非凡新聞台 2,132 ms、TVBS 欢乐台 2,115 ms、民视第一台 1,892 ms、卫视中文台 1,837 ms、`ezc.xtvantsc.xyz` 系列 1.0–2.1 s
- 12-29 早：**补回 5 台** + **新增 3 台**：八大第一台 `http://176868.cloud/30badb9c…/index.m3u8`（`bulem59` 酒店源，4/4 中位 702 ms）+ hrtv 备用 1,498 ms；中天娱乐台 `http://176868.cloud/a6a044da…/index.m3u8`（4/4 725 ms）；纬来电影台 `http://176868.cloud/167a370b…/index.m3u8`（4/4 926 ms）+ hrtv `…/57qs5p2l55S15b2x.m3u8` 695 ms；梅州客家生活 `https://livepull.hellohakka.cn/live/ch_kejiashenghuo.m3u8`（4/4 596 ms）；澳视澳门 第 2 路 `https://live5.tdm.com.mo/ch1/ch1.live/playlist.m3u8`（4/4 566 ms）；中视新闻 第 2 路 `http://8.134.101.151/ctvnews`（3/4 617 ms）；**新增**：东森新闻美洲 `http://38.64.72.148:80/hls/modn/list/2015/chunklist0.m3u8`（与东森美洲卫视同一流，URL 只差 `:80`）、香港-NOW新闻台 `https://cdn.qd.je/163189/now`、HOY IBC (76) `https://cdn.qd.je/163189.php?id=hoy76`；中天新聞台 与 中天新闻台 同用 `ztxw.flv`，按 URL 去重只留 中天新闻台；明珠台第 2 路换 `http://r.jdshipin.com/GeWKr?id=mzt720` 78 ms；TVB Plus 第 2 路换 `https://cdn3.indevs.in/stream/tvb/tvbp/` 106 ms；纬来电影台 / 八大第一台 的 hrtv 线今日恢复（695 / 1,498 ms）。
- 12-28 晚：**换 1 条**：明珠台第 2 路 `https://10.fast.hidns.vip/163189/mzt/`（1,515 ms）→ `http://cdn5.163189.xyz/163189/mzt`（Kenji 报告新线，3/3 中位 98 ms；第 1 路 wnhhh 50085 白名单不变）；其余线路未动；
  留观未换：香港卫视（audio 源）2,805 ms、非凡商業台 2,497 ms、梅州客家生活 2,441 ms、鏡電視新聞台 2,424 ms、新唐人美东 2,192 ms（白名单固定不动）、寰宇新聞台灣台 2,164 ms、`ezc.xtvantsc.xyz` 系列 1.1–2.5 s；ViuTVsix 第 2 路 `10.fast.hidns.vip/163189/viu6/` 6 轮 2/6（前 3 轮 0/3、补测 2/3）留观未换
- 12-28 早：**补回 / 救回 8 台**：TVB经典台 `https://cdn3.indevs.in/stream/live/tvbc/`（千禧经典台，3/3 138 ms；src 里名字是「TVB千禧经典」，缺别名被 `_keep` 滤掉，本轮补别名后回归）、八大第一台 / 中天娱乐台 / 纬来电影台 的 `176868.cloud` 酒店源（昨夜来自 kf129378 `bulem59`，不在 `sources.json`，早晨 build 掉台 → 3–5 轮低并发复测通过后原样补回：八大第一台 6/8、中天娱乐台 7/8、纬来电影台 3/3，595 / 698 / 1,051 ms）、Now新聞台 `http://cdn5.163189.xyz/163189/now`（3/3 22 ms）、RTHK普通话台 `rthkaudio6-lh.akamaihd.net/…`（3/3 229 ms）、香港C+频道 `ottproxy2.ist.ooo/…`（3/3 346 ms）、梅州客家生活 `livepull.hellohakka.cn/…`（3/3 593 ms）、卫视中文台 `dogus.daioncdn.net/startv…`（3/3 196 ms）——后 5 台为低并发复测救回；**新增 2 台**：中天新聞台（繁体，`pull-f5…ztxw.flv`）、好消息二台 `https://live.streamingfast.net/osmflivech2.m3u8`；**无掉台**；仍缺 东森综合台。
- 12-27 晚：**补回 八大第一台** `http://176868.cloud/30badb9c…/index.m3u8`（kf129378 `bulem59` 酒店源，3/3 685–756 ms；今晨因 `hrtv` 502/timeout 掉台）；**换 4 条 hrtv 线**：纬来电影台 `hrtv` 520 → `176868.cloud`（3/3 1,055 ms）、中天娱乐台 `hrtv` 520 → `176868.cloud`（3/3 715 ms）、TVB经典台 `hrtv` 4,068 ms（2/4）→ `https://cdn3.indevs.in/stream/live/tvbc/`（千禧经典台，4/4 约 87 ms；该台 2022 年起由 TVB经典台改名千禧经典台，同一频道）、中天新闻台 第 2 路 `douyincdn ztxw.flv` 404 → `http://8.134.101.151/ztxw`（4/4 中位 536 ms）；
  **修 1 条串台线**：ViuTV 第 2 路原指 `viu6.flv`（实为 ViuTVsix 流，因 `viutv6` 别名没收 `viutvsix`、wnhhh 的 ViuTVsix 被归进 canon viutv）→ `viu.flv`（4/4 160 ms），脚本别名已修；
  **新增 3 条备用路**（`cdn3.indevs.in`）：凤凰中文 `fhzw` 97 ms、明珠台 `mzt` 81 ms、TVB Plus `tvbp` 162 ms（均 3/3–4/4 通过）；**删 1 条**：靖天电影台 第 2 路 `hrtv` timeout 0/4（第 1 路 `4gtv.cnlive.club/3fcf6ae8` 3/3 183 ms 仍在）；
  仍缺：东森综合台（hrtv 1/3 不稳定）、东森新闻美洲（与东森美洲卫视同 URL 去重）；留观未换：東森新聞台 2,772 ms、民视第一台 1,978 ms、梅州客家生活 1,962 ms、卫视中文台 1,921 ms、香港卫视 1,937 ms、`ezc.xtvantsc.xyz` 1.1–1.5 s
- 12-27 早：**TVB经典台 回归**（`https://hrtv.118138.xyz/hr/VFZC57uP5YW45Y-w.m3u8` 686 ms）；**民视无线台** 第 1 路换 `4gtv.cnlive.club/channel/n7222a63c`（`tucableip` 462 ms 作第 2 路）；**4gtv.cnlive.club 全线低并发复测通过**：民视第一台 51 ms、民视台湾台 41 ms、东森新闻台、华视 / 华视新闻、中视、中天新闻台、TVBS 新闻台、民视新闻台等 41–100 ms 领跑第 1 路；**香港卫视** 第 1 路 `8.134.101.151/hks`（connect_error）→ `piccpndali.v.myalicdn.com/audio/xianggangweishi_2.m3u8` 788 ms；**掉 3 台**：东森综合台、八大第一台（`hrtv` 502/timeout、无可用候选）、东森新闻美洲（与东森美洲卫视同 URL `38.64.72.148/2015` 被去重）。
- 12-26 晚：**删 4 条 → TVB经典台 掉台**：TVB经典台 唯一线 `hrtv.118138.7xyz/hr/VFZC57uP5YW45Y-w.m3u8` 4/4 variant_fail、无候选；**Now新聞台**第 2 路 `https://cdn.qd.je/163189.php?id=now` 4/4 segment_http_404 删除（第 1 路 `cdn5.163189.xyz/163189/now` 仍在；nowtelly 候选是 NOW USA/Spanish/Arabic 非同一台，不采用）；**ViuTVsix** 重复线 `http://70.39.201.210/gatt/?id=gat%3A%3Aviutv6` 404 删除（`cdn.qd.je/163189.php?id=viu6` 仍在）；**东森新闻台**第 2 路 `https://my5353.com/dsxw` 302 到 GitHub raw `new.mp4`（30 秒循环片）→ `placeholder_vod` 删除（第 1 路 `4gtv.cnlive.club` 136 ms 仍在）；
  换快 3 条首路：**ViuTV** `cdn.qd.je/163189.php?id=viu` 1,368 ms → 抖音CDN `http://128.14.206.166/pull-f5.flive.douyincdn.com/live/viu.flv`（3/3 162 ms）；**民视第一台** `hami.gxdx.org/hami/1535` 2,017 ms → `http://4gtv.cnlive.club/channel/nc56ba28/index.m3u8`（3/3 138 ms）；**民视台湾台** `hami 1579` 1,736 ms → `4gtv.cnlive.club/channel/nce5d867/index.m3u8`（3/3 177 ms）；
  留观未换：`ezc.xtvantsc.xyz` / `hrtv.118118.xyz` 晚高峰 1.1–2.5 s、香港卫视 3,122 ms、梅州客家生活 1,823 ms、卫视中文台 1,687 ms、BBC One 同段见下；金鹰/民视等候选改用 `4gtv.cnlive.club` 为 will2w 同一系列（3/3 稳定）
- 12-26 早：新增 东森新闻美洲、中天娱乐台、TVB经典台、八大第一台；台视新闻台 并入 台视新闻、好消息二台 并入 好消息电视台（上游两个台名同 URL），明珠频道 上游改名 `TVBPearl` 并入明珠台；台视新闻 1→2、东森洋片台 1→2、卫视中文台 1→2、民视无线台 2→1；无线新闻台第 1 路 wnhhh 当天不再列出、回退 douyincdn `wxxw.flv`（probe 161 ms 通过）
- 12-25 晚：无掉台无换源（5 轮复测 0 死链）；晚高峰多条 1.1–2.5 s 抖动照旧留观：`ezc.xtvantsc.xyz` 系列 1.1–1.6 s、东森综合台 1,946 ms（3/3）、纬来电影台 2,466 ms（3/3）、梅州客家生活 2,487 ms、香港卫视 1,700 ms（候选 `8.134.101.151/hks` 3/3 1,547 ms 提速有限未换）、卫视中文台 1,380 ms（唯一线）；民视第一台 / 民视台湾台第 2 路 2/5 波动但第 1 路 174 / 136 ms 仍在
- 12-25 早：Now新聞台、中天新闻台、中天亚洲台 各补回第 2 路（Now `cdn.qd.je/163189.php?id=now` 99 ms；中天新闻台 `ztxw.flv` 211 ms；中天亚洲台 cloudcdn 第 2 条）；台视新闻 2→1；HOY资讯台 随上游显示名改为 香港-HOY资讯台（同一 `cdn.qd.je/163189/hoy78`）；凤凰中文第 1 路随 wnhhh 改为 `bobohome.ignorelist.com:20247`（见白名单）
- 12-24 晚：换 1 条首路（TVBS新聞台 `ezc.xtvantsc.xyz` 4,389 ms → `hami.gxdx.org/hami/1560.m3u8` 3/3 990 ms）；删 5 条死链：中天新闻台第 2 路 `douyincdn ztxw.flv`（5/5 timeout）、RTHK 33 第 2 路 `metvbox 709494`（5/5 segment_http_404）、**HOY IBC (76)** `metvbox 709270`、**RTHK 34** `metvbox 708892`（均 5/5 segment_http_404）、**民视影剧台** `hrtv 5rCR6KeG`（5/5 502/timeout）——后 3 个单源台无可用候选掉台；东森综合台 / 纬来电影台 `hrtv` 仅 2/5 通过、照旧留观
- 12-24 早：**Now新聞台 修回真实源** `http://cdn5.163189.xyz/163189/now`（97 ms；今晨 iptv-org 的 nowtelly.com NOW News USA/Spanish 被前缀别名误归进来，已用 `CROSS_CONTAM` 拦掉）；新增 台视新闻台、民视影剧台、明珠频道；掉 中天综合台 / 中天娱乐台（上游删源）、东森新闻美洲（与 东森美洲卫视 同 URL 被去重）、TVB经典台（http_502）、公视（timeout）
- 12-23 晚：Now新聞台第 2 路 `https://cdn.qd.je/163189.php?id=now`（5/5 segment_http_404）删除，第 1 路 `http://cdn5.163189.163189.xyz/163189/now` 仍在
- 12-23 早：**Now新聞台 归回港澳台**（12-22 晚加的显式 hktw 别名生效，`cdn5.163189.xyz/163189/now` 108 ms、`cdn.qd.je/163189.php?id=now` 154 ms 两条都测通）；新增 RTHK普通话台、TVB经典台、东森新闻美洲、东森综合台、公视；无掉台（台视财经台、非凡系列、东森新闻台等经低并发复测回归）；lskk 17 个台湾单源台、东森戏剧台、澳门莲花卫视仍无源
- 12-22 晚：凤凰卫视资讯台第 2 路 `playtv-live.ifeng.com/live/06OLEEWQKN4_audio.m3u8`（ffprobe 证实纯音频）→ `https://cdn6.cc.cd/163189/fhzx`（3/3，66 ms，分片实测 1080p H.264 视频）；中视新闻第 2 路 hrtv（variant_fail）→ `http://8.134.101.151/ctvnews`（3/3，631 ms）；民视综艺台第 2 路 hrtv（502，无可用候选）删除，第 1 路 4gtv 仍在
- 12-22 早：新增 三立新闻台、中天娱乐台、中天综合台、卫视中文台、纬来电影台、TW台视新闻；掉台 Now新聞台（`cdn.qd.je/163189/now` segment 404，候选不可用）、东森新闻美洲、澳门莲花卫视；lskk 17 个台湾单源台、东森戏剧台仍无源
- 12-21 早：回归 / 新增 Now新聞台（`cdn.qd.je/163189.php?id=now`）、澳门莲花卫视（`epg.cdn.loc.cc/lotus`）；掉台 TVB经典台（hrtv 502）、纬来电影台（hrtv segment_fail）；TW台视新闻 并入 台视新闻、凤凰香港台 并入 凤凰卫视香港台（同一 `fhhk` 流，上游改名归一）；lskk 17 个台湾单源台、东森戏剧台仍无源
- 香港：TVB 翡翠台、明珠台、无线新闻台、TVB Plus、TVB 娱乐新闻台、
  凤凰卫视中文台 / 资讯台 / 香港台、ViuTV、ViuTVsix、HOY TV(77) / HOY IBC(76)、
  RTHK 31/32/33/34、TVBS 亚洲台
- 澳门：澳视澳门、澳门莲花卫视
- 台湾：中天新闻/综合/娱乐/亚洲、东森新闻/财经/综合/戏剧/电影/洋片/幼幼/美洲/超視美洲/中國台、
  三立新闻/iNEWS/台湾/都会/综合、民视新闻/无线/台湾/影剧/综艺/旅游/第一、
  台视/台视新闻/台視財經、中视/中视新闻/中视菁采/中視菁采、华视/华视新闻、公视、
  TVBS 新闻/欢乐/歡樂、八大娱乐/综合/综艺、寰宇新闻/寰宇新闻台湾/寰宇新聞台灣、
  纬来体育/日本/电影/育乐/综合、卫视中文台、大爱、好消息/好消息二台、非凡商業台、
  新唐人亚太台、新唐人美东（纽约版 1080p）、靖天系列、KLT-靖天国际
  　（12-18 早：东森戏剧台（`easy747` 返回 401）、东森电影台（`hrtv` 分片失败）、RTHK普通话台 掉台；
  东森洋片台、纬来电影台、东森综合台、三立系列、民视旅游/影剧/综艺等仍在；
  新增中天综合台、卫视中文台、凤凰香港台（`fhhk`，与「凤凰卫视香港台」是同一个 `fhhk` 流，上游两个台名，暂列两条、未合并）；
  台视新闻台并入台视新闻、好消息二台并入好消息电视台）
  12-18 晚：lskk.top token 失效（全部 301 到 tokenerror.mp4），12 条换源保留；17 个单源台掉台：
  三立台湾台、三立都会台、东森幼幼台、东森综合台、中天亚洲台、中天娱乐台、中天综合台、中视菁采台、
  八大娱乐台、八大综艺台、公视、民视旅游台、纬来体育台、纬来日本台、纬来综合台、靖天国际、靖天欢乐台；
  另有 12 个台删掉其中失效的 lskk 线路，保留其它可用线路）
  12-19 早：昨晚 lskk 掉台的 17 个台湾单源台全部未回归（57 条 lskk 入口仍 `placeholder_tokenerror`）；
  回归 / 新增 东森戏剧台（`easy747`）、中天亚洲台（`cloudcdn.me`）、RTHK普通话台、TVB经典台（hrtv）、Now新聞台、台视新闻台、好消息二台；
  掉台 东森新闻美洲、八大综合台、凤凰香港台、卫视中文台、民视影剧台、纬来电影台、香港C+频道；
  昨晚换上的 hrtv 10 条今晨多数 502（中视改回 `wowza`、中视新闻改 `8.134.101.151/ctvnews`），仅三立新闻台 / 靖天电影台还在）
  12-19 晚：东森戏剧台 `vca.easy747.com` 401（唯一线路，掉台）；靖天电影台（hrtv 502）、民视无线台（tucableip 404）、
  三立新闻台（hrtv variant_fail）各删掉失效的备用线，主路仍在；Now新聞台改 `cdn.qd.je/163189.php?id=now`（3/3，122 ms）；
  海峡卫视第 2 路改 `cdn5.163189.xyz/163189/hxws`（3/3，79 ms）
  12-20 早：回归 / 新增 凤凰香港台（`cdn5.163189.xyz/163189/fhhk`）、东森新闻美洲（`38.64.72.148`）、香港C+频道（`ottproxy2.ist.ooo`）、纬来电影台（`hrtv`）、梅州客家生活（`livepull.hellohakka.cn`）；掉台 Now新聞台、RTHK普通话台、三立新闻台
  12-20 晚：香港卫视第 1 路 `8.134.101.151/hks`（1,692 ms）→ `piccpndali.v.myalicdn.com/audio/xianggangweishi_2.m3u8`（3/3，842 ms）

**国际频道（27 个频道 / 49 条线路）**
01-02 晚：**BBC One 新增第 2 路** `https://n-5-2.eu.cdn-redge.media/livehls/oeu/mt/live/bbc_one/live.livx/playlist.m3u8`（来自 `nmww/iptv-hunter`，4/4 779 ms，严格复核 live 720p，截帧与 `r.eu` 同一画面）；第 1 路 `r.eu.cdn-redge.media` 4/4 997 ms 在位；**TRT 2 仍缺**（0/4 `http_403`）；其余 48 条全部探通
01-02 早：**BBC One 救回**（redge 3/3 953 ms）、**CBS News 2 条**（`dai.google.com` 3/3 57 ms + `jmp2.uk` 3/3 171 ms）、**Sky News 第 2 路** `d39chvnx…cloudfront` 3/3 314 ms、**NHK World** `media-osa` 3/3 30 ms、**Bloomberg US** 3/3 103 ms、**France 24** 3/3 100 ms、**CGTN 西语** `0472.org/hls/cgtnx` 3/3 70 ms、**AJE 第 2 路** `epg.pw` 3/3 196 ms、**Arirang TV 第 2 路**（edgesuite `arirang_3ch` 3/3 497 ms）回来了；**CGTN 法语 / 俄语 的 `iptv.yang-1989.xyz` Relay 假直播第 2 路剔除**（单分片 10 秒 VOD）→ CGTN 法语 第 2 路 改 amagi `cgtn-fr-rakuten` 3/3 279 ms，CGTN 俄语 只剩官方 `russian-liveali` 1 条（`0472 cgtne/cgtnf` 0/3）；**TRT 2 仍缺**（无候选）
01-01 晚：**Arirang TV 第 1 路 换** `https://amdlive-ch01-g-ctnd-com.akamaized.net/arirang_1gch/smil:arirang_1gch.smil/playlist.m3u8`（4/4 105 ms，原 2,231 ms）；**TRT 2 掉台**（0/5 `http_403`，无替代）；BBC One redge 4/4 984 ms 在位（`one.st23.lol` 疑 BBC Earth 串台未采用）；CGTN 法语 2 路在位（542 / 889 ms）
01-01 早：**BBC One 救回** 3/3 952 ms；**CBS News 2 条**（`dai.google.com` 50 ms + `jmp2.uk/plu-6350fdd…` 179 ms）；**TRT 2 救回** 3/3 419 ms；**CGTN 俄语 第 2 路** `iptv.yang-1989.xyz/cn/ur5grq` 3/3 534 ms；**CGTN 法语 第 2 路** `iptv.yang-1989.xyz/cn/4n94cf` 3/3 533 ms；**Sky News 第 2 路** `d39chvnx…cloudfront` 3/3 304 ms；Fox News 2→1 条（`p14.usnlive.com` 0/3 403）；BBC News / CGTN 英语 等照旧；CNBC Asia、农林卫视、CCTV文化精品 仍缺；Sky News Arabia / Weather 循环被 `CROSS_CONTAM` 挡在门外
12-31 晚：**TRT 2 救回** `https://tv-trt2.medya.trt.com.tr/master.m3u8`（4/4 1,632 ms，二次 245 ms）；**CGTN 英语换 2 路**（amagi 4/4 173 ms + `https://0472.org/hls/cgtn.m3u8` 4/4 499 ms）；**CGTN 纪录 换首路** amagi `cgtndocumentary-rakuten-0ql8j`（4/4 196 ms）；**TRT World 换 2 路**（官方 4/4 689 ms + antik `dash2.antik.sk` 4/4 725 ms）；BBC One redge 4/4 935 ms 在位；CNBC Asia 仍缺（`freem3u.xyz…vid=9855` 0/4 `http_502`）
12-30 晚：**TRT 2 救回** `https://tv-trt2.medya.trt.com.tr/master.m3u8`（4/4 1,151 ms）；**CGTN 法语 补回第 2 路** `https://amg01314-cgtn-amg01314c2-rakuten-us-1319.playouts.now.amagi.tv/cgtn-fr-rakuten/playlist.m3u8`（4/4 304 ms，第 1 路官方 `francais-liveali` 4/4 790 ms 在位；`145.239.5.177/214` 4/4 617 ms、Relay `cn/837wwa` 4/4 426 ms 可用未加）；**Arirang TV 换 2 条**：第 1 路 `amdlive-ch01…arirang_1ch`（4/4 1,076 ms，原 `arirang_2ch` 3,927 ms）、第 2 路 `amdlive-ch02…arirang_3ch`（4/4 1,894 ms，原 `ch03` 4,648 ms）；**ABC News Live 换 2 条**：第 1 路 `abc-news-dmd-streams-1…/index.m3u8`（4/4 383 ms，原 `abcn-live-01` 1,618 ms）、第 2 路 `…/index_5.m3u8`（4/4 331 ms，原 `abcn-live-02` 3,116 ms）；BBC One `redge` 4/4 1,007 ms 在位；CNBC Asia 仍缺（`freem3u.xyz…vid=9855` 0/4 502）
12-30 早：**TRT 2 掉台**（唯一线路 `https://tv-trt2.medya.trt.com.tr/master.m3u8` 今晨 403，3 轮低并发复测 0/3 http_403，无同台候选）；**CGTN 法语 2→1**（昨晚补的 `amagi cgtn-fr-rakuten` 今晨已不在上游条目里，只剩官方 `francais-liveali.cgtn.com` 726 ms）；CBS News 2 条（`dai.google.com` 22 ms + Pluto `6231ec4b…` 252 ms）；BBC One 954 ms、BBC News 2 条（518 / 563 ms）、CNN International 2 条（495 / 482 ms）、NHK World-Japan 2 条（167 / 34 ms）、France 24 English 2 条、DW English 2 条、Euronews 2 条、Sky News 2 条、Al Jazeera English 2 条、CGTN / 纪录 / 西语 / 俄语 / 阿语 各 2 条、Arirang TV 2 条、VOA 2 条、CNA 2 条、TRT World 2 条（571 / 1,019 ms）、TV5Monde 2 条、ABC News Live 2 条、Bloomberg TV 2 条；NBC News NOW、Fox News、CNN Headline News、BBC Two、BBC One、CGTN 法语 各 1 条；**CNBC Asia 仍缺**。
12-29 晚：**补回 CGTN 法语 第 2 路** `https://amg01314-cgtn-amg01314c2-rakuten-us-1319.playouts.now.amagi.tv/cgtn-fr-rakuten/playlist.m3u8`（4/4 48 ms；第 1 路官方 `francais-liveali` 433 ms 在位）；**换 2 条**：CBS News 第 2 路 `https://jmp2.uk/plu-6350fdd266e9ea0007bedec5.m3u8`（1/5 `http_429` 限流）→ `https://service-stitcher.clusters.pluto.tv/v1/stitch/embed/hls/channel/6231ec4b62cd1f0007093c7b/master.m3u8?…`（4/4 522 ms；第 1 路 `dai.google.com/…/K_2aA7…:ATL/…/2121247.m3u8` 86 ms 未动）；ABC News Live 第 1 路 `https://abcnews-livestreams.akamaized.net/out/v1/73789642…/abcn-live-04-index.m3u8`（2,318 ms）→ `https://abc-news-dmd-streams-1.akamaized.net/out/v1/701126012d044971b3fa89406a440133/index.m3u8`（4/4 175 ms，720p master；第 2 路 `jmp2.uk/plu-6508be68…` 286 ms 未动）；**TRT 2** 4/4 复测通过（中位 1,715 ms，连续 3 日可播，保留）；**CNBC Asia** `freem3u.xyz/api/live/play.m3u8?vid=9855` 0/4 仍 502，仍缺；BBC One `redge` 4/4 948 ms 在位；Arirang TV 1,178 / 1,564 ms、CGTN 1,449 ms、VOA 1,384 ms 留观
12-29 早：**TRT 2 恢复** `https://tv-trt2.medya.trt.com.tr/master.m3u8`（早间首轮 http_403，4 轮低并发复测 4/4 中位 371 ms）；**CBS News 第 2 路** `https://jmp2.uk/plu-6350fdd266e9ea0007bedec5.m3u8`（Pluto TV 的 CBS News 24/7，302 到 pluto.tv，683 ms）；**修 3 处串台 / 占位混入**（LiuQ780 今天新增 8,000+ 条外台条目带了大量语种子台和错标条目）：Al Jazeera English 第 1 路原被 `getaj.net/AJA/01.m3u8`（阿语台，43 ms）占掉 → `CROSS_CONTAM["aje"]` 屏蔽 `/AJA` `/AJM`，回到 AJE 英语流（`live-hls-apps-aje-fa` 211 ms + `aje-v3-fa` 154 ms）；BBC News 第 1 路原被 `bbc_afghan_tv`（BBCNewsPashto720p，330 ms）占掉 → `CROSS_CONTAM["bbc_news"]` 屏蔽 bbc_afghan 等 BBC 各语种子台 → `bbc_news_channel_hd` 473 ms + `dash2.antik.sk/test_bbc_world` 579 ms；CBS News 第 2 路原被 `lineup.cbsivideo.com`（CBSNewsBaltimore / Sacramento，`/h/slate/` 占位线）占掉 → `CROSS_CONTAM["cbs_news"]` 屏蔽；TV5Monde 原被 TV5MONDE Chefs（厨艺子台，42 ms）+ TV5Monde Info（资讯子台，44 ms）占掉、屏蔽后又冒出来 skygo.mn 的蒙古 TV5 1080p → `CROSS_CONTAM["tv5"]` 一并屏蔽 → TV5Monde 回到 Africa `5.9.121.178/tv5monde` 339 ms + FBS `n-5-2.eu.cdn-redge.media/…/tv5_monde_fbs` 497 ms；其他变化：France 24 English 第 1 路 `france24.lls.pbs.org` 103 ms + 第 2 路 `live.france24.com/…/F24_EN_HI` 57 ms；NHK World-Japan 第 1 路 `nhk.lls.pbs.org` 156 ms + `media-tyo.hls.nhkworld.jp` 156 ms；BBC One 1,342 ms、VOA 802 ms、CGTN 法语 794 ms、Fox News 783 ms 留观；**CNBC Asia 仍缺**。
12-28 晚：**新增 TRT 2** `https://tv-trt2.medya.trt.com.tr/master.m3u8`（Kenji 报告停 2 日后恢复；`probe` 3/3 中位 1,307 ms；master 792 KB、14,400 段 6 s 的 24 h EVENT 列表、首分片已是 1 天前 404 → 本轮给 `probe` 加「首分片非 200 时回退末尾直播分片 + 大列表完整读取」，ffprobe 确认真流 1280x720 H.264；上游条目来自 yy-niuma「TRT2」，已加 `trt2` 别名与 `INTL_BRANDS`）；**CGTN 法语 补回第 2 路** `https://amg01314-cgtn-amg01314c2-rakuten-us-1319.playouts.now.amagi.tv/cgtn-fr-rakuten/playlist.m3u8`（3/3 中位 58 ms，master 带 1080p 档）；**换 3 条第 1 路**：CGTN 第 1 路 `english-livebkali.cgtn.com/live/encgtn.m3u8`（1,307 ms）→ `https://amg00405-rakutentv-cgtn-rakuten-i9tar.amagi.tv/master.m3u8`（4/4 中位 40 ms，1080p 档在位；第 2 路 `encgtn_0.m3u8` 562 ms 仍在）；CNN International 第 1 路 `ds2c…cloudfront…/0.m3u8`（1,600 ms）→ 同路径 `…/1.m3u8`（4/4 499 ms）；Bloomberg TV 第 1 路 `liveprodusphoenixeast.akamaized.net`（1,347 ms）→ `https://www.bloomberg.com/media-manifest/streams/us.m3u8`（4/4 185 ms）；**CNBC Asia 仍缺**（`freem3u.xyz/api/live/play.m3u8?vid=9855` 0/3 仍 502）；CBS News 候选是 slate 占位线（`/h/slate/`，ffprobe 只有 320x180、分片 376 B）未采用，现线 `dai.google.com` 1,229 ms 留观；BBC One 1,505 ms、Arirang TV 1,769 ms 留观
12-28 早：**BBC One 救回** `https://r.eu.cdn-redge.media/livehls/oeu/mt/live/bbc_one/live.livx/playlist.m3u8`（3/3 中位 656 ms）、**TRT World 救回** `https://dash2.antik.sk/live/test_trt_world_atktv/playlist.m3u8`（3/3 564 ms）+ 第 2 路 `https://av.hellasnet.tv/rst/trt/main_stream.m3u8`（637 ms）；CGTN 法语 2→1（rakuten 那条已不在今日条目）、CBS News 2→1、NBC News NOW 2→1；其他台按延迟重排（多数换到 `cdn.metvbox.stream` / akamaized / wurl 等快线）；**CNBC Asia 仍缺**（`freem3u.xyz/api/live/play.m3u8?vid=9855` 仍 502）；BBC News 579 ms、NHK World-Japan 708 ms、Arirang TV 在位。
12-27 晚：**CGTN 法语 补回第 2 路** `https://amg01314-cgtn-amg01314c2-rakuten-us-1319.playouts.now.amagi.tv/cgtn-fr-rakuten/playlist.m3u8`（3/3 中位 42 ms，1080p；第 1 路官方 `francais-liveali.cgtn.com` 825 ms 仍在）；**ABC News Live 第 1/2 路**（1,682 ms / 1/4 3,265 ms）→ `abcnews-livestreams.akamaized.net/…/abcn-live-08…`（3/3 81 ms）与 `…/abcn-live-01…`（3/3 138 ms）；**TRT World 第 1 路** `av.hellasnet.tv` 1,703 ms → `https://dash2.antik.sk/live/test_trt_world_atktv/playlist.m3u8`（3/3 722 ms）；`http://145.239.5.177/214/index.m3u8` 3/3 595 ms 可用未采用（取更快的 rakuten）；**CNBC Asia 仍缺**（`freem3u.xyz/api/live/play.m3u8?vid=9855` 0/3 仍 502）；TRT 2 仍 403 不在成品；BBC One 1,537 ms、NHK World-Japan 1,682 ms、Arirang TV 2,160 ms 留观。
12-27 早：**CGTN 法语 2→1**（`francais-liveali.cgtn.com` 507 ms 在位；昨晚的 `amg01314…cgtn-fr-rakuten` 已不在今日条目里）；**France 24 English** 第 1 路 `live.france24.com/hls/live/2037218/F24_EN_HI_HLS/master_5000.m3u8` 57 ms、第 2 路 `2037218-b` 121 ms（PBS `france24.lls.pbs.org` connect_error）；NHK World-Japan 第 2 路换 `cdn.pishow.tv/ott/live/455/master.m3u8`；DW English 换 `dwstream102/stream05` + `stream02`；ABC News Live 换 akamaized `abcn-live-07` / `70112601…`；Arirang TV 换 `arirang_3ch` / `arirang_2ch`（akamaized）；TRT World 换 `av.hellasnet.tv/rst/trt/main_stream.m3u8` 638 ms；Sky News 仍 1 条 cloudfront；BBC One 1,295 ms、BBC News 1,007 ms、Bloomberg TV 1,004 ms 仍在位（最慢前三）；**CNBC Asia 仍缺**（`freem3u.xyz/api/live/play.m3u8?vid=9855` 502）；TRT 2 不在成品。
12-26 晚：**CGTN 法语补回第 2 路** `https://amg01314-cgtn-amg01314c2-rakuten-us-1319.playouts.now.amagi.tv/cgtn-fr-rakuten/playlist.m3u8`（Kenji 18:18 候选，3/3 中位 53 ms，1080p；第 1 路官方 `francais-liveali.cgtn.com` 3/3 中位 873 ms 仍在）；`http://145.239.5.177/214/index.m3u8` 3/3 603 ms 可用未采用；`https://iptv.yang-1989.xyz/cn/kf3bsr.m3u8` 3/3 877 ms 但实为 `francais-liveali` 中继（同一 playlist，且属占位高发域名）未采用；`0472.org/hls/cgtnf.m3u8` http_404；`vbskycn`/`wnhhh` 标成「CGTN法语」的 `espanol-liveali` 是西语，未采用；
  **France 24 English 第 1 路**原为错标的法语源 `live.france24.com/.../2037179/F24_FR_HI_HLS/master_5000.m3u8`（1,139 ms）→ `https://france24.lls.pbs.org/index.m3u8`（PBS，3/3 46 ms，英文）；**ABC News Live 第 1 路** `abcn-live-05` 1,148 ms → `https://jmp2.uk/plu-6508be683a0d700008c534e4.m3u8`（Pluto，3/3 316 ms）；
  **CNBC Asia 仍缺**（`freem3u.xyz/api/live/play.m3u8?vid=9855` 0/3 全 502；40+ 条 CNBC 标签里没有 Asia，不用 CNBC World/Europe 顶替）；TRT 2 不在成品（Kenji 说今日 403）；BBC One 4 轮 3/4、1,577 ms 留观（无可用候选）；Arirang 两条 1,313 / 2,154 ms 留观；Sky News 104 ms、NHK World-Japan 186 / 843 ms、CNN International 532 / 643 ms、BBC Two 943 ms、TRT World 852 ms 均在位
12-26 早：CGTN 西语 1→2（`espanol-liveali.cgtn.com` 164 ms + `0472.org/hls/cgtnx.m3u8` 63 ms）、CGTN 法语 2→1（官方 `francais-liveali` 770 ms；rakuten 那条今晨没测通）；TRT World 改为 `https://tv-trtworld.medya.trt.com.tr/master.m3u8`（217 ms）；**Sky News 去掉误归的 Sky News Arabia**（`CROSS_CONTAM["sky_news"]` 追加 `skynewsarabia`，只留 cloudfront `d25w9q07b2mtmw` 43 ms 1 条）；BBC One 1,208 ms、BBC Two 476 ms、BBC News 2 条（562 / 816 ms）、CNN International 2 条（482 / 499 ms）、NHK World-Japan 2 条（122 / 36 ms）、CNN Headline News 161 ms、CGTN 英语 2 条、阿语 2 条、俄语 1 条、纪录 2 条均在位；**CNBC Asia 仍缺**。
12-25 晚：**CGTN 法语补回第 2 路备用** `https://amg01314-cgtn-amg01314c2-rakuten-us-1319.playouts.now.amagi.tv/cgtn-fr-rakuten/playlist.m3u8`（Kenji 18:18 报告候选，3/3，中位 39 ms，1080p H.264+AAC；第 1 路官方 `francais-liveali.cgtn.com` 3/3 中位 330 ms 仍在）；`http://145.239.5.177/214/index.m3u8` 3/3 606 ms、`https://iptv.yang-1989.xyz/cn/wfn9mj.m3u8` 3/3 322 ms 可用但未采用（取更快的 rakuten；yang-1989 属占位高发域名）；BBC One 3/3 941 ms、TRT World 3/3 770 ms（`tv-trtworld.medya.trt.com.tr` 3/3 972 ms 略慢未换）、Sky News 3/3 46 ms、NHK World-Japan 两条 3/3（39 / 760 ms）；**CNBC Asia 仍缺**（iptv-org `sg.m3u` 的 `CNBC Asia HD` 源 `freem3u.xyz/api/live/play.m3u8?vid=9855` 3/3 全 502，无同台候选）。
12-25 早：**CGTN 西语 归位**（`CROSS_CONTAM["cgtn_ar"]` 屏蔽 cyccdma / suxuang 把 `espanol-liveali` 错标成「CGTN阿语」的条目，西语 `espanol-liveali.cgtn.com` 238 ms 1 条；阿语改 2 条 `0472.org/hls/cgtna.m3u8` 112 ms + `arabic-liveali.cgtn.com` 313 ms）；**Sky News 只留 1 条**（cloudfront `d25w9q07b2mtmw` 276 ms；`CROSS_CONTAM["sky_news"]` 屏蔽 iptv-org uk.m3u / Metruee 的 `weather_loop` — Sky News Weather 是另一个台）；CGTN 法语 `francais-liveali` 436 ms 1 条、TRT World 1 条；BBC One / BBC Two / CBS News / CNN Headline News / NBC News NOW 经低并发复测回归；CNBC Asia 仍缺。
12-24 晚：**CGTN 法语补第 2 路备用** `https://amg01314-cgtn-amg01314c2-rakuten-us-1319.playouts.now.amagi.tv/cgtn-fr-rakuten/playlist.m3u8`（Kenji 18:19 报告候选，3/3，中位 55 ms，1080p H.264 最高档；第 1 路官方 1080p `francais-liveali.cgtn.com` 3/3 547 ms 仍在）；BBC One `r.eu.cdn-redge.media/.../bbc_one` 3/3 中位 971 ms 仍稳；CNBC Asia 仍缺（Kenji 报告只找到 World/Europe/Arabiya，未强凑）；145.239.5.177/214 3/3 619 ms 与 `iptv.yang-1989.xyz/cn/bah2td` 3/3 511 ms 可用但未采用（前者取更快的 rakuten，后者属占位高发域名）。
12-24 早：**CGTN 法语 恢复**（`cgtn_fr` 别名补 `cgtnfrench`，官方 1080p `https://francais-liveali.cgtn.com/hls/.../playlist.m3u8` 255 ms；原第 2 路 `145.239.5.177/214` 上游已删，1 条；vbskycn 把 `espanol-liveali` 错标成 CGTN法语 的条目已用 `CROSS_CONTAM` 屏蔽）；TRT World、CGTN 西语 各 1→2 条；CNBC Asia 仍缺。
12-23 晚：**CGTN 法语回归**（第 1 路 `francais-liveali.cgtn.com` 1080p 3/3 256–623 ms、第 2 路 `145.239.5.177/214` 720p 3/3 596–611 ms）；**BBC One 回归**（`r.eu.cdn-redge.media/livehls/.../bbc_one/...` 3/3 947–1,570 ms）；ABC News Live 第 1 路 `abc-news-dmd-streams-1.akamaized.net`（1,603 ms）→ `abcnews-livestreams.akamaized.net/.../173a6e46.../abcn-live-05-index.m3u8`（3/3，77 ms）；CNBC Asia 仍缺。
（12-23 早：BBC Two（`n-5-1.eu.cdn-redge.media`）、CBS News（`dai.google.com` / `lineup.cbsivideo.com`）、TRT World（`dash2.antik.sk`）首轮 connect_error 经低并发复测回归；CNBC Asia 仍缺（`freem3u.xyz/api/live/play.m3u8?vid=9855` 502，无同台候选）、BBC One、CGTN 法语仍缺。
12-22 晚：ABC News Live 第 1 路 `abc-news-dmd-streams-1.akamaized.net`（1,230 ms）→ `d4ybyqrhce41r.cloudfront.net/.../master.m3u8`（3/3，465 ms）；Arirang TV 第 2 路 `freem3u.xyz`（502）→ `amdlive-ch02-ctnd-com.akamaized.net/arirang_3ch/...`（3/3，76 ms）；**CNBC Asia 掉台**（唯一线路 `freem3u.xyz/api/live/play.m3u8?vid=9855` 返回 502、同站 `vid=111` 亦 502，无同台候选）。
12-22 早：**CNBC Asia 新增**（`freem3u.xyz/api/live/play.m3u8?vid=9855`）；CBS News（`dai.google.com`、`lineup.cbsivideo.com`）、TRT World（`dash2.antik.sk`）首轮 connect_error 经低并发复测恢复；BBC One、CGTN 法语仍缺。
12-21 晚：France 24 English 第 1 路 → `france24.lls.pbs.org`（1080p）、CGTN 纪录 第 1 路 → `hlspackager.akamaized.net`、TRT World 第 1 路 → `dash2.antik.sk`；BBC Two 仍在，BBC One、CGTN 法语仍缺。
12-21 早：**TRT World 回归**（`av.hellasnet.tv`、`tv-trtworld.medya.trt.com.tr` 两条）；BBC Two 仍在（`n-5-1.eu.cdn-redge.media`），BBC One 仍无可用线；CGTN 法语仍缺；RT 仍无可用线路。
CNN International、CNN Headline News、BBC News、NHK World-Japan、
Bloomberg TV、Sky News、Al Jazeera English、DW English、France 24 English、
Euronews、CNA、Arirang TV、TV5Monde、VOA、ABC News Live、CBS News、
NBC News NOW、Fox News、CGTN（英/纪录/法/西/俄/阿）
（12-20 早：**BBC Two 回归**（`n-5-1.eu.cdn-redge.media`，TTFB 约 0.4–1.4 s），BBC One 仍无可用线；
12-19 早：CNN Headline News 回归；BBC Two（`n-5-1.eu.cdn-redge.media`）掉台，BBC One 仍无可用线；
TRT World 仍无可用线（12-18 早掉台后未回来）；CGTN 法语仍缺；RT 仍无可用线路。
BBC News / CNN / NHK / DW / Sky News / Bloomberg / Euronews / France 24 等仍在。CNBC / MSNBC 此前就已无可用源）
（12-18 早：BBC One 再次失联（`r.eu.cdn-redge.media` 连接失败），BBC Two 仍在（`n-5-1.eu.cdn-redge.media`）；
TRT World（`av.hellasnet.tv` 连接失败）、CNN Headline News 掉台；CGTN 法语仍缺；RT 仍无可用线路。
12-19 早：CNN Headline News 回归、BBC Two 掉台）

## 港台「国内直连优先」白名单（2026-12-13 起）

云端测速机在美国，只能连 80/443 端口；国内 IPTV 内网 CDN 的港台源都是 9901 / 50085 /
8445 这类非标端口，在这里一律测不了。按本人要求，下面这几个台**以国内直连源作主力第 1 路**，
云端测通的线路保留为第 2 路备用：

| 频道 | 第 1 路（主力） | 备用 |
|---|---|---|
| 翡翠台 (TVB) | **`https://cdn3.indevs.in/stream/tvb/fct/`**（本人实测最流畅；2026-12-15 19:45 旧入口 hlt 404，换成同服务商新入口，写死不被覆盖；12-26 早 probe 117 ms 通过） | 第 2 路：wnhhh 当天的国内直连（2026-12-26 06:07 版仍是 douyincdn `pull-f5.flive.douyincdn.com/live/jade.flv`，本轮 probe 157 ms 通过）；第 3 路 `https://cdn.qd.je/163189.php?id=fct`（96 ms） |
| 明珠台 (TVB) | `http://120.234.44.98:18180/TV00000000000000000035@HHZT`（wnhhh 12-26 06:07 版重新列出明珠台，取作第 1 路；非标端口，云端测不了；写死回退 `183.62.8.58:50085/.../0018_1`） | 第 2 路 `https://cdn.qd.je/163189.php?id=mzt`（probe 110 ms） |
| 凤凰卫视中文台 | `http://221.7.175.154:8445/tsfile/live/1020_1.m3u8?key=txiptv&playlive=1&authid=0`（wnhhh 12-26 06:07 版不再列凤凰中文，回退写死地址；非标端口，云端测不了） | `https://cdn.qd.je/163189.php?id=fhzw`（probe 101 ms） |
| 凤凰卫视资讯台 | `http://221.7.175.154:8445/tsfile/live/1021_1.m3u8?key=txiptv&playlive=1&authid=0`（wnhhh 12-26 06:07 版仍未列出凤凰资讯，回退写死地址；非标端口） | `https://cdn5.163189.xyz/163189/fhzx`（probe 31 ms） |
| TVB Plus | `http://128.14.206.166/pull-f5.flive.douyincdn.com/live/tvbp.flv`（wnhhh 12-26 06:07 版仍是 douyincdn flv；本轮 probe connect_error） | 第 2 路 `http://cdn5.163189.xyz/163189/tvbp`（probe 100 ms） |
| 无线新闻台 | `http://128.14.206.166/pull-f5.flive.douyincdn.com/live/wxxw.flv`（wnhhh 12-26 06:07 版不再列无线新闻，回退写死地址；本轮 probe 161 ms 通过） | `https://cdn.qd.je/163189.php?id=wxxw`（probe 121 ms） |
| 新唐人亚太台 | **`https://live.ntdtv.com/aplive200/playlist.m3u8`**（官方直链，写死不被覆盖） | 无（只此一条，不挂备用） |
| 新唐人美东 | **`https://ntd02.akamaized.net/HD-NY/index.m3u8`**（官方 HD-NY，1080p，写死不被覆盖） | 无（只此一条，不挂备用） |

- 规则写在 `scripts/test_streams.py`（`HK_TW_PRIORITY`）：每次 build 末尾都会从最新的
  `src/wnhhh__iptv-list__iptv.m3u` 重新取这几个台的地址，无条件置顶为第 1 路，
  不会因为「云端非 80/443 端口测不了」被剔回备用池；wnhhh 哪天不提供就退回写死的地址。
  （2026-12-23 06:00 轮：wnhhh 05:35 版仍不含明珠台 / 凤凰中文 / 凤凰资讯，明珠台第 1 路为写死回退地址 50085、第 2 路同服务商 `https://cdn3.indevs.in/stream/tvb/mzt/`（1080p25 可拉）；翡翠台第 2 路换回 `183.62.8.58:50085` 0017_1（wnhhh 当天地址）；TVB Plus 第 1 路随 wnhhh 回到 douyincdn `tvbp.flv`（probe 162 ms）；无线新闻第 1 路仍 douyincdn `wxxw.flv`；新唐人美东 HD-NY master 200、1080p 子列表与分片可拉。）
  （2026-12-29 06:00 复核：翡翠台第 1 路 `https://cdn3.indevs.in/stream/tvb/fct/` 在位、第 2 路 wnhhh `183.62.8.58:50085/…0017_1`（非标端口）、第 3 路 `cdn.qd.je/163189.php?id=fct` 99 ms；明珠台第 1 路 wnhhh `183.62.8.58:50085/…0018_1`（非标端口）、第 2 路 `r.jdshipin.com/GeWKr?id=mzt720` 78 ms；凤凰中文第 1 路回退写死 8445 1020_1（wnhhh 未列）、第 2 路 `cdn.qd.je/163189/fhzw` 32 ms；凤凰资讯第 1 路回退写死 8445 1021_1、第 2 路 `cdn.qd.je/163189/fhzx` 38 ms；TVB Plus `tvbp.flv` 182 ms + `cdn3.indevs.in/stream/tvb/tvbp/` 106 ms；无线新闻台 wnhhh `pull-f5…wxxw.flv` + `cdn.qd.je/163189.php?id=wxxw` 131 ms；新唐人亚太 `aplive200` 352 ms；美东 `HD-NY`（均 probe 通过；按规则第 1 路不参与比较替换）。）
  （2026-12-28 19:00 晚复核：翡翠台 `indevs fct` **477 ms 通过**（第 2 路 wnhhh `183.62.8.58:50085/…0017_1` 非标端口跳过、第 3 路 `cdn.qd.je/163189.php?id=fct` 378 ms）；明珠台第 1 路 50085（非标端口跳过）、第 2 路本轮换 `http://cdn5.163189.xyz/163189/mzt`（3/3 98 ms）；凤凰中文第 1 路 8445（非标端口跳过）、第 2 路 `cdn.qd.je/163189/fhzw` 335 ms；凤凰资讯第 1 路 8445（非标端口跳过）、第 2 路 `cdn.qd.je/163189.php?id=fhzx` 360 ms；TVB Plus `tvbp.flv` 177 ms + `cdn5.163189.xyz/163189/tvbp` 298 ms；无线新闻台 `pull-f5-mptcp…wxxw.flv` 176 ms + `cdn.qd.je/163189.php?id=wxxw` 331 ms；新唐人亚太 `aplive200` 809 ms；美东 `HD-NY` 2,192 ms（均 probe 通过；按规则第 1 路不参与比较替换）。wnhhh 12-28 19:05 CST 版 943 条：新列 凤凰资讯 `120.198.95.220:9901/tsfile/live/1037_1.m3u8?key=txiptv`，明珠台 `120.234.44.98:18180/…0035@HHZT`，翡翠台 `pull-f5.flive.douyincdn.com/live/jade.flv`；仍不列 凤凰中文。）
  （2026-12-28 06:00 复核：翡翠台 `indevs fct` **probe 通过**；第 2 路 wnhhh 12-28 06:05 版 `183.62.8.58:50085/…0017_1`（非标端口跳过）、第 3 路 `cdn.qd.je/163189.php?id=fct` 22 ms；明珠台第 1 路 `183.62.8.58:50085/…0018_1`（wnhhh 12-28 版，非标端口跳过）、第 2 路 `https://10.fast.hidns.vip/163189/mzt/`；凤凰中文第 1 路回退写死 8445 1020_1（wnhhh 12-28 版未列）、第 2 路 `cdn.qd.je/163189/fhzw`；凤凰资讯第 1 路回退写死 8445 1021_1（wnhhh 12-28 版未列）、第 2 路 `cdn.qd.je/163189.php?id=fhzx`；TVB Plus `tvbp.flv` + `cdn5.163189.xyz/163189/tvbp`；无线新闻台 `pull-f5-mptcp.flive.douyincdn.com/live/wxxw.flv`（wnhhh 12-28 版）+ `cdn.qd.je/163189.php?id=wxxw`；新唐人亚太 `aplive200`；美东 `HD-NY`（均 probe 通过；按规则第 1 路不参与比较替换）。wnhhh 12-28 06:05 CST 版 1,088 条：香港组列 HOY77/78、TVB Plus `tvbp.flv`、ViuTV `viu.flv`、ViuTVsix `viu6.flv`、凤凰香港 `bobohome:20247?id=3`、无线新闻台 `wxxw.flv`+`mptcp`、明珠台 `183.62.8.58:50085/…0018_1`、翡翠台 `183.62.8.58:50085/…0017_1`；仍不列 凤凰中文 / 凤凰资讯。）
  （2026-12-27 19:00 晚复核（4 轮中位）：翡翠台 `indevs fct` **306 ms 通过**；第 2 路 `218.13.139.26:9901/…1079_1`（非标端口跳过）、第 3 路 `cdn.qd.je/163189.php?id=fct` 361 ms；明珠台第 1 路 18180（非标端口跳过）、第 2 路 `cdn.qd.je/163189.php?id=mzt` 538 ms、本轮新增第 3 路 `cdn3.indevs.in/stream/tvb/mzt/` 81 ms；凤凰中文第 1 路 8445（非标端口跳过）、第 2 路 `cdn.qd.je/163189/fhzw` 307 ms、本轮新增第 3 路 `cdn3.indevs.in/stream/live/fhzw/` 97 ms；凤凰资讯第 1 路 18180（非标端口跳过）、第 2 路 `cdn.qd.je/163189/fhzx` 305 ms；TVB Plus `tvbp.flv` 164 ms + `cdn5.163189.xyz/163189/tvbpvtt` 316 ms + 本轮新增 `cdn3.indevs.in/stream/tvb/tvbp/` 162 ms；无线新闻 `wxxw.flv` 162 ms + `cdn.qd.je/163189.php?id=wxxw` 370 ms；新唐人亚太 `aplive200` 238 ms；美东 `HD-NY` 992 ms（均 probe 通过；按规则第 1 路不参与比较替换）。wnhhh 12-27 18:41 CST 版：仅列 凤凰香港 `bobohome:20247?id=3`、无线新闻 `wxxw.flv`+`mptcp`、明珠台 `120.234.44.98:18180/…0035@HHZT`、翡翠台 `183.62.8.58:50085/…0017_1`、TVB Plus `tvbp.flv`、ViuTV `viu.flv`、ViuTVsix `viu6.flv`；不再列 凤凰中文 / 凤凰资讯。）
  （2026-12-27 06:00 复核：翡翠台 `indevs fct` **118 ms 通过**；第 2 路 wnhhh 12-27 06:08 版 `218.13.139.26:9901/…1079_1`（非标端口跳过）、第 3 路 `cdn.qd.je/163189.php?id=fct` 105 ms；明珠台第 1 路 `120.234.44.98:18180/…0035@HHZT`（非标端口跳过）、第 2 路 `cdn.qd.je/163189.php?id=mzt` 99 ms；凤凰中文第 1 路回退 8445 1020_1（wnhhh 版不再列凤凰中文）、第 2 路 `cdn.qd.je/163189/fhzw` 49 ms；凤凰资讯第 1 路 `120.234.44.98:18180/…0009@HHZT`（wnhhh 版重新列出，非标端口跳过）、第 2 路 `cdn.qd.je/163189/fhzx` 66 ms；TVB Plus `tvbp.flv` 163 ms + `cdn5.163189.xyz/163189/tvbpvtt` 89 ms；无线新闻第 1 路回退 `pull-f5.flive.douyincdn.com/live/wxxw.flv` 158 ms（wnhhh 版不再列无线新闻）+ `cdn.qd.je/163189.php?id=wxxw` 99 ms；新唐人亚太 `aplive200` 170 ms；美东 `HD-NY` 471 ms（均 probe 通过）。wnhhh 12-27 06:08 CST 版：凤凰中文、无线新闻未列出；明珠台 `120.234.44.98:18180/…0035@HHZT`、凤凰资讯 `120.234.44.98:18180/…0009@HHZT`、翡翠台 `218.13.139.26:9901/…1079_1`、TVB Plus `tvbp.flv`、ViuTV `viu.flv`、ViuTVsix `viu6.flv`、HOY77/78 等仍在。）
  （2026-12-26 19:00 晚复核（4 轮中位）：翡翠台 `indevs fct` **373 ms 通过**；第 2 路 douyincdn `jade.flv` 160 ms、第 3 路 `cdn.qd.je/163189.php?id=fct` 436 ms；明珠台第 1 路 18180（非标端口跳过）、第 2 路 `cdn.qd.je/163189.php?id=mzt` 369 ms；凤凰中文第 1 路 8445（非标端口跳过）、第 2 路 `cdn.qd.je/163189.php?id=fhzw` 316 ms；凤凰资讯第 1 路 8445（非标端口跳过）、第 2 路 `cdn5.163189.xyz/163189/fhzx` 509 ms；TVB Plus `tvbp.flv` 164 ms + `cdn5.163189.xyz/163189/tvbp` 277 ms；无线新闻 `wxxw.flv` 161 ms + `cdn.qd.je/163189.php?id=wxxw` 343 ms；新唐人亚太 `aplive200` 388 ms；美东 `HD-NY` 1/2 825 ms（波动，按规则不换）。注：wnhhh 19:08 CST 版重新列出凤凰中文 `bobohome.ignorelist.com:20247/fengshows?id=2.m3u8`、凤凰资讯 `...id=1.m3u8` + `120.234.44.98:18180/...0009@HHZT`、无线新闻 `pull-f5-mptcp…wxxw.flv` 在前；明珠台 `120.234.44.98:18180/...0035@HHZT`、翡翠台 `183.62.8.58:50085/...0017_1`、ViuTV `viu.flv` / ViuTVsix `viu6.flv`、TVB Plus `tvbp.flv`；晚间轮未动白名单，明早 build 会按当日 wnhhh 版本更新第 1 路。）
  （2026-12-26 06:00 复核：翡翠台 `indevs fct` probe 117 ms 通过；第 2 路 wnhhh douyincdn `jade.flv` 157 ms（本轮 probe 通过）、第 3 路 `cdn.qd.je/163189.php?id=fct` 96 ms；明珠台第 1 路 wnhhh 重新列出的 `120.234.44.98:18180`（非标端口，云端测不了）、第 2 路 `cdn.qd.je/163189.php?id=mzt` 110 ms；凤凰中文第 1 路回退 8445 1020_1（未测）、第 2 路 `cdn.qd.je/163189.php?id=fhzw` 101 ms；凤凰资讯第 1 路 8445、第 2 路 `cdn5.163189.xyz/163189/fhzx` 31 ms；TVB Plus 第 1 路 `tvbp.flv` probe connect_error、第 2 路 `cdn5.163189.xyz/163189/tvbp` 100 ms；无线新闻第 1 路回退 `pull-f5.flive.douyincdn.com/live/wxxw.flv` 161 ms、第 2 路 `cdn.qd.je/163189.php?id=wxxw` 121 ms；新唐人亚太 `aplive200` 本轮 probe 记 connect_error、事后重测 3/3 通过（64–456 ms）；美东 `HD-NY` 795 ms。wnhhh 12-26 06:07 版变化：重新列出明珠台 `120.234.44.98:18180/...@HHZT`、翡翠台仍是 douyincdn `jade.flv`、不再列凤凰中文 / 凤凰资讯 / 无线新闻。）
  （2026-12-25 19:00 晚复核：翡翠台 `indevs fct` 5 轮 2/3、297 ms（单轮瞬时失败）；第 2 路 douyincdn `jade.flv` 159 ms、第 3 路 `cdn.qd.je/163189.php?id=fct` 447 ms；明珠台第 1 路 50085 0018_1（非标端口跳过）、第 2 路 `cdn5.163189.xyz/163189/mztvtt` 4/4 2,283 ms（晚高峰慢）；凤凰中文第 1 路 `bobohome.ignorelist.com:20247`（非标端口跳过）、第 2 路 `cdn.qd.je/163189/fhzw` 287 ms；凤凰资讯第 1 路 8445（非标端口跳过）、第 2 路 `cdn.qd.je/163189/fhzx` 424 ms；TVB Plus `tvbp.flv` 162 ms + `cdn5.163189.xyz/163189/tvbp` 369 ms；无线新闻 `pull-f5-mptcp…wxxw.flv` 161 ms + `cdn.qd.je/163189.php?id=wxxw` 356 ms；新唐人亚太 `aplive200` 279 ms；美东 `HD-NY` 2/3 664 ms（波动，不换）。注：wnhhh 19:08 CST 版重新列出明珠台 `http://120.234.44.98:18180/TV00000000000000000035@HHZT` 与翡翠台 `http://183.62.8.58:50085/tsfile/live/0017_1.m3u8?key=txiptv&playlive=1&authid=0`（都是国内非标端口 CDN 云端测不了），凤凰中文仍是 `bobohome.ignorelist.com:20247`；晚间轮未动白名单，明早 build 会按当日 wnhhh 版本更新明珠台第 1 路与翡翠台第 2 路。）
  （2026-12-25 06:00 复核：翡翠台 `indevs fct` probe 98 ms 通过；明珠台第 2 路 `cdn5.163189.xyz/163189/mztvtt` 81 ms；凤凰中文第 2 路 `cdn.qd.je/163189/fhzw` 83 ms；凤凰资讯第 2 路 `cdn.qd.je/163189/fhzx` 35 ms；TVB Plus `cdn5.163189.xyz/163189/tvbp` 23 ms、无线新闻 `cdn.qd.je/163189.php?id=wxxw` 118 ms；新唐人亚太 `aplive200` 313 ms、美东 `HD-NY` 290 ms 均 probe 通过。wnhhh 12-25 05:36 版变化：翡翠台改成 douyincdn `jade.flv`、凤凰中文改成 `bobohome.ignorelist.com:20247`（非标端口，云端测不了）、仍不含明珠台 / 凤凰资讯。）
  （2026-12-24 19:00 晚复核（各 3 轮）：翡翠台 `indevs fct` 3/3、中位 97 ms；明珠台 `cdn3.indevs.in/stream/tvb/mzt/stream_0.php` 3/3、73 ms，第 2 路 `cdn.qd.je/163189.php?id=mzt` 446 ms，第 1 路 50085 仍为写死回退（非标端口）；凤凰中文第 1 路 `cdn3.indevs.in/stream/live/fhzw/` 3/3 但有一次 4,076 ms 毛刺（中位 94 ms）；凤凰资讯第 2 路 `cdn.qd.je/163189/fhzx` 312 ms；TVB Plus 181 ms、无线新闻 181 ms；新唐人亚太 `aplive200` 99 ms；新唐人美东 `HD-NY` 首轮 404、复测 1/4 通过 654 ms（波动，不换）。注：wnhhh 19:07 版新列了明珠台 `120.234.44.98:18180/...` 与翡翠台 `gd.wsd.gd.cn:1698` 两条国内 CDN 地址，晚间轮未动白名单，明早 build 会按当日 wnhhh 版本取明珠台第 1 路。）
  （2026-12-24 06:00 复核：翡翠台 `indevs fct` probe 112 ms 通过；明珠台第 2 路 `cdn.qd.je/163189.php?id=mzt` 96 ms、`indevs mzt` 95 ms 均在候选；凤凰中文第 1 路 `cdn3.indevs.in/stream/live/fhzw/` 单次 connect_error（curl 200 / 2.1 s）、第 2 路 `cdn.qd.je/163189/fhzw` 43 ms；凤凰资讯第 2 路 `cdn.qd.je/163189/fhzx` 61 ms；TVB Plus 160 ms、无线新闻 157 ms；新唐人亚太 `aplive200` 272 ms、美东 `HD-NY` 268 ms 均 probe 通过。）
  （2026-12-23 19:00 晚复核：翡翠台 `indevs fct` 200 / 1080p25（`stream_0.php` 200，probe 305 ms）；明珠台 `indevs mzt` 主列表 200 / 1080p25、`stream_0.php` 200（probe 286 ms）；新唐人亚太 `aplive200` 200（108 ms）；新唐人美东 `HD-NY` master 200（517 ms）；凤凰中文 / 资讯第 1 路 8445、明珠台第 1 路 50085 属非标端口云端不可测。）
  （2026-12-23 06:00 复核：翡翠台 `indevs fct` 200 / 1080p25（子列表 `stream_0.php` 200）；明珠台 `indevs mzt` 主列表 200 / 1080p25；新唐人亚太 `aplive200` 200（79 ms）；新唐人美东 `HD-NY` master 200、`tracks-v4a1/mono.m3u8` 200、最新分片 200（691,840 B）；凤凰资讯第 2 路 `cdn.qd.je/163189/fhzx` ffprobe = 1080p H.264 + AAC 视频；凤凰中文 / 资讯第 1 路 8445 与明珠台第 1 路 50085 属非标端口云端不可测。）
  （2026-12-22 19:00 晚复核：翡翠台 `indevs fct` 200 / 1080p25（`stream_0.php` 200）；明珠台 `indevs mzt` 主列表 200 / 1080p25、`stream_0.php` 200；新唐人亚太 `aplive200` 200；新唐人美东 `HD-NY` master 200（1080p 档在位）；凤凰中文 / 资讯第 1 路 8445 与 TVB Plus 第 1 路 64012 属非标端口云端不可测。）
- **翡翠台例外**：第 1 路用 `fixed` 写死为 indevs 的源（2026-12-15 19:45 由 404 的 `hlt` 换成同服务商新入口
  `https://cdn3.indevs.in/stream/tvb/fct/`），每日更新**不会**被 wnhhh 覆盖，
  原国内直连自动降为第 2 路、`cdn.qd.je` 为第 3 路。
- **新唐人亚太台（2026-12-13 17:45 新增，本人指定要看）**：官方 `aplive200` 直链用 `fixed` 写死为
  第 1 路，不参与 wnhhh 换源、也不被云端探测结果淘汰。云端实测：主播放列表 200，
  子列表 → 首条分片真拉到 480p H.264 + AAC 的 MPEG-TS（约 770 KB / 10 s）。
  新唐人美东 1080p（`https://ntd02.akamaized.net/HD-NY/index.m3u8`）同样 200 可拉，
  但节目表与亚太台不同——2026-12-13 17:51 已按本人要求把它**单独做成一个台**，
  紧挨亚太台放在下一条（见下一节）。
- **新唐人美东（2026-12-13 17:51 新增，本人说「想看 1080p」）**：官方 HD-NY 直链用 `fixed`
  写死为第 1 路，只此一条（不挂 360p/720p 的同名备用，免得播放器落到低码率档）。
  云端实测：master 200（702 B，360p/480p/720p/**1920x1080** 四档），1080p 子列表 200，
  首条分片 206 + 真 MPEG-TS；台标沿用 `https://i.imgur.com/iyFXcDy.png`。
- 手动补一刀（不重跑测速）：`python3 scripts/test_streams.py --stage priority`。
- 除 indevs 这条（2026-12-13 云端实测 200 + 1080p50 m3u8 + 分片可拉）外，
  其余国内直连源没经过云端实测，通不通只能以国内家宽实际播放为准。

## 央视整组改用 `LiuQ780/m3utv` 源（2026-12-13 20:05 起，本人指定）

本人原话：「你把直播源里的央视频道，都换成这条直播源里的对应频道」
（`https://raw.githubusercontent.com/LiuQ780/m3utv/main/iptv.m3u8`）。

- **换法**：原「央视」组 36 条线路全部拿掉，换成 LiuQ780 里同名台的线路；每台最多 2 条，
  已按 URL 去重，并跳过本机地址（2026-12-23 起：LiuQ780 12-22 23:31 CST 版在每台最前面放了本机 Docker 代理 `http://host.docker.internal:5000/stream/default/<hash>/index.m3u8`，
  出了那台机器就不能用，`_liuq_usable()` 跳过 localhost / `host.docker.internal` / 127.* / `.local` / `.internal`）。第 1 路取 LiuQ780 自己排在最前的
  （2026-12-27 这版：LiuQ780 12-27 03:00 CST 版里，第 1 路按台在 `221.221.137.78:8000/tsfile/live/000N_1.m3u8?key=txiptv&playlive=1&authid=0`（CCTV-1/2/5/5+/6/7/9/10/12/13/16）与 `110.241.189.123:808/hls/N/index.m3u8`（CCTV-3/8/11/14/15）之间分工，第 2 路取第一个不同 IP 段的 `122.141.60.94:8888/tsfile/live/000N_1.m3u8?key=txiptv&playlive=1&authid=0` 或 `110.241.189.123:808/hls/N/index.m3u8`；
  **CCTV-4**：5 条里 4 条是本机 `host.docker.internal:5000`，过滤后只剩 1 条 `221.221.137.78:8000/tsfile/live/0004_1.m3u8`），
  第 2 路取列表里第一个**不同 IP 段**的源，保证跨运营商。
- **保留的台**：LiuQ780 里没有的 `CCTV-17`（2 条，`http://shangyan-livod-cdn.cmsrict.com/gitv_live/G_CCTV-17-HQ/G_CCTV-17-HQ.m3u8` 393 ms、`https://piccpndali.v.myalicdn.com/audio/cctv17_2.m3u8` 716 ms）；
  `CCTV-4K 超高清`（2 条，`8.134.101.151/cctv4k` 631 ms、`cctvnews.php?id=cctv4k` 1,008 ms）为云端测通上游；`CCTV-8K` 1 条（`8.134.101.151/cctv8k` 622 ms）。`CCTV文化精品` 12-26 晚因 `live.264788.xyz` 整站 302 到报错片 `error_account_pirated.mp4` 删除、12-27 早复核 12 条候选仍全败 → 仍缺台。2026-12-27 06:00 这版整组 **38 条 / 20 频道**（33 条 LiuQ780 + CCTV-17 ×2 + CCTV-4K ×2 + CCTV-8K ×1；CCTV-4 只 1 条）。
- **台标**：用 LiuQ780 自带的 `Jarrey/iptv_logo`（走 `ghfast.top` 代理），顺带修正了原来
  CCTV-1 带着 CCTV15 台标、CCTV-4 带着 CCTV4K 台标这类弄错。
- **规则在脚本里**：`scripts/test_streams.py` 的 `LIUQ_CCTV_TARGETS` + `LIUQ_CCTV_FALLBACK`
  + `enforce_cctv_from_liuq()`。`--stage build` 末尾和 `--stage priority` 都会自动从最新
  `src/LiuQ780__m3utv__iptv.m3u8` 重新取地址；列表挂了或格式变了就退回脚本里写死的 34 条兜底地址。
  这些线路**不进云端淘汰逻辑**，也**不会留在 `iptv-unverified.m3u` 里重复**。
- **限制（重要）**：LiuQ780 的 CCTV 全是国内移动 / 联通 IPTV 内网直连（端口 808 / 9003 / 9000 /
  998 / 1080 / 8088…），美国云的测速机连不出去，**这 38 条里 33 条 LiuQ780 线路没有一条经过云端实测**（同一原因，
  备用的 100 多条 LiuQ780 源也都没测）。能不能播、快不快，只能在国內家宽的电视上实放验证；
  哪台不行就在 TV 上反馈，改 `LIUQ_CCTV_FALLBACK` 换对应台的第 1 / 2 路（或从 LiuQ780 列表里另挑一条）。

## 测速方法与统计

1. **抓取**：`scripts/fetch_sources.py` 读取 `sources.json`（25 仓库 / 79 文件），
   全部下载到 `src/`，同时记录每个仓库的 `pushed_at`、star 数、License。
2. **解析去重**：`scripts/test_streams.py` 支持 `.m3u` / `.m3u8` / `.txt(#genre#)`，
   按流地址去重（67,243 条来自上游 → 34,010 个唯一地址，另补入 10 条轮前备份条目与 CGTN 法语 amagi = 34,020 个被测地址）。
3. **并发实测**（HTTP 200/206、跟随 301/302）：
   - 记录 **TTFB**（首包时间）；
   - 对 HLS：校验返回体确实是 `#EXTM3U`，若是 master playlist 会继续下钻到
     **子播放列表 → 第一条媒体分片**，确认分片真能拉到数据（排除「假 200 HTML 报错页」）；
   - 对直链（.ts/.flv 等）：确认前 32KB 是媒体字节而不是网页；
   - **占位 / 点播判假（2026-12-17 新增）**：播放列表或地址里出现 `nosignal_h264`（`epg.pw` 全站占位）、
     `#EXT-X-PLAYLIST-TYPE:VOD` 配 `/__assets/` 或单段静态图、分片是 `.bmp/.svg` 图片、
     直链是 `.mp4` 点播文件，一律判为「不是直播」（`placeholder_nosignal` / `placeholder_vod` /
     `placeholder_image` / `vod_video`），不再当可用源；**2026-12-26 晚增**：`error_account_pirated` / `darwinchow.com/status/`
     （`live.264788.xyz` 整站 302 的报错片）判 `placeholder_pirated`；原始 URL 不是 .mp4 但重定向落到 .mp4 直链
     （快手点播样片、GitHub raw 30 秒循环片）判 `placeholder_vod`；同主机 `aad.mp4` / `add.mp4`
     （`8.134.101.151`、`8.138.7.223` 浏览器 UA 防盗链）改用播放器 UA 再请求一次，302 到真流才保留；
     **2026-12-27 早增**：`kwimgs.com/bs3/video-hls`（快手点播 CDN，被上游标成「湖南卫视」的 2,096 段 / 3.5 小时录播）判 `placeholder_vod`；**2026-12-27 晚扩**：同族 `/bs3/video-hls`（含 `jsmov2.a.yximgs.com/bs3/video-hls` 22 条）一并拦；**2026-12-28 早增**：`clean_url()` 清掉 URL 末尾字面转义符 `\r\n`（`?zzhed\r\n` 这类脏后缀）；**2026-12-28 晚增**：HLS 媒体列表首分片非 200（如 TRT 2 的 24 h EVENT 列表首段已过期 404）时回退试列表末尾的直播分片；大播放列表被单次 read 截断时用 `_get_all()` 完整读取；
   - 单条超时 10s（连接 6s），瞬时失败自动重试，最多 3 轮。
4. **筛选**：TTFB ≤ 2500ms 且内容校验通过；同名频道按「延迟 + 带宽 + 是否国内 CDN 特征」
   打分，每台保留最优 2 条；剔除 VOD 轮播（huya/yy/metsou 等）、播放器 .swf 页、
   4K/HEVC 测试片、购物/宗教等噪声频道。

五分组条目数（与 m3u / txt 里的分组一一对应）：

| 顺序 | 分组 | 线路 | 频道 |
|---|---|---|---|
| 1 | 央视 | 38 | 20 |
| 2 | 地方台 | 230 | 133 |
| 3 | 港澳台 | 131 | 94 |
| 4 | 国际频道 | 49 | 27 |
| 5 | 其他 | 0 | 0 |
| | **合计** | **448** | **274** |

实测结果分布（按测速时的地区口径统计：央视 + 地方台 = 中国大陆）：

| 地区 | 线路 | 频道 | TTFB 中位 | 最快 | 最慢 |
|---|---|---|---|---|---|
| 央视（仅 9 条可测） | 38 | 20 | 1,382 ms | 775 ms | 2,693 ms |
| 地方台（230 条可测） | 230 | 133 | 898 ms | 38 ms | 6,656 ms |
| 港澳台（128 条可测） | 131 | 94 | 302 ms | 68 ms | 2,903 ms |
| 国际频道（49 条可测） | 49 | 27 | 542 ms | 72 ms | 1,846 ms |

（以上是 **2027-01-02 19:00 晚间检查换源轮**的 TTFB（本轮现场逐条重测，多轮取中位；本轮换上的 / 新增的取 4 轮低并发复测中位，按组中位 / 最快 / 最慢）。
央视 38 条里 29 条是 LiuQ780 / 上游国内直连（非标端口），云端测不了，1,382 ms 只是剩下 9 条（CCTV-4K 775 / 1,638 ms、CCTV-17 964 / 1,687 ms、CCTV-5+ 1,272 ms、CCTV-11 1,350 ms、CCTV-6 1,382 ms、CCTV-8 2,325 ms、CCTV-8K 2,693 ms）的值。
港澳台 131 条里 3 条没计入：凤凰中文第 1 路 8445、凤凰资讯第 1 路 8445、明珠台第 1 路 183.62.8.58:50085（均为 wnhhh 国内直连非标端口）。
地方台最快 亳州农村 38 ms、海峡卫视 59 ms、广州综合 112 ms、广州新闻 131 ms、河北卫视 169 ms；最慢 津南一套 6,656 ms、张掖新闻综合 6,460 ms、南宁影视娱乐 5,010 ms、嘉峪关综合 4,209 ms、余姚姚江文化 3,997 ms、亳州农村 3,438 ms、开化新闻综合 3,338 ms（多为晚高峰与本地 CDN 抖动）；
港澳台最快 凤凰卫视香港台 68 ms、Now新聞台 74 ms、东森新闻美洲 / 东森美洲卫视 96 ms、台视 98–99 ms；最慢 TVBS 欢乐台 2,903 ms、八大娱乐台 2,767 ms、東森財經新聞台 2,735 ms、民视影剧台 2,732 ms、东森洋片台 2,747 ms、公视 2,381 ms、TVB少儿 2,201 ms、梅州客家生活 2,057 ms（hrtv 系晚高峰普遍 2–2.8 s）；
国际频道最快 NBC News NOW 72 ms、DW English 73 ms、France 24 English 87 ms、BBC News 117 ms、NHK World 166 ms；最慢 Arirang TV 1,846 ms、ABC News Live 1,408 ms、VOA 1,277 ms、CGTN 1,131 ms、CGTN 纪录 1,040 ms、TRT World 1,020 ms、BBC One 997 ms、CNA 984 ms。
中位数随并发与到各地的路由波动，本表只用来说明线路活不活，不代表国内秒播体验。）

上一轮 12-28 晚间检查全流程：备份 `dist/` + `README.md`（另存 `work/build-stats-before-1900-1228.json`、`work/picked-before-1900-1228.json`）→ `work/backup-1228-1900/` → `work/evening-1228e.py --phase probe --conc 24` 对现有 433 条逐条强制 IPv4 重测（首轮可拉 320 / 非标端口跳过 37 / 失败 76；国际频道 14 条同批 connect_error 瞬时抖动，低并发 3 轮复测恢复 13 条）→ `work/recheck-1228e.py`（并发 8）对失败与 >1000 ms 的连测 2 轮（累计 3–4 轮）→ `work/merge-1228e.py` 取中位数 → **可拉 395 / 非标端口跳过 37 / 确认失效 1** → `python3 scripts/fetch_sources.py` 重抓 25 仓库 / 79 文件（**77/79 成功，14.3 MB**；`doulinwan/aptv-live` 的 `out/tv.m3u`、`out/tv.txt` 仍 404）→ `work/e1228e-cands.py --conc 16` 对 1 个死链频道 + 87 个慢首路收集 793 条候选（109 条可拉）→ `work/verify-cands-1228e.py --conc 6 --rounds 4` 4 轮复测 → `work/verify-kenji-1228.py`（25 条 × 3 轮）独立复核 Kenji 18:11 第 6 份报告（CGTN 法语 / TRT 2 / 江苏卫视 4K / NTD English / 明珠新线 / hrtv / Relay 新路径 / CNBC Asia）+ ffprobe → 给 `scripts/test_streams.py` 改 3 处（`trt2` 别名 + `INTL_BRANDS`、`_last_segment()` 回退、`_get_all()` 大列表完整读）→ 写 `work/1228e-plan.json` → `work/apply-1228e.py` 从 `work/backup-1228-1900/dist/` 一次性生成 dist：换 8、删 1、新增 2，未跑 `--stage build` / `--stage priority`。最终 434 条 / 269 频道；`iptv-unverified.m3u` 未动（md5 不变），五分组顺序与其余条目保持不变。

上一轮 12-29 晚间检查全流程：备份 `dist/`、`README.md`、`work/build-stats.json`、`work/picked.json`、`work/entries.json` → `work/backup-1229-1900/` → `work/evening-1229e.py --phase probe --conc 24` 对现有 445 条逐条强制 IPv4 重测（首轮可拉 318 / 非标端口跳过 37 / 失败 90；14 条同批 connect_error 瞬时抖动，低并发 5 轮复核 `work/verify-dead-1229e.py` 恢复 12 条）→ `work/recheck-1229e.py`（并发 6）对失败与 >1000 ms 的连测 2 轮（累计 3–4 轮）→ `work/merge-1229e.py` 取中位数 → **可拉 404 / 非标端口跳过 37 / 确认失效 4** → `python3 scripts/fetch_sources.py` 重抓 25 仓库 / 79 文件（**77/79 成功，14.1 MB**；`doulinwan/aptv-live` 的 `out/tv.m3u`、`out/tv.txt` 仍 404）→ `work/e1229e-cands.py --conc 16` 对 4 条死链 + 55 个慢首路（58 canon）收集 412 条候选（55 条可拉）→ `work/verify-cands-1229e.py --conc 4 --rounds 4` 22 条 × 4 轮复测（含 Kenji 18:18 第 7 份报告线索：CGTN 法语 Relay / TRT 2 / 176868 酒店源 / CNBC Asia / BBC One）+ 独立 4 轮复核 4gtv 华视 → 给 `scripts/test_streams.py` 改 1 处（`clean_url()` 归一化 http 默认端口 `:80`）→ 写 `work/1229e-plan.json` → `work/apply-1229e.py` 从 `work/backup-1229-1900/dist/` 一次性生成 dist（推送前每条 URL 过 `clean_url`）：换 6、删 5、新增 1，未跑 `--stage build` / `--stage priority`。最终 441 条 / 267 频道；`iptv-unverified.m3u` 未动（md5 不变），五分组顺序与其余条目保持不变。

本轮晚间检查全流程：备份 `dist/`、`README.md`、`work/build-stats.json`、`work/picked.json`、`work/entries.json` → `work/backup-1230-1900/` → `work/evening-1230e.py --phase probe --conc 24` 对现有 440 条逐条强制 IPv4 重测（47 s：首轮可拉 340 / 非标端口跳过 37 / 失败 63）→ `work/recheck-1230e.py --rounds 2 --conc 6 --slow 1000`（186 条 → 170，106 条 → 94）→ `work/merge-1230e.py` 取中位数 → 可拉 393 / 非标端口跳过 37 / 失败 10 → `work/verify-dead-1230e.py 3 5`（并发 3、5 轮）复核 10 条：东森洋片台 hrtv 5/5 867 ms 恢复，余 9 条确认失效 → `python3 scripts/fetch_sources.py` 重抓 25 仓库 / 79 文件（首次 gh 技能未加载 repo_meta 为空导致 iptv-org / vbskycn 分支回退 main 而 404；读 `skills/github/SKILL.md` 后重跑 **77/79 成功，14.7 MB**；`doulinwan/aptv-live` 的 `out/tv.m3u`、`out/tv.txt` 仍 404）→ `work/e1230e-cands.py --conc 16` 对 10 条失败线 + 55 个慢首路（63 canon）收集 392 条候选（46 可拉）→ `work/verify-cands-1230e.py --conc 4 --rounds 4` 24 条 × 4 轮复测（候选 + Kenji 18:14 第 8 份报告线索：CGTN 法语 / TRT 2 / 176868 酒店源 / CNBC Asia / BBC One）→ 写 `work/1230e-plan.json` → `work/apply-1230e.py` 从 `work/backup-1230-1900/dist/` 一次性生成 dist（每条 URL 过 `clean_url`）：换 9、删 7、新增 2，未跑 `--stage build` / `--stage priority`。最终 435 条 / 268 频道；`iptv-unverified.m3u` 未动（md5 不变），五分组顺序与其余条目保持不变。

本轮晚间检查全流程：备份 `dist/`、`README.md`、`work/build-stats.json`、`work/picked.json`、`work/entries.json` → `work/backup-1231-1900/` → `work/evening-1231e.py --phase probe --conc 24` 对现有 442 条逐条强制 IPv4 重测（82 s：首轮可拉 337 / 非标端口跳过 37 / 失败 68）→ `work/recheck-1231e.py --rounds 1 --conc 6 --slow 1000` 两轮（174 条 → 161 可拉，95 s；116 条 → 114 可拉，36 s）→ `work/merge-1231e.py` → 可拉 404 / 非标端口跳过 37 / 失败 1 → `work/verify-dead-1231e.py 3 5` 复核 1 条（金鹰卡通 第 2 路 0/5 `http_410`）→ `python3 scripts/fetch_sources.py` 重抓 25 仓库 / 79 文件（**77/79 成功，14.5 MB**；`doulinwan/aptv-live` 的 `out/tv.m3u`、`out/tv.txt` 仍 404）→ `work/e1231e-cands.py --conc 16` 对 1 条死链 + 56 个单次 >1000 ms 首路收集 713 条候选（70 可拉）→ `work/1231e-missing.py 16` 对仍缺台（TRT 2 / CNBC Asia / 农林卫视 / CCTV文化精品 / 人间卫视）52 条候选探活 → `work/verify-list-1231e.py`（并发 4、4 轮）复核 60 条（候选 + Kenji 18:14 第 9 份报告线索）→ 写 `work/1231e-plan.json` → `work/apply-1231e.py` 从 `work/backup-1231-1900/dist/` 一次性生成 dist（每条 URL 过 `clean_url`）：换 8、删 1、新增 3，未跑 `--stage build` / `--stage priority`。最终 444 条 / 275 频道；`iptv-unverified.m3u` 未动（md5 不变），五分组顺序与其余条目保持不变。

本轮晚间检查全流程：备份 `dist/`、`README.md`、`work/build-stats.json`、`work/picked.json`、`work/entries.json`、`work/results.json`、`sources.json` 与 `notes.md` → `work/backup-0101-1900/` → `work/evening-0101e.py --phase probe --conc 24` 对现有 449 条逐条强制 IPv4 重测（34 s：首轮可拉 347 / 非标端口跳过 36 / 失败 66）→ `work/recheck-0101e.py --rounds 2 --conc 6 --slow 1000`（183 条 → 168 可拉，85 s；99 条 → 90 可拉，56 s）→ `work/merge-0101e.py` 取中位数 → 可拉 404 / 非标端口跳过 36 / 失败 9 → `work/verify-dead-0101e.py 3 5` 复核 9 条 → 全部 0/5 确认失效 → `python3 scripts/fetch_sources.py` 重抓 25 仓库 / 79 文件（**77/79 成功，14.7 MB**；`doulinwan/aptv-live` 仍 404）→ `work/e0101e-cands.py --conc 16` 对 9 条死线 + 42 个单次 >1000 ms 首路收集 481 条候选（30 可拉）→ `work/missing-0101e.py 16` 按精确名（含繁体 / 「Relay」变体）为 掉台 / 弱线 / 仍缺台收集 145 条候选 → `work/extra-0101e.py` 另测 10 条繁体 / 酒店 / Relay 候选 → `work/verify-list-0101e.py`（并发 4、4 轮）复核 17 条候选 + Kenji 18:19 第 10 份报告线索（另 Arirang 6 条、ViuTVsix 2 条单独 4 轮复核）→ 写 `work/0101e-plan.json` → `work/apply-0101e.py` 从 `work/backup-0101-1900/dist/` 一次性生成 dist（每条 URL 过 `clean_url`）：换 5、删 5、新增 3，未跑 `--stage build` / `--stage priority`。最终 447 条 / 270 频道；`iptv-unverified.m3u` 未动（md5 不变），五分组顺序与其余条目保持不变；`work/spotcheck-0101e.py` 抽查 3 轮 20 条（seed 20261230 / 20261231 / 20270101）→ **56/60 = 93%**。

本轮晚间检查全流程：备份 `dist/`、`README.md`、`work/build-stats.json`、`work/picked.json`、`work/entries.json`、`work/results.json`、`sources.json` 与 `notes.md` → `work/backup-0102-1900/` →
`work/evening-0102e.py --phase probe --conc 24` 对现有 448 条逐条强制 IPv4 重测（40 s：首轮可拉 333 / 非标端口跳过 30 / 失败 85）→ `work/recheck-0102e.py --rounds 2 --conc 6 --slow 1000`（204 条 → 185 可拉 89 s；118 条 → 112 可拉 63 s）→ `work/merge-0102e.py` 取中位数 → 可拉 412 / 非标端口跳过 30 / 失败 6 →
`work/verify-dead-0102e.py 3 5`（并发 3、5 轮）复核 6 条 → 中天亞洲台 5/5 613 ms 恢复，确认失效 3 条（八大第一台 hrtv、CCTV-9 第 2 路、CCTV-16 第 2 路）→
`python3 scripts/fetch_sources.py`（**77/79 成功，14.9 MB**；`doulinwan/aptv-live/out/tv.m3u`、`out/tv.txt` 仍 404 沿用旧缓存，第 15 日；`wnhhh` 19:07:18 版 1,249 频道 / 1,389 条、`LiuQ780` 11:31 CST 版 14,999 条）→
`work/e0102e-cands.py --conc 16`（1,603 条候选 / 90 可拉）+ `work/srcsearch-0102e.py`（新抓 src 15 个目标台 567 条候选 / 34 可拉）→ `work/verify-list-0102e.py`（并发 4、4 轮）复核 16 条（BBC One 新入口 4/4 779 ms、CCTV-9/16 的 163189 / jdshipin 候补各 4/4）→ `work/0102e-strict-list.json` 严格可播 15 条（7 live / 5 no_video（163189 系）/ 3 fail）→ `work/0102e-plan.json` → `work/apply-0102e.py` 从 `work/backup-0102-1900/dist/` 一次性生成 dist（未跑 `--stage build` / `--stage priority`；`iptv-unverified.m3u` 未动）：**换 2、删 1、新增 1** → **448 条 / 274 频道** → `work/spotcheck-0102e.py` 抽查 3 轮 20 条（seed 20261230 / 20261231 / 20270101）→ **55/60 = 92%**。

本轮早间全量流程：备份 `dist/`、`README.md`、`work/build-stats.json`、`work/picked.json`、`work/entries.json`、`work/results.json`、`sources.json`、`scripts/test_streams.py` → `work/backup-0102-0600/` → 删 `work/results.json` 清缓存 → `python3 scripts/fetch_sources.py`（**77/79 成功，14.6 MB**；`doulinwan/aptv-live/out/tv.m3u`、`out/tv.txt` 仍 404 沿用旧缓存）→
`python3 scripts/test_streams.py --stage probe --conc 60`（**34,010 个唯一地址**，分 6 段断点续跑，首轮可拉 **3,839**）→ `work/retry-0102.py`（断点续跑断瞬态失败）r1 并发 120 → 5,165、r2 并发 120 → 5,870、`work/retry-0102-429.py`（并发 16）→ 5,886 →
`work/verify-0102.py` 并发 4、3 轮复核 69 条昨夜成品里掉线 / 瞬态旧线（4gtv 系列 / hrtv / cztvcloud / jlntv / 句容 / 176868 酒店源 / BBC One / Sky News / NHK / Bloomberg / CBS News / AJE / CGTN 西语 / Arirang 等）→ 59 条采纳（3/3 55 条 + 2/3 4 条）→ `work/adopt-0102.py` 写回 results 并把 9 条缺的条目（3 条 `176868.cloud` 酒店源 + 6 条上游旧条目）从轮前备份补进本次 `work/entries.json`（不进 `sources.json`）→
`--stage build` → 455 条 / 276 频道 → `work/verify-0102.py` 3 轮复核 CGTN 法语 amagi `cgtn-fr-rakuten`（3/3 279 ms）→ 补入 entries 与 results → `--stage build` → 456 条 / 276 频道 →
`work/strict-0102.py` 对成品 402 条非固定线路跑严格可播复核（分片 + ffprobe + `#EXT-X-ENDLIST`）→ 发现 **`catvod.com` 38 条是 10 秒 VOD 占位（`www.catvod.com/backup.m3u8`）** → 把 41 条 catvod 结果标 `placeholder_vod_catvod` → `--stage build` → 最终 **448 条 / 274 频道**（央视 38/20、地方台 230/133、港澳台 132/94、国际频道 48/27）；`work/spotcheck-0102.py` 抽查 3 轮 20 条（seed 20261230 / 20261231 / 20270101）→ **59/60 = 98%**。

本轮早间全量流程：备份 `dist/`、`README.md`、`work/build-stats.json`、`work/picked.json`、`work/entries.json`、`work/results.json` → `work/backup-0101-0600/` → 删 `work/results.json` 清缓存 → `python3 scripts/fetch_sources.py`（**77/79 成功，14.8 MB**；`doulinwan/aptv-live/out/tv.m3u`、`out/tv.txt` 仍 404 沿用旧缓存）→ `python3 scripts/test_streams.py --stage probe --conc 60`（**34,288 个唯一地址**，分 6 段断点续跑，首轮可拉 **3,967**）→ `work/retry-0101.py`（断点续跑断瞬态失败）r1 并发 40→120 → 5,499、r2 并发 120 → 6,058、`work/retry-0101-429.py`（并发 10）→ 6,084 → `work/verify-0101.py` 并发 4、3 轮复核 34 条（BBC One / CBS News / TRT 2 / 东森幼幼台 / 民视影剧台 / 香港C+频道 / 山东教育卫视 / 句容党建·生活 / 怀仁 / 滦平 / 平泉 / 武进生活）→ 26 条采纳；3 条 `176868.cloud` 酒店源另 5 轮全部 5/5（`work/verify-0101b.json`）→ `work/adopt-0101.py` 写回 results 并把 3 条 `bulem59` 酒店条目从备份补进本次 `work/entries.json`（不进 `sources.json`）→ `--stage build` → 再 `work/verify-0101.py` 3 轮复核 15 条「少线」候选（CGTN 俄语 / 法语 / Sky News / Fox News / TVB娱乐新闻台 / 民视综艺台 / 澳视澳门 / 东森美洲卫视）→ 采纳 6 条 → 再 `--stage build` → 最终 **449 条 / 271 频道**（央视 38/20、地方台 230/131、港澳台 131/92、国际频道 50/28）；`work/spotcheck-0101.py` 抽查 3 轮 20 条（seed 20261230 / 20261231 / 20270101）→ **58/60 = 97%**。

本轮早间全量流程（2026-12-30 版）：备份 `dist/`、`README.md`、`work/build-stats.json`、`work/picked.json`、`work/entries.json` → `work/backup-1230-0600/` → 删 `work/results.json` 清缓存 →
`python3 scripts/fetch_sources.py`（**77/79 成功，14.1 MB**，`doulinwan/aptv-live/out/tv.m3u` 与 `out/tv.txt` 仍 404 沿用旧缓存）→
`python3 scripts/test_streams.py --stage probe --conc 60`（**34,746 个唯一地址**，分 6 段断点续跑，首轮可拉 **4,101**）→
`work/retry-1230.py`（`work/retry-1229.py` 的 done 文件断点续跑版）多轮瞬时失败重测：r1 并发 60→120 → 5,479、r2 并发 120 → 6,017、r3 并发 120 → 6,467、`work/retry-1230-429.py`（并发 10）补测 http_429 → 6,485、r4 并发 25–40 部分轮 → 6,823 →
`work/verify-1228.py work/verify-1230-urls.json 4 4`（并发 4、4 轮）复核 3 条 `176868.cloud` 酒店源 4/4 / 4/4 / 4/4（512 / 528 / 711 ms）→ `work/adopt-1230.py` 把 3 条写回 `results.json` 并把 kf129378 `bulem59` 的 3 个条目补进本次 `entries.json`（未进 `sources.json`）→
`work/verify-1228.py work/verify-1230b-urls.json 3 4`（3 轮）与 `work/verify-1228.py work/verify-1230c-urls.json 4 6`（4 轮）低并发复核 13 + 27 条关键 / 掉线缺线候选 → `work/adopt-1230b.py` 采纳 8 + 25 条 →
首轮 build 425 条 / 255 频道（早间瞬时 connect_error 导致 BBC One、CCTV-4K/8K、CGTN 西语、TVB经典台 等掉线）→ 复核采纳后重 build 440 条 / 269 频道 →
发现 凤凰资讯台 第 2 路被 dickens0904 的 ifeng 纯音频流（`…_audio.m3u8`）抢占 → `scripts/test_streams.py` 的 `CROSS_CONTAM` 追加 `phoenix_info` / `phoenix_cn` 屏蔽 `_audio.` → 重 build 终端 **440 条 / 269 频道**（央视 38/20、地方台 235/137、港澳台 119/85、国际 48/27）。
三轮抽查（seed 20261229–31）各 20 条 60/60 = 100%。

上一轮 12-29 早间全量流程：备份 `dist/`、`README.md`、`work/build-stats.json`、`work/picked.json`、`work/entries.json` → `work/backup-1229-0600/` → 删 `work/results.json` 清缓存 →
`python3 scripts/fetch_sources.py`（首次 57/79、gh 技能未加载 repo_meta 为空；读 `skills/github/SKILL.md` 后重跑 **77/79 成功，14.2 MB**，`doulinwan/aptv-live/out/tv.m3u` 与 `out/tv.txt` 仍 404 沿用旧缓存）→
`python3 scripts/test_streams.py --stage probe --conc 60`（**34,113 个唯一地址**，分 7 段断点续跑，首轮可拉 **5,631**）→
`--retry-failed` 若干次后改成自写 `work/retry-1229.py`（bug：原脚本 retry-failed 用过滤后的 done 算 tries，tries 永远停在 1，且每次 todo 从头开始；新脚本用 done 文件断点续跑，tries 正常递增）两轮（conc 60 → 120）→ **8,315 可拉** →
`work/verify-1228.py work/verify-1229-urls.json 4 4`（并发 4，4 轮）复核 12 条掉线 / 缺线候选：`176868.cloud` 3 条 4/4（702 / 725 / 931 ms）、梅州客家生活 4/4 596 ms、TRT 2 4/4 371 ms、澳视澳门 4/4 566 ms、中视新闻 3/4 617 ms、Arirang 4/4 445 ms、苏州4k 3/4 426 ms、八大第一台 hrtv 3/4 1,498 ms →
`work/adopt-1229.py` 把 10 条写回 `results.json`，并把 kf129378 `bulem59` 的 3 个 176868.cloud 条目（八大第一台 / 中天娱乐台 / 纬来电影台）补进 `work/entries.json`（未进 `sources.json`）→
给 `scripts/test_streams.py` 的 `CROSS_CONTAM` 追加 `aje` / `bbc_news` / `cbs_news` / `tv5` 4 个频道（挡阿语 AJA、BBC 各语种子台、CBS slate 占位、TV5Monde 子台与蒙古 TV5）→ `--stage build` → **445 条 / 268 频道**（央视 38/20、地方台 231/134、港澳台 126/86、国际 50/28）。

上一轮 12-28 早间全量流程：备份 `dist/`、`README.md`、`work/build-stats.json`、`work/picked.json` → `work/backup-1228-0600/` → 删 `work/results.json` 清缓存 →
`python3 scripts/fetch_sources.py`（**77/79 成功，11.5 MB**，`doulinwan/aptv-live/out/tv.m3u` 与 `out/tv.txt` 404 沿用旧缓存）→
`python3 scripts/test_streams.py --stage probe --conc 60`（25,896 个唯一地址，分 5 段断点续跑，首轮可拉 2,762）→
`--retry-failed` 两轮瞬时失败重试（并发 60 → 100）→ 4,297 →
`work/rescue-1228.py`（并发 4）对 33 条掉线 / 缺线候选 3 轮复测 → `work/verify-1228.py`（3 轮）确认 7 条救回：BBC One、TRT World、卫视中文台、RTHK普通话台、香港C+频道、梅州客家生活、Now新聞台 →
`work/adopt-1228.py` 把这 10 条写回 `results.json`，并把 kf129378 `bulem59` 的 3 个 176868.cloud 酒店源条目（八大第一台 / 中天娱乐台 / 纬来电影台，另跑 5 轮复测 5/5）补进 `work/entries.json`（未进 `sources.json`）→
给 `scripts/test_streams.py` 加 2 处修复（`tvb_classic` 别名 + `clean_url()` 去 `\r\n`）→ `--stage build` → **433 条 / 269 频道**（央视 38/20、地方台 232/138、港澳台 117/84、国际 46/27）。
上一轮 12-27 早间全量流程：备份 `dist/` → `work/backup-1227-0600/`（`dist/` + `README.md`）→ 删 `work/results.json` 清缓存 →
`python3 scripts/fetch_sources.py`（**77/79 成功，12.3 MB**，`doulinwan/aptv-live/out/tv.m3u` 与 `out/tv.txt` 404 沿用旧缓存）→
`python3 scripts/test_streams.py --stage probe --conc 60`（28,964 个唯一地址，分 5 段断点续跑，首轮可拉 3,323）→
`work/retry-1227.py` / `retry-1227b.py`（conc 100 / 120）两轮瞬时失败重试 → 4,745 →
早间网络抖动，`work/rescue-1227.py`（并发 8 → 4）按 `rescue-1227-cands.py` 的掉线 / 缺线 canon 候选 215 条 + 按频道名的掉台 / 缺线候选 125 条 + 4gtv 与 FTV 12 条低并发复测，共 352 条救回 74 条 → 4,819 →
`--stage build` 首轮 399 条 / 238 频道（央视 35/18、地方台 232/132、港澳台 91/64、国际 41/24）→ rescue a 后重 build 427 / 257（央视 36/19、地方台 232/132、港澳台 112/79、国际 47/27）→ rescue b 后 432 / 262（38/20、234/135、113/80、47/27）→ rescue c 后 436 / 263（38/20、234/135、117/81、47/27）→
发现湖南卫视第 2 路混入快手点播录播 `txmov2.a.kwimgs.com/bs3/video-hls/…`（3.5 小时、2,096 段、`#EXT-X-ENDLIST`）→
给 `scripts/test_streams.py` 的 `VOD_RELAY` / `_placeholder_reason` 加 `kwimgs.com/bs3/video-hls` → `placeholder_vod`，单条重测判假 → 重 build 最终 **436 条 / 263 频道**（湖南卫视第 2 路回到芒果 `HNWSZGST` 663 ms）。

上一轮 12-27 晚间检查全流程：备份 `dist/` + `README.md` → `work/backup-1227-1900/`（另存 `work/build-stats-before-1900-1227.json`、`work/picked-before-1900-1227.json`）→ `work/evening-1227.py --phase probe --conc 24` 对现有 436 条逐条强制 IPv4 重测（35 s：首轮可拉 333 / 非标端口跳过 37 / 失败 66）→ `work/recheck-1227e.py`（并发 8）对失败与 >1000 ms 的 190 条连测 3 轮（累计 4 轮）→ `work/merge-1227e.py` 取中位数 → **可拉 390 / 非标端口跳过 37 / 确认失效 9** → `python3 scripts/fetch_sources.py` 重抓 25 仓库 / 79 文件（**77/79 成功，12.2 MB**；`doulinwan/aptv-live` 的 `out/tv.m3u`、`out/tv.txt` 仍 404）→ `work/e1227e-cands.py --conc 20` 对 6 个死链频道 + 52 个慢首路（58 canon）收集 531 条候选（41 条可拉）→ `work/e1227e-verify.py` 3 轮验证 → `work/verify-kenji-1227.py`（91 条 × 3 轮）独立复核 Kenji 18:16 报告（江苏卫视4K / NTD English / 凤凰 indevs / 明珠 / TVB Plus / 中天新闻 / 掉线台候选 / CGTN 法语 / CNBC Asia / Relay 新路径 / kf129378 新文件抽样）→ 对安多 / 中天新闻 / 金鹰 / 安多候选再补 4–5 轮 → 写 `work/1227e-plan.json` → `work/apply-1227e.py` 从 `work/backup-1227-1900/dist/` 一次性生成 dist：换 12、删 5、新增 5，未跑 `--stage build` / `--stage priority`。最终 436 条 / 264 频道；`iptv-unverified.m3u` 未动（md5 不变），五分组顺序与其余条目保持不变。

上一轮 12-26 早间全量流程：把上一版 `dist/` 从 `.tmp/liyihua327`（`9fe972e`）备份到 `work/dist-before-0600-1226/` → 删 `work/results.json` 清缓存 →
`python3 scripts/fetch_sources.py`（**77/79 成功，12.2 MB**，`doulinwan/aptv-live/out/tv.m3u` 与 `out/tv.txt` 404 沿用旧缓存）→
`python3 scripts/test_streams.py --stage probe --conc 60`（29,359 个唯一地址，分 5 段断点续跑，首轮可拉 3,675）→
`work/retry-0626.py` / `retry-0626b.py` 两轮瞬时失败重试 → 5,098 →
早间网络抖动，用 `work/rescue-0626.py` 以并发 8 复测 218 条（掉台 / 缺线频道候选）救回 62 条 → 5,160 → 再补测 41 条救回 2 条（CCTV-4K）→ **5,162 可拉** →
`python3 scripts/test_streams.py --stage build`（末尾自动套用港台白名单 8 条与央视 LiuQ780 整组）。
本轮在 `scripts/test_streams.py` 的 `CROSS_CONTAM["sky_news"]` 追加 `skynewsarabia`（Metruee 的 Sky News Arabia 是阿拉伯语台，被前缀别名归进 Sky News）。
首轮 build 408 条 / 245 频道，第一轮 rescue 后 444 / 267，第二轮 rescue 补回 CCTV-4K 后 446 / 268，修 `sky_news` 去掉误归的 skynewsarabia 后最终 **445 条 / 268 频道**。

上一轮 12-26 晚间检查全流程：备份 `dist/` → `work/dist-before-1900-1226/` → `work/evening-1226.py --phase probe --conc 24` 对现有 445 条逐条强制 IPv4 重测（首轮可拉 344 / 非标端口跳过 36 / 失败 65）
→ `work/recheck-1226b.py --rounds 3 --conc 6 --slow 1000` 对失败与 >1000 ms 的 168 条低并发复测 3 轮（累计 4 轮）→ `work/merge-1226.py` 取中位数 → 可拉 405 / 非标端口 35→36 / 确认失效 4
→ `fetch_sources.py` 重抓 25 仓库 / 79 文件（**77/79 成功，12.4 MB**；`doulinwan/aptv-live` 的 `out/tv.m3u`、`out/tv.txt` 仍 404）
→ `work/e1226-cands.py --conc 16` 对 4 死链 + 62 慢首路（65 canon）收集 1,122 条候选（95 可拉）→ `work/e1226-verify.py` 3 轮验证 → 换 天津/兵团/延边等候选
→ 逐条核对落地页发现 11 条「假活」占位（206.187.210.30 快手样片、live.264788.xyz 报错片、8.138.7.223 `add.mp4`、my5353 循环片）→ 给 `scripts/test_streams.py` 加 3 条占位判假规则
→ `work/e1226-cands2.py --conc 16` 给占位/掉线台收集 426 条候选（13 可拉）→ `work/e1226-extra.py` / `e1226-extra2.py` / `e1226-verify.py` 3 轮验证（含 Kenji 18:18 报告的 CGTN 法语 4 条、CNBC Asia、江苏卫视）
→ 写 `work/1226-plan.json` → `work/apply-1226.py` 从 `work/dist-before-1900-1226/` 一次性生成 dist：换 12、删 11、新增 1，未跑 `--stage build` / `--stage priority`。
最终 435 条 / 264 频道；`iptv-unverified.m3u` 未动（md5 不变），五分组顺序与其余条目保持不变。

上一轮 12-25 晚间检查全流程：备份 `dist/` → `work/dist-before-1900-1225/` → 对现有 438 条逐条强制 IPv4 重测（并发 24，首轮可拉 332 / 非标端口跳过 36 / 失败 70）
→ 失败与 >1000 ms 的 201 条以并发 6 复测 1 轮（57 s）→ 379 可拉，再对仍失败/仍慢的做 2 轮（累计最多 5 轮）→ 可拉 402 / 非标端口跳过 36 / 失效 0
→ `fetch_sources.py` 重抓 25 仓库 / 79 文件（77/79 成功，12.3 MB）→ 对 58 个慢速首路频道收集 493 条候选并实测（59 条可拉）
→ 换 1 条首路（江苏卫视）、新增 1 条（CGTN 法语第 2 路 rakuten），未跑 `--stage build` / `--stage priority`。
最终 439 条 / 269 频道。

上一轮 12-25 早间全量流程：清缓存重抓 25 仓库 / 79 文件（77/79 成功，12.5 MB）→ 29,372 个唯一地址全量实测
（首轮 3,613 → 两轮重试 5,156 → 低并发 rescue 126 条救回 61 → 5,217 可拉）→ `--stage build`。最终 438 条 / 269 频道。

### 必须说明的限制

- **测速节点在美国 AWS（oregon, us-west-2）**，不是中国大陆家宽。这里测出的
  TTFB 只能证明「线路活着、拉得到分片、响应不慢」，**不等于国内直连的实际秒播体验**。
  CPU/网络环境差异会让国内实测值普遍更低或更高，尤其跨境国际台。
- **地区限制源**：翡翠台、明珠台、东森等大量港台源对非香港 IP 返回 403/超时，
  云端测不过并不代表国内也看不了，这类被归入 `iptv-unverified.m3u` 备用池。
- **非 80/443 端口**（8006、8080、9901、12000 等）与**纯 IPv6 源**，本环境策略上
  连不出去，属于「无法判定」，同样放进了备用池，未被当成死链丢弃。
- **换源记录（2026-12-13 11:30）**：与 `wnhhh/iptv-list` 做了同轮并发对比（同一套
  TTFB + 分片校验），对宁夏、山东、四川、新疆、内蒙古、甘肃、北京、河北卫视和
  CCTV-13、河南、厦门、Arirang、浙江新闻、延边卫视等把偏慢或失效的备用线路换成了
  更快更稳的一条；CCTV / 卫视的主力绝大多数仍比对方快，未替换。
- **换源记录（2027-01-01 19:00 晚间检查换源轮）**：449 条逐条重测（强制 IPv4）→ 首轮可拉 347 / 非标端口跳过 36 / 失败 66，低并发（并发 6）复测 2 轮 → 可拉 404 / 非标端口跳过 36 / 失败 9，并发 3 复测 5 轮 → **确认失效 9（全部 0/5）**；
  重抓 25 仓库 / 79 播放列表（77/79 成功，14.7 MB）→ 对 51 个 canon（9 死线 + 42 个单次 >1000 ms 首路）收集 481 条候选（30 可拉）+ 掉台 / 弱线 / 仍缺台按名 145 条候选 → 并发 4、4 轮复核 → 换 5 条、删 5 条、新增 3 条 → **447 条 / 270 频道**。
  ① **换 5 条**：中天新闻台 第 2 路 → `http://8.134.101.151/ztxw` 4/4 733 ms（原 douyincdn `ztxw.flv` 0/5）；民视第一台 第 2 路 → `http://newtvsuper.com/play/sl3_vuhzClmRELuxF4twhoy01WybIe82-kyFJNEC0zA` 4/4 298 ms（原 hami 0/5 530）；民视台湾台 第 2 路 → `http://newtvsuper.com/play/sl3_vuhzClmRELuxF4twhrT8OzSCjFXh9_Wy8rCAilE` 4/4 300 ms（原 hami 0/5 530）；RTHK 31 第 2 路 → `https://cdn.metvbox.stream/v2/live/hv5gxvmgu90u/b490f5a4578e0e98/708707.m3u8` 4/4 111 ms（原 akamaized 0/5 403）；Arirang TV 第 1 路 → `https://amdlive-ch01-g-ctnd-com.akamaized.net/arirang_1gch/smil:arirang_1gch.smil/playlist.m3u8` 4/4 105 ms（原 chunklist_b3256000 4/4 2,231 ms）。
  ② **删 5 条**：中天娱乐台 第 2 路 hrtv（0/5 timeout，第 1 路 176868.cloud 780 ms 在位）、靖天电影台 第 2 路 hrtv（0/5 timeout，第 1 路 4gtv 186 ms 在位）、东森综合台 唯一 hrtv 线（0/5 timeout，掉台；EBC 東森綜合台这个流仍以「東森綜合2台」在表内 42 ms 在位）、TVB少儿 唯一 hrtv 线（0/5 timeout，掉台，无其他候选）、TRT 2 唯一线（0/5 http_403，掉台，无替代候选）。
  ③ **新增 3 条**：民视影剧台 救回 `http://newtvsuper.com/play/sl3_vuhzClmRELuxF4twhjEZC3S7QKH5gbIsf7qOFtA` 4/4 301 ms（今晨 hrtv 掉台）；人间卫视 救回 2 条 `http://4gtv.cnlive.club/channel/7ed5b6d3/index.m3u8?q=1782639885837` 4/4 180 ms + `https://5ddce30eb4b55.streamlock.net/bltvhd/bltv1/chunklist_w511254805.m3u8` 4/4 829 ms（今晨被 160 上限挤出）。
  ④ **Kenji 18:19 第 10 份报告复核（并发 4、4 轮）**：凤凰 hrtv 全 520 → 本成品凤凰中文 / 资讯 / 香港 无 hrtv 线路（用 `cdn.qd.je` 315 / 304 ms 与 8445 白名单），无影响；浙江 ali-m-l http 版 → 本成品 20 条 `http://ali-m-l.cztv.com/...` 全部 probe 通过（同址 `channel004/1080p` http 4/4 645 ms vs https 4/4 937 ms），未换 https；BBC One 新候选 `one.st23.lol` 4/4 650 ms、1080p25 H.264 真流（2.6 MB 分片），但画面台标 BBC Earth、疑串台 → 未采用，现役 redge 4/4 984 ms 在位；CGTN 法语 4 条候选：`francais-liveali`（第 2 路在位 889 ms）、`4n94cf`（第 1 路在位 542 ms）、amagi `cgtn-fr-rakuten` 4/4 299 ms、`145.239.5.177/214` 4/4 618 ms（现 2 路皆稳，未加线）；Relay（yimu）新香港 / 大陆路径 → 实测 `iptv.yang-1989.xyz/hk/uaw8c9`、`/hk/788qk5` 均 `placeholder_nosignal` 4/4（该域为占位流，Kenji 只探到 200），`cn/4n94cf` 在位 542 ms；TRT 2 连续可播说法未复现（0/5 403）；民视影剧台 救回（见 ③）；CNBC Asia 仍无候选；3 条 `176868.cloud` 酒店源稳定（八大第一台 730、中天娱乐台 780、纬来电影台 1,687 ms，均在表内）；中天亞洲台（`176868.cloud` 1,478 ms）与 中天亚洲台（`tv.cloudcdn.me` 693 / 670 ms）并存未合并；农林卫视 0/31、CCTV文化精品 0/11 仍缺。
  ⑤ **上游异动（19:10 CST fetch 的 pushed_at UTC）**：`hujingguang/ChinaIPTV` 11:05:09Z、`wnhhh/iptv-list` 10:34:59Z（列表头「更新时间 2027-01-01 18:34:49　频道数: 879　线路数: 1013」）、`sting2k1/iptv-aggregator` 10:28:38Z、`kakaxi-1/IPTV` 10:17:32Z、`iptv-org/iptv` 10:11:19Z、`vbskycn/iptv` 10:08:41Z、`Titancar98/hk-iptv` 09:03:56Z、`fanmingming/live` 08:23:08Z、`kf129378/iptv-playlist` 07:38:32Z、`tinyproductlab/yimu-m3u-auto` 07:01:27Z、`dickens0904/crab-tv-live` 06:37:24Z、`NotYoungLang/tvbox-live-simple` 06:27:54Z、`raymondchanzip-cell/IPTV-Auto-Update` 06:20:40Z 等；`LiuQ780/m3utv` 03:31:15Z（15,180 条 / 3,557,960 B，与早间同条目数）、`doulinwan/aptv-live` 仍 404（停摆第 13 日）。
  ⑥ **本轮 `scripts/test_streams.py` 改动**：无。
  ⑦ **抽查三轮**（seed 20261230 / 20261231 / 20270101，跳过央视组与白名单 8 条第 1 路，候选池 401 条）**17/20、19/20、20/20 = 56/60 = 93%**（失败 4 条：3 条 cztvcloud 晚高峰 + ViuTVsix 第 1 路 `viu6.flv` 瞬时 404，随后 4/4 163 ms 通过）。
- **换源记录（2027-01-02 19:00 晚间检查换源轮）**：448 条逐条重测（强制 IPv4）→ 首轮可拉 333 / 非标端口跳过 30 / 失败 85，低并发（并发 6）复测 2 轮 → 可拉 412 / 非标端口跳过 30 / 失败 6，并发 3 复测 5 轮 → **确认失效 3（八大第一台 hrtv 0/5+0/4、CCTV-9 第 2 路 0/5、CCTV-16 第 2 路 0/5）**；
  重抓 25 仓库 / 79 播放列表（77/79 成功，14.9 MB）→ 候选 1,603 + 新 src 567 条 → 并发 4、4 轮复核 → 换 2 条、删 1 条、新增 1 条 → **448 条 / 274 频道**（较 06:00 的 448 / 274：线路 0、频道 0；445 URL 不变、3 换掉或删除、3 新增）。
  ① **换 2 条（央视第 2 路按 LiuQ780 19:10 新版同台另挑）**：CCTV-9 第 2 路 `192.151.150.154/live/cctv9hd.m3u8`（0/5 connect_error）→ `http://112.123.243.37:50085/tsfile/live/0010_1.m3u8?key=txiptv&playlive=0&authid=0`；CCTV-16 第 2 路 `173.208.234.146/live/cctv16.m3u8`（0/5 connect_error）→ `http://122.136.195.178:8085/hls/16/index.m3u8`。
  ② **删 1 条**：八大第一台 第 2 路 hrtv（0/5 + 0/4 timeout；第 1 路 `176868.cloud` 846 ms 在位）。
  ③ **新增 1 条**：BBC One 第 2 路 `https://n-5-2.eu.cdn-redge.media/livehls/oeu/mt/live/bbc_one/live.livx/playlist.m3u8`（`nmww/iptv-hunter`；4/4 779 ms；严格复核 live 720p h264；截帧与现役 `r.eu` 同一画面）。
  ④ **Kenji 第 11 份报告（18:13–18:17）复核**：`catvod.com` 19:10 仍 302 → `www.catvod.com/backup.m3u8`（5×2 s VOD + ENDLIST 占位）→ 报告与附件里的 8 条 catvod 线路不采用；`one.st23.lol` 继续排除；TRT 2 `tv-trt2.medya.trt.com.tr` 0/4 `http_403` 未恢复；hrtv 7 条中 1 死 6 慢（0.9–2.8 s）留观；海峡卫视 `168.sryze.cc` 4/4 59 ms 恢复；`akiralereal/iptv`（61 条）无所需台未取用，`nmww/iptv-hunter` 仅取 BBC One 1 条，未改 `sources.json`。
  ⑤ **上游异动（19:10 CST fetch 的 pushed_at UTC）**：`hujingguang/ChinaIPTV` 11:08:13Z、`wnhhh/iptv-list` 11:07:30Z（列表头「2027-01-02 19:07:18　频道数 1249　线路数 1389」）、`vbskycn/iptv` 10:08:53Z、`sting2k1/iptv-aggregator` 09:45:05Z、`kakaxi-1/IPTV` 09:38:05Z、`Titancar98/hk-iptv` 08:42:00Z、`fanmingming/live` 08:20:54Z、`tinyproductlab/yimu-m3u-auto` 06:31:33Z、`dickens0904/crab-tv-live` 06:27:41Z、`NotYoungLang/tvbox-live-simple` 05:49:33Z、`raymondchanzip-cell/IPTV-Auto-Update` 05:44:58Z、`yy-niuma/live-tv` 05:02:54Z、`will2w/auto-m3u` 04:57:27Z、`cyccdma-jim/cinema-config` 04:50:16Z、`kimwang1978/collect-txt` 03:46:55Z、`LiuQ780/m3utv` 03:31:13Z（14,999 条 / 3.52 MB）、`CCSH/IPTV` 02:40:37Z、`kf129378/iptv-playlist` 01:51:46Z、`Metruee/IPTV4self` 01:11:03Z、`iptv-org/iptv` 00:21:57Z、`best-fan/iptv-sources` 01-01 20:48:45Z；`doulinwan/aptv-live` 12-21 15:31:36Z（404 第 15 日）。
  ⑥ **本轮 `scripts/test_streams.py` 改动**：无。
  ⑦ **抽查三轮**（seed 20261230 / 20261231 / 20270101，跳过央视组与白名单 8 条第 1 路，候选池 402 条）**19/20、18/20、18/20 = 55/60 = 92%**（5 条失败全是 `ali-m-l.cztv.com` 晚高峰 `segment_fail`：浙江数码时代 / 浙江公共新闻 / 浙江经济 低并发 3 轮仍 0/3，之江纪录 3/3 650 ms、中国蓝新闻 3/3 1,748 ms 恢复）。
- **换源记录（2027-01-02 06:00 早间全量更新轮）**：清缓存全量重测 34,010 个唯一地址（+10 条补入 = 34,020 结果）→ 首轮可拉 3,839 → r1 5,165 → r2 5,870 → 429 补测 5,886 → 3 轮低并发复核采纳 60 条 → **5,946 可拉**（17.5%）→
  重抓 25 仓库 / 79 播放列表（77/79 成功，14.6 MB）→ `--stage build` 456 条 / 276 频道 → **严格可播复核发现 `catvod.com` 38 条 10 秒 VOD 占位** → 剔除后 `--stage build` → **448 条 / 274 频道**（较 01-01 19:00 的 447 / 270：线路 +1、频道 +4；316 条 URL 不变、131 条换掉或删除、132 条新增）。
  ① **假直播剔除**：`iptv.catvod.com/catvod.php?id=*`、`live.catvod.com/live.php?id=*` 全部 302 到 `www.catvod.com/backup.m3u8`（5×2 s VOD、`#EXT-X-ENDLIST`，36 个台同一份 258 B 播放列表）→ 41 条结果标 `placeholder_vod_catvod` → 成品 0 条；**三沙卫视**（原 2 条全是占位）与 **纬来育乐台**（原 2 条 `live.catvod.com` 全是占位）掉台，东森洋片台 只留 hrtv。
  ② **`iptv.yang-1989.xyz` Relay 假直播**：`/cn/4n94cf.m3u8`、`/cn/ur5grq.m3u8` 实测单分片 10 秒 VOD（`seg_00000.bmp` + ENDLIST）→ 本轮 probe 判 `placeholder_nosignal`，成品 0 条；CGTN 法语 第 2 路 改 amagi `cgtn-fr-rakuten` 3/3 279 ms，CGTN 俄语 只剩官方 1 条；候选池 150 条 yang Relay 条目（130 唯一 URL）全部 `placeholder_nosignal`。
  ③ **59 条复核救回**（3/3 55 + 2/3 4）：BBC One 953 ms、CBS News 2 条 57 / 171 ms、Sky News 2nd 314 ms、NHK 30 ms、Bloomberg US 103 ms、France 24 100 ms、CGTN 西语 70 ms、AJE 2nd 196 ms、Arirang 2nd 497 ms；4gtv 中视 / 中视新闻 / 华视 / 华视新闻 / 东森新闻台 / 三立综合台 / 中天新闻台；hrtv 东森电影台 655 ms / 东森洋片台 705 ms / 靖天综合台 / 纬来电影台；3 条 176868 酒店源（中天娱乐台 632 ms、中天亞洲台 2/3 306 ms、纬来电影台 926 ms）；句容党建 / 句容生活 / 新沂生活 / 汶川新闻综合 / 安徽卫视 / 延边卫视 / 南宁影视娱乐 / 怀仁综合 / 长春综合 / 松原新闻综合 / 前郭综合 / 吉林市新闻综合 / 农安新闻综合 等。
  ④ **掉台**：三沙卫视、纬来育乐台（均因 catvod 占位剔除）、康巴卫视（8.134.101.151/kangba 变 placeholder_vod，其余 71 条候选 0 可拉）、卫视中文台（skygo.mn 404，候选 daioncdn segment_fail）、TRT 2（仍缺）。
  ⑤ **上游异动（06:08 CST fetch 的 pushed_at UTC）**：`vbskycn/iptv` 22:07:21Z、`wnhhh/iptv-list` 22:06:19Z（列表头「2027-01-02 06:06:08　频道数 1001　线路数 1140」）、`hujingguang/ChinaIPTV` 22:03:13Z、`kakaxi-1/IPTV` 21:13:17Z、`best-fan/iptv-sources` 20:48:45Z、`tinyproductlab/yimu-m3u-auto` 19:55:46Z、`NotYoungLang/tvbox-live-simple` 19:46:20Z、`will2w/auto-m3u` 19:33:23Z、`fanmingming/live` 18:21:28Z、`dickens0904/crab-tv-live` 18:13:08Z、`kf129378/iptv-playlist` 16:26:37Z、`LiuQ780/m3utv` 15:31:19Z（15,112 条 / 3.54 MB）、`iptv-org/iptv` 14:40:31Z 等；`doulinwan/aptv-live` 12-21 15:31:36Z（404 第 14 日）。
  ⑥ **本轮 `scripts/test_streams.py` 改动**：无。
  ⑦ **抽查三轮**（seed 20261230 / 20261231 / 20270101，跳过央视组与白名单 8 条第 1 路，候选池 402 条）**20/20、19/20、20/20 = 59/60 = 98%**（唯一失败：海峡卫视 `168.sryze.cc` timeout，同台第 2 路 `by4.nty.tv189.cn` 在位）。
- **换源记录（2027-01-01 06:00 早间全量更新轮）**：清缓存全量重测 34,288 个唯一地址（+3 条补入酒店源 = 34,291 结果）→ 首轮可拉 3,967 → r1 5,499 → r2 6,058 → 429 补测 6,084 → 低并发 3 轮复核采纳 26 + 6 条 → **6,116 可拉**（17.8%）→
  重抓 25 仓库 / 79 播放列表（77/79 成功，14.8 MB）→ `--stage build` 重建五组 → **449 条 / 271 频道**（较 12-31 19:00 的 444 / 275：线路 +5、频道 −4；324 条 URL 不变、120 条换掉或删除、125 条新增）。
  ① **掉台**：民视影剧台（hrtv 0/3 timeout、litv 0/3）；其余 10 个「掉台」canon 经 3 轮复核救回（BBC One 952 ms、CBS News 2 条 50 / 179 ms、TRT 2 419 ms、东森幼幼台 1,126 ms、香港C+频道 310 ms、山东教育卫视 437 ms、句容党建 464 ms、句容生活 490 ms、怀仁综合 810 ms、武进生活 877 ms）。
  ② **101 条少线候选中 6 条采纳**：CGTN 俄语 2nd `yang/cn/ur5grq` 534 ms、CGTN 法语 2nd `yang/cn/4n94cf` 533 ms、Sky News 2nd `d39chvnx…cloudfront` 304 ms、TVB娱乐新闻台 2nd `tv.cloudcdn.me/live.ts?channelId=132168` 662 ms、澳视澳门 2nd `live5.tdm.com.mo/ch1/ch1.live/playlist.m3u8` 551 ms（未采纳：0472 cgtne / cgtnf `variant_http_404`、`p14.usnlive.com` 403、`hrtv` 民视综艺 timeout、`php.jdshipin.com` connect_error 等）。
  ③ **3 条 `176868.cloud` 酒店源**：8 轮中 6/8 / 7/8 / 8/8 通过（523 / 487 / 825 ms）→ 补回 entries（不进 `sources.json`），八大第一台、中天娱乐台、纬来电影台 各 2 条（另有 hrtv 一线）。
  ④ **地方台 160 上限轮换**：新增上虞新闻综合、上虞文化影院、上虞新商都、兰溪新闻综合、云和新闻综合、东阳影视生活、汶川新闻综合、古县综合、南宁影视娱乐、嘉峪关综合、张掖新闻综合、延边2、新闻综合；
  挤出 人间卫视、浙江遂昌、嵊泗综合、浙江民生休闲、浙江经视、广西国际、浙江钱江都市、河北农民、清河经济综艺、滦平新闻、兴隆综合、昌黎综合、海宁新闻综合、祁门综合、福州生活、句容影院、平泉综合、睢宁综合、福州少儿、武进生活 (576p) 等（多数旧线 probe 仍通过，非死链）。
  ⑤ **上游异动（06:05 CST fetch 的 pushed_at UTC）**：`hujingguang/ChinaIPTV` 22:07:46Z、`wnhhh/iptv-list` 22:04:13Z（列表头 2027-01-01 06:04:02，934 频道 / 1,031 条）、`CCSH/IPTV` 22:03:09Z、`kakaxi-1/IPTV` 20:50:31Z、`tinyproductlab/yimu-m3u-auto` 19:54:51Z、`NotYoungLang/tvbox-live-simple` 19:47:45Z、`will2w/auto-m3u` 19:40:49Z、`iptv-org/iptv` 18:56:13Z、`fanmingming/live` 18:21:34Z、`kf129378/iptv-playlist` 16:59:31Z、`vbskycn/iptv` 16:10:23Z、`LiuQ780/m3utv` 15:31:16Z（15,180 条 / 3.56 MB）、`cyccdma-jim/cinema-config` 13:54:25Z、`raymondchanzip-cell/IPTV-Auto-Update` 13:12:50Z、`svefnz/IPTVN` 12:33:31Z、`sting2k1/iptv-aggregator` 09:58:42Z、`Titancar98/hk-iptv` 08:50:03Z、`yy-niuma/live-tv` 05:14:22Z、`kimwang1978/collect-txt` 03:58:21Z、`Metruee/IPTV4self` 01:00:08Z 等；`doulinwan/aptv-live` 12-21 15:31:36Z（404 第 12 日）。
  ⑥ **本轮 `scripts/test_streams.py` 改动**：无。
  ⑦ **抽查三轮**（seed 20261230 / 20261231 / 20270101，跳过央视组与白名单 8 条第 1 路，候选池 403 条）**20/20、19/20、19/20 = 58/60 = 97%**（2 条失败均为 hrtv：东森综合台 timeout、公视 http_502）。
- **换源记录（2026-12-31 19:00 晚间检查换源轮）**：442 条逐条重测（强制 IPv4）→ 首轮可拉 337 / 非标端口跳过 37 / 失败 68，低并发（并发 6）复测 2 轮 → 可拉 404 / 非标端口跳过 37 / 失败 1，并发 3 复测 5 轮 → **确认失效 1（金鹰卡通 第 2 路 `http_410` 0/5）**；
  重抓 25 仓库 / 79 播放列表（77/79 成功，14.5 MB）→ 对 57 个 canon（1 死链 + 56 个单次 >1000 ms 首路）收集 713 条候选（70 可拉）+ 仍缺台 52 条候选探活 → 并发 4、4 轮复核 60 条 → 换 8 条、删 1 条、新增 3 条 → **444 条 / 275 频道**。
  ① **删 1 条**：金鹰卡通 第 2 路 `http://phoneal.qing.mgtv.com/nn_live/nn_x64/…` 3 轮 `http_410` + 5 轮复核 0/5（mgtv 令牌 `es=1798674944` 已过期；crab 新 token `id=HNWSZGST` 疑台标不符未采用）→ 删线留台（第 1 路 `shangyan…G_JINYING` 778 ms 在位）。
  ② **换 8 条**：浙江卫视 → `http://ali-m-l.cztv.com/channels/lantian/channel01/1080p.m3u8` 4/4 682 ms（原 1,456 ms）；江苏卫视 第 1 路 → `shangyan…G_JIANGSU-HQ` 4/4 758 ms、第 2 路 → `8.138.7.223/tv/jsws4k.php` 4/4 1,179 ms（两路互换）；CGTN 英语 第 1 路 → `amg00405 rakuten cgtn-i9tar` 4/4 173 ms、第 2 路 → `0472.org/hls/cgtn.m3u8` 4/4 499 ms；CGTN 纪录 → `amg00405 rakuten cgtndocumentary-0ql8j` 4/4 196 ms；TRT World 第 1 路 → 官方 `tv-trtworld.medya.trt.com.tr/master.m3u8` 4/4 689 ms、第 2 路 → `dash2.antik.sk/live/test_trt_world_atktv/playlist.m3u8` 4/4 725 ms。
  ③ **新增 3 条**：TRT 2 `https://tv-trt2.medya.trt.com.tr/master.m3u8` 4/4 1,632 ms（二次复核 245 ms；今晨 403 掉台，晚间救回）；人间卫视 2 条 `http://4gtv.cnlive.club/channel/7ed5b6d3/index.m3u8` 4/4 139 ms + `https://5ddce30eb4b55.streamlock.net/bltvhd/bltv1/playlist.m3u8` 4/4 1,019 ms（今晨被挤出，本轮救回；ffprobe 均为 720p H.264）。
  ④ **Kenji 18:14 第 9 份报告复核（并发 4、4 轮）**：TRT 2 4/4 1,632（二次 245 ms）；凤凰 hrtv 3/3 均 4/4 但比现有第 2 路慢（中文 1,895、资讯 2,637、香港 1,386 ms；现有 `cdn.qd.je` 419/340、`cdn6.cc.cd` 57 ms）未用；CGTN 法语 官方 `francais-liveali` 4/4 776 ms（第 1 路在位）、Relay `qdt4d9` 4/4 169 ms（第 2 路在位）、amagi `cgtn-fr-rakuten` 4/4 308 ms、`145.239.5.177/214` 4/4 613 ms（可用备用）；江苏卫视 4K `jsws4k.php` 4/4 1,179 ms（留第 2 路）；CNBC Asia `freem3u.xyz…vid=9855` 0/4 `http_502` 仍缺；BBC One redge 4/4 935 ms 在位；3 条 `176868.cloud` 酒店源 4/4 721 / 3/4 632 / 3/4 1,056 ms 通过保留；东森洋片台 第 2 路 hrtv 4/4 1,101 ms；中天亚洲台 `tv.cloudcdn.me` 4/4 642 ms（恢复）；农林卫视 0/30、CCTV文化精品 0/13、人间卫视 4/4 139 ms（已救回）。
  ⑤ **上游异动（19:05 CST fetch 的 pushed_at UTC）**：`hujingguang/ChinaIPTV` 11:03:55Z、`wnhhh/iptv-list` 10:40:10Z（列表头「更新时间 2026-12-31 18:39:58　频道数 998　线路数 1,104」）、`vbskycn/iptv` 10:10:16Z、`sting2k1/iptv-aggregator` 09:58:42Z、`kakaxi-1/IPTV` 09:53:17Z、`Titancar98/hk-iptv` 08:50:03Z、`fanmingming/live` 08:23:19Z、`iptv-org/iptv` 07:44:25Z、`tinyproductlab/yimu-m3u-auto` 06:32:38Z 等；`LiuQ780/m3utv` 03:31:15Z（13,241 条 / 3.18 MB，`host.docker.internal` 195、`192.168.x` 1，均被 `_liuq_usable()` 过滤）；`doulinwan/aptv-live` 仍 404（停摆第 11 日）。
  ⑥ **本轮 `scripts/test_streams.py` 改动**：无。
  ⑦ **抽查三轮**（seed 20261229 / 20261230 / 20261231，跳过央视组与白名单 8 条第 1 路，候选池 398 条）**17/20、17/20、19/20 = 53/60 = 88%**（7 条失败全是 `l.cztvcloud.com` 浙江县级台晚高峰 timeout：文成综合、永嘉新闻综合 ×2、庆元综合、余姚综合、开化新闻综合、洞头综合）。
- **换源记录（2026-12-30 19:00 晚间检查换源轮）**：440 条逐条重测（强制 IPv4）→ 首轮可拉 340 / 非标端口跳过 37 / 失败 63，低并发（并发 6）复测 2 轮（累计 3–4 轮、取中位数）→ 可拉 393 / 非标端口跳过 37 / 失败 10，失败线并发 3 复测 5 轮 → **确认失效 9 / 恢复 1（东森洋片台 hrtv 5/5 867 ms）**；
  重抓 25 仓库 / 79 播放列表（77/79 成功，14.7 MB）→ 对 63 个 canon（10 条失败线 + 55 个慢首路）收集 392 条候选（46 可拉）4 轮复测，并独立复核 Kenji 18:14 第 8 份报告 → 换 9 条、删 7 条、新增 2 条 → **435 条 / 268 频道**。
  ① **确认 9 条失效**：三沙卫视 第 2 路 `livessws.hnntv.cn/live/ssws_260111hnntv.m3u8` `http_404` 0/5；安多卫视 第 2 路、嘉峪关综合 双线（`play.kankanlive.com` 0/5 connect_error）、张掖新闻综合 唯一线（`play.kankanlive.com` 同址 0/5）→ **嘉峪关综合、张掖新闻综合 掉台**（无候选）；ViuTV 两条旧线 `cdn.qd.je/163189.php?id=viu`、`cdn5.163189.xyz/163189/viu` 均 0/5 `segment_fail`；中天新闻台 第 2 路 `pull-f5.flive.douyincdn.com/live/ztxw.flv` timeout 0/5；三立新闻台 第 2 路 `hrtv …/5LiJ56uL5paw6Ze7.m3u8` timeout 0/5。
  ② **换 9 条**：ViuTV 第 1 路 → `http://128.14.206.166/pull-f5.flive.douyincdn.com/live/viu.flv` 4/4 162 ms（救回 ViuTV，删旧第 2 路）；中天新闻台 第 2 路 → `http://8.134.101.151/ztxw` 4/4 1,015 ms；延边卫视 → `https://srs.iyb983.cn/video/CYS/index.m3u8` 4/4 275 ms；延边2 → `https://srs.iybtv.cn/video/YBTV21/index.m3u8` 4/4 863 ms；延边-2 → `http://stream5.jlntv.cn/wq/playlist.m3u8` 4/4 1,317 ms；Arirang TV 第 1 路 → `amdlive-ch01…arirang_1ch` 4/4 1,076 ms、第 2 路 → `amdlive-ch02…arirang_3ch` 4/4 1,894 ms；ABC News Live 第 1 路 → `abc-news-dmd-streams-1…/index.m3u8` 4/4 383 ms、第 2 路 → `…/index_5.m3u8` 4/4 331 ms。
  ③ **新增 2 条**：CGTN 法语 第 2 路 `https://amg01314-cgtn-amg01314c2-rakuten-us-1319.playouts.now.amagi.tv/cgtn-fr-rakuten/playlist.m3u8` 4/4 304 ms；TRT 2 `https://tv-trt2.medya.trt.com.tr/master.m3u8` 4/4 1,151 ms（今晨 403 掉台，晚间救回）。
  ④ **Kenji 18:14 第 8 份报告复核（24 条 × 4 轮）**：CGTN 法语 官方 `francais-liveali` 4/4 790 ms（第 1 路在位）、amagi 4/4 304 ms（已补第 2 路）、`http://145.239.5.177/214/index.m3u8` 4/4 617 ms（可用备用）、Relay 新路径 `cn/837wwa` 4/4 426 ms（可用备用）、旧 Relay `ubs9dp` / `gq4yz6` 0/4 `placeholder_nosignal`；
  TRT 2 4/4 1,151 ms（救回）；3 条 `176868.cloud` 酒店源复核 4 轮通过保留（八大第一台 3/4 652 ms（1 次 segment_http_404）、中天娱乐台 4/4 711 ms、纬来电影台 4/4 1,074 ms）；CNBC Asia `freem3u.xyz…vid=9855` 0/4 `http_502` 仍缺；BBC One `r.eu.cdn-redge.media` 4/4 1,007 ms 在位；深圳卫视 2 条（catvod 194 ms、`8.138.7.223` 666 ms）、东方卫视 2 条（catvod 134 ms、bestv 799 ms）、江苏卫视 2 条（902 / 1,403 ms）、浙江各线均 OK，江苏卫视 4K 仍不在成品（地方台 160 上限）；卫视中文台 `startv` 1,627 ms（实为土耳其 Star TV，留观）；东森新闻美洲 vs 东森美洲卫视同流（2015）留观。
  ⑤ **上游异动（19:05 CST fetch 的 pushed_at UTC）**：`iptv-org/iptv` 10:28:21Z、`vbskycn/iptv` 10:09:39Z、`wnhhh/iptv-list` 11:04:44Z（**943 频道 / 1,042 条**，列表头「更新时间 2026-12-30 19:04:33」）、`LiuQ780/m3utv` 03:31:18Z（**14,835 条 / 3.50 MB**；host.docker.internal 195、192.168.x 1，均被 `_liuq_usable()` 过滤）、`kf129378/iptv-playlist` 等；`doulinwan/aptv-live` 仍 404（停摆第 9 日）；`sources.json` 仅 pushed_at / generated_at 变化。
  ⑥ **LiuQ780 外台语种子台扫描**：同昨夜方法看国际频道各 canon 成品前 2 路——均未被污染（CBS News dai + pluto、France 24 English 2 条、Euronews pluto + wurl EN、AJE、BBC News、CGTN 各语种、NHK、DW、Sky News、TRT World 等正常）；`cbsn-*`、`euronews-el/hu/pl/ru`、`F24_ES_/F24_AR_`、`skynewsarabia`、`bloomberght` 仍在池里但未升至前 2 → 未改 CROSS_CONTAM。
  ⑦ **本轮 `scripts/test_streams.py` 改动**：无。
  ⑧ **抽查三轮**（seed 20261229 / 20261230 / 20261231，跳过央视组与白名单 8 条第 1 路，候选池 389 条）**18/20、17/20、18/20 = 53/60 = 88%**（7 条失败全是 `l.cztvcloud.com` 浙江县级台晚高峰 `segment_fail`：平湖民生休闲 ×2、松阳综合 ×2、庆元综合、萧山新闻综合、嵊泗综合）。
- **换源记录（2026-12-29 19:00 晚间检查换源轮）**：445 条逐条重测（强制 IPv4）→ 首轮可拉 318 / 非标端口跳过 37 / 失败 90，低并发（并发 6）复测 2 轮（累计 3–4 轮、取中位数）+ 失败线 5 轮复核 → **可拉 404 / 非标端口跳过 37 / 确认失效 4**；
  重抓 25 仓库 / 79 播放列表（77/79 成功，14.1 MB）→ 对 58 个 canon（4 死链 + 55 慢首路）收集 412 条候选（55 可拉）4 轮复测，并独立复核 Kenji 18:18 第 7 份报告 → `clean_url()` 归一化 `:80` → 换 6 条、删 5 条、新增 1 条 → **441 条 / 267 频道**（线路 −4、频道 −1；434 条 URL 不变）。
  ① **确认 4 条失效**：金鹰卡通 第 2 路 mgtv 旧 token `http_410` 0/5（已换新 token 224 ms）；纬来电影台 第 2 路 hrtv `http_520` 0/5、八大第一台 第 2 路 hrtv `http_520` 0/5（均无候选，删线留台）；CBS News 第 2 路 jmp2 plu `http_429` 1/5（已换 Pluto 522 ms）。首轮 16 条同批 connect_error（CNN International / CNN Headline News / Bloomberg / France 24 / NBC News NOW / ABC News Live / Sky News / TV5Monde / Euronews / CBS News / 176868 八大第一台 等）低并发 5 轮复核 12 条恢复、4 条确认失效。
  ② **换 6 条**：金鹰卡通 第 2 路 → `https://phoneal.qing.mgtv.com/nn_live/nn_x64/Y2RuZXhfaWQ9…/JYKTMPP360.m3u8` 4/4 224 ms；CBS News 第 2 路 → Pluto `6231ec4b…` 4/4 522 ms；浙江少儿 第 1 路 360p 1,180 ms → `http://ali-m-l.cztv.com/channels/lantian/channel008/1080p.m3u8` 4/4 716 ms（1080p）；浙江教科影视 第 1 路 360p 1,181 ms → `https://ali-xwl.cztv.com/live/channel041080Pnew.m3u8` 4/4 720 ms（1080p）；延边-2 第 1 路 `https://srs.iyb983.cn/video/ybtv2/index.m3u8` 3,655 ms → `http://stream5.jlntv.cn/wq/playlist.m3u8` 4/4 1,279 ms；ABC News Live 第 1 路 `abcn-live-04` 2,318 ms → `https://abc-news-dmd-streams-1.akamaized.net/out/v1/701126012d044971b3fa89406a440133/index.m3u8` 4/4 175 ms（720p master）。
  ③ **新增 1 条**：CGTN 法语 第 2 路 `https://amg01314-cgtn-amg01314c2-rakuten-us-1319.playouts.now.amagi.tv/cgtn-fr-rakuten/playlist.m3u8` 4/4 48 ms。
  ④ **删 5 条 / 掉 1 台**：上述 2 条 hrtv；`clean_url()` 归一化 `:80` 去重删 台视新闻 重复线（`38.64.72.148:80/…/4013/playlist.m3u8` 与无端口同流）、东森新闻美洲（`38.64.72.148:80/…/2015/chunklist0.m3u8` 与 东森美洲卫视 同流，该台掉出港澳台）、华视 错标重复线（`38.64.72.148/…/4013/chunklist1.m3u8` 实为 台视新闻 流；华视 保留正确的 4gtv 第 1 路 135 ms，TW台视新闻 仍在）。
  ⑤ **Kenji 18:18 第 7 份报告复核（22 条 × 4 轮）**：CGTN 法语 Relay 新路径 `cn/ubs9dp` 4/4 361 ms（可用未加，amagi 48 ms 更快）、旧 `gq4yz6` 0/4 `placeholder_nosignal`、`145.239.5.177/214` 0/4 http_404、`0472.org/hls/cgtnf.m3u8` 0/4 variant_http_404、amagi rakuten 4/4 48 ms（已补第 2 路）；TRT 2 4/4 1,715 ms（连续 3 日可播，保留）；3 条 `176868.cloud` 酒店源：八大第一台 3/4 中位 826 ms、中天娱乐台 4/4 739 ms、纬来电影台 4/4 1,540 ms（均保留）；CNBC Asia `freem3u.xyz/api/live/play.m3u8?vid=9855` 0/4 仍 502，仍缺；BBC One `redge` 4/4 948 ms 在位；东森新闻美洲 / 东森美洲卫视 `:80` 重复流已用 `clean_url()` 归一化去重。
  ⑥ **上游异动（19:05 CST fetch 的 pushed_at UTC）**：`hujingguang/ChinaIPTV` 11:03:05Z、`wnhhh/iptv-list` 11:05:08Z（550 频道 / 649 条，列表头「更新时间 2026-12-29 19:04:56」；重新列 凤凰中文 `bobohome.ignorelist.com:20247/fengshows?id=2.m3u8`、凤凰资讯 8445、明珠台 `120.234.44.98:18180/TV…0035@HHZT`、翡翠台 `120.234.44.98:18180/TV…0032@HHZT`、TVB Plus、无线新闻台）、`vbskycn/iptv` 10:09:09Z、`iptv-org/iptv` 09:44:40Z、`kakaxi-1/IPTV` 09:18:37Z、`kf129378/iptv-playlist` 09:17:56Z、`Titancar98/hk-iptv` 08:58:51Z、`fanmingming/live` 08:23:42Z、`tinyproductlab/yimu-m3u-auto` 07:15:02Z、`NotYoungLang/tvbox-live-simple` 06:54:33Z、`yy-niuma/live-tv` 06:06:23Z、`will2w/auto-m3u` 06:03:38Z、`sting2k1/iptv-aggregator` 05:17:31Z、`kimwang1978/collect-txt` 05:02:38Z、`LiuQ780/m3utv` 03:31:17Z（`iptv.m3u8` 12,020 条 / 2.92 MB，较今早 12,514 −494；外台语种子台如 `cbsn-*.cbsnstream.cbsnews.com`（CBS 地方台）、euronews 各语种、France 24 ES/AR 仍在 LiuQ780 里，但 top-2 入选名单未受影响）、`Metruee/IPTV4self` 02:54:36Z、`CCSH/IPTV` 02:39:26Z、`raymondchanzip-cell/IPTV-Auto-Update` 01:41:56Z、`cyccdma-jim/cinema-config` 01:29:47Z；较旧：`best-fan/iptv-sources` 12-28 21:06:29Z、`dickens0904/crab-tv-live` 12-28 18:16:37Z、`svefnz/IPTVN` 12-28 13:30:30Z、`losaikit0923-cyber/mylist.m3u` 12-28 01:51:47Z、`doulinwan/aptv-live` 12-21 15:31:36Z（`out/tv.m3u`、`out/tv.txt` 仍 404 沿用 12-21 缓存）、`suxuang/myIPTV` 12-10 01:16:35Z；
  ⑦ **本轮 `scripts/test_streams.py` 改动（1 处）**：`clean_url()` 增加 `^(http://[^/:]+):80(?=/|$)` → 去 http 默认端口 `:80`（`https://…:80` 不动）；
  ⑧ **抽查三轮**（seed 20261229 / 20261230 / 20261231，跳过央视组与白名单 8 条第 1 路，候选池 395 条）**20/20、20/20、20/20 = 60/60 = 100%**。
- **换源记录（2026-12-29 06:00 早间全量轮）**：清缓存全量重测 34,116 个唯一地址（34,113 个来自上游 + 3 个补入）→ 首轮可拉 5,631，两轮瞬时失败复测后 8,315，低并发复核采纳 10 条 → **8,325 可拉（24.4%）**；
  `--stage build` 重建五组分组 → **445 条 / 268 频道**（线路 +11、频道 −1；321 条 URL 不变、113 条换掉或删除、124 条新增）。
  ① **港澳台 126 条 / 86 频道**：补回 5 台——八大第一台（`176868.cloud` 702 ms + hrtv 1,498 ms）、中天娱乐台（`176868.cloud` 725 ms）、纬来电影台（`176868.cloud` 926 ms + hrtv 695 ms）、梅州客家生活（4/4 596 ms）、澳视澳门 第 2 路（4/4 566 ms），中视新闻 第 2 路 617 ms（3/4）补回；新增 3 台——东森新闻美洲（`38.64.72.148:80/…/2015/chunklist0.m3u8`，与东森美洲卫视同流）、香港-NOW新闻台 `cdn.qd.je/163189/now`、HOY IBC (76) `cdn.qd.je/163189.php?id=hoy76`；中天新聞台 并入 中天新闻台（同 URL 去重）；明珠台第 2 路换 `r.jdshipin.com/GeWKr?id=mzt720` 78 ms；TVB Plus 第 2 路换 `cdn3.indevs.in/stream/tvb/tvbp/` 106 ms；
  ② **国际频道 50 条 / 28 频道**：TRT 2 恢复（4/4 371 ms）；CBS News 第 2 路补 `jmp2.uk/plu-6350fdd2…`（Pluto TV CBS News 24/7）；`CROSS_CONTAM` 追加 4 个频道（`aje` 挡 `/AJA` `/AJM`、`bbc_news` 挡 bbc_afghan 等语种子台、`cbs_news` 挡 `lineup.cbsivideo.com` slate 占位、`tv5` 挡 TV5MONDE Chefs / Info 子台与 skygo 蒙古 TV5），修回 BBC News、Al Jazeera English、CBS News 第 2 路、TV5Monde 4 个台的第 1 路错源；CNBC Asia 仍缺；
  ③ **地方台 231 条 / 134 频道**：160 条上限轮换（新增 新沂生活、新沂新闻、中国蓝新闻、南宁都市生活、古县综合、怀仁综合、井研综合 等；挤出 永嘉新闻综合、武义新闻综合、松阳综合、洞头综合、新昌生活、汪清综合、河北农民、津南一套、梨园、泸县新闻综合、任丘综合，旧线 probe 仍通过）；延边卫视 / 江苏卫视 2→1；
  ④ **央视 38 条 / 20 频道**：数量不变，随 LiuQ780 新版重取（CCTV-1~16 第 1 路 `110.241.189.123:808/hls/N`、第 2 路 `120.211.62.180:8000/hls/N`；CCTV-17 第 1 路 `cdn5.163189.xyz/163189/cctv17` 90 ms；CCTV-4K 1,484 / 684 ms、CCTV-8K 638 ms）；
  ⑤ **本轮 `scripts/test_streams.py` 改动（1 处）**：`CROSS_CONTAM` 追加 `aje`（`/AJA` `/AJM` `al_jazeera_arabic`）、`bbc_news`（26 个 bbc 语种子台）、`cbs_news`（`lineup.cbsivideo.com`）、`tv5`（`tv5ch` `tvfm` `skygo.mn/live/disk1/TV5`）；
  ⑥ **上游异动（06:07 CST fetch 的 pushed_at UTC）**：`vbskycn/iptv` 22:06:55Z、`hujingguang/ChinaIPTV` 22:04:41Z、`wnhhh/iptv-list` 21:35:06Z（625 条 / 515 频道，列表头「更新时间 2026-12-29 05:34:56」；不再列 凤凰资讯，明珠台 `183.62.8.58:50085/…0018_1`、翡翠台 `183.62.8.58:50085/…0017_1` 回到 50085）、`sting2k1/iptv-aggregator` 21:48:50Z（注册表只列 `IPTV_Nodes/CCSH.m3u` 1 个文件）、`kakaxi-1/IPTV` 21:11:46Z、`best-fan/iptv-sources` 21:06:29Z、`fanmingming/live` 18:22:26Z、`dickens0904/crab-tv-live` 18:16:37Z、`kf129378/iptv-playlist` 17:14:57Z、`cyccdma-jim/cinema-config` 15:33:12Z、`svefnz/IPTVN` 13:30:30Z、`CCSH/IPTV` 12:58:05Z、`iptv-org/iptv` 12:14:40Z、`Titancar98/hk-iptv` 09:04:48Z、`tinyproductlab/yimu-m3u-auto` 06:45:41Z、`NotYoungLang/tvbox-live-simple` 05:55:11Z、`raymondchanzip-cell/IPTV-Auto-Update` 05:50:23Z、`yy-niuma/live-tv` 04:59:53Z、`will2w/auto-m3u` 04:54:25Z、`kimwang1978/collect-txt` 03:25:56Z、`losaikit0923-cyber/mylist.m3u` 01:51:47Z、`LiuQ780/m3utv` 15:31:16Z（`iptv.m3u8` **12,514 条 / 3.03 MB**，大量新增外台条目，央视条目换到 110.241.189.123 / 120.211.62.180 两段；昨 12,631）；`Metruee/IPTV4self` 12-27 23:40:47Z；`doulinwan/aptv-live` 仍 404（最后 push 12-21 15:31:36Z，停摆 8 日）；
  ⑦ **抽查三轮**（seed 20261229 / 20261230 / 20261231，跳过央视组与白名单 8 条第 1 路，候选池 399 条）**19/20、20/20、20/20 = 59/60 = 98%**（唯一失败：中天新闻台 `pull-f5…ztxw.flv` 抽中 timeout，该线今晨 probe 182 ms 通过、非本轮新换入线）。
- **换源记录（2026-12-28 19:00 晚间检查换源轮）**：433 条逐条重测（强制 IPv4）→ 首轮可拉 320 / 非标端口跳过 37 / 失败 76，低并发（并发 8）复测 2 轮（累计 3–4 轮、取中位数）→ **可拉 395 / 非标端口跳过 37 / 确认失效 1**；
  重抓 25 仓库 / 79 播放列表（77/79 成功，14.3 MB）→ 对 88 个 canon（1 死链 + 87 慢首路）收集 793 条候选（109 可拉）4 轮复测，并独立复核 Kenji 18:11 第 6 份报告 → 换 8 条、删 1 条、新增 2 条 → **434 条 / 269 频道**（线路 +1、频道持平；424 条 URL 不变）。
  ① **确认 1 条死链**：地方台 海绵宝宝 `https://live.metshop.top/douyu/3949681` 6 轮 0/6 `too_few_bytes`（上游同 URL 无其他候选，该台掉出地方台）。
  ② **换 8 条**：浙江卫视 第 1 路 `https://ali-xwl.cztv.com/live/channel011080Plxw.m3u8` 1,110 ms → http 同址 104 ms；浙江国际 第 1 路 `https://ali-xwl.cztv.com/live/channel101080Plxw.m3u8` 1,589 ms → `http://ali-m-l.cztv.com/channels/lantian/channel010/1080p.m3u8` 689 ms；安多卫视 第 1 路 `play.kankanlive.com` 2,541 ms → `http://8.134.101.151/anduo` 1,095 ms；延边-2 第 1 路 `https://srs.iyb983.cn/video/ybtv2/index.m3u8` 5,365 ms → `http://stream5.jlntv.cn/wq/playlist.m3u8` 1,231 ms；明珠台 第 2 路 `https://10.fast.hidns.vip/163189/mzt/` 1,515 ms → `http://cdn5.163189.xyz/163189/mzt` 98 ms；CGTN 第 1 路 `english-livebkali.cgtn.com/live/encgtn.m3u8` 1,307 ms → `https://amg00405-rakutentv-cgtn-rakuten-i9tar.amagi.tv/master.m3u8` 40 ms；CNN International 第 1 路 `ds2c…cloudfront…/0.m3u8` 1,600 ms → 同路径 `…/1.m3u8` 499 ms；Bloomberg TV 第 1 路 `liveprodusphoenixeast.akamaized.net` 1,347 ms → `https://www.bloomberg.com/media-manifest/streams/us.m3u8` 185 ms。
  ③ **新增 2 条**：国际频道 **TRT 2** `https://tv-trt2.medya.trt.com.tr/master.m3u8`（3/3 中位 1,307 ms；720p H.264，792 KB / 14,400 段 EVENT 列表，首分片过期、回退末尾分片 200 可拉）；CGTN 法语 第 2 路 `https://amg01314-cgtn-amg01314c2-rakuten-us-1319.playouts.now.amagi.tv/cgtn-fr-rakuten/playlist.m3u8` 58 ms。
  ④ **删 1 条**：海绵宝宝。
  ⑤ **Kenji 18:11 第 6 份报告复核（25 条 × 3 轮 + ffprobe）**：**CGTN 法语** 4 条候选里 `amagi rakuten` 3/3 58 ms（已补第 2 路）、`145.239.5.177/214` 3/3 618 ms（可用未采用）、Relay `gq4yz6` 3/3 593 ms（`ek3za5` 0/3 `placeholder_nosignal`）；**TRT 2** 3/3 通过（已新增）；**江苏卫视 4K** `8.138.7.223/tv/jsws4k.php` 3/3 1,043 ms（成品无「江苏卫视4K」独立频道，未新增）；**NTD English** `amagi` 3/3 276 ms、`ntda` 3/3 80 ms（能通，canon 未入表、成品原无此台，未新增）；**明珠台新线** `cdn5.163189.xyz/163189/mzt` 3/3 98 ms（已换第 2 路）；**TVB Pearl hrtv** `hrtv.118138.xyz/hr/5piO54-g5Y-w.m3u8` 3/3 943 ms（可用，未加）；**Relay 新路径** `hk/62gx6f`（凤凰中文）/`96fd9q`（凤凰资讯）/`df6gmr`（凤凰香港）/`zmcz36`（Now）/`nmagjx`（明珠）/`czhe6x`（翡翠）全部 0/3 `placeholder_nosignal`，`cn/bqzf84`（CGTN 英语）1/3 不稳定，均未采用；**CNBC Asia** `freem3u.xyz?vid=9855` 0/3 仍 502，仍缺；`now_163189` 3/3 79 ms（已在线）；CBS News 候选 `lineup.cbsivideo.com` 实为 slate 占位线（`/h/slate/`，320x180 分片 376 B），未采用；
  ⑥ **上游异动（19:12 CST fetch 的 pushed_at UTC）**：`hujingguang/ChinaIPTV` 11:07:56Z、`wnhhh/iptv-list` 11:05:14Z（943 条，新列 凤凰资讯 `120.198.95.220:9901/…1037_1`、明珠台 `120.234.44.98:18180/…0035@HHZT`、翡翠台 `pull-f5.flive.douyincdn.com/live/jade.flv`，仍不列 凤凰中文）、`sting2k1/iptv-aggregator` 10:37:25Z（`IPTV_Nodes/aceracom_iptv.m3u` 404，与报告一致）、`kakaxi-1/IPTV` 10:26:18Z、`vbskycn/iptv` 10:08:19Z、`Titancar98/hk-iptv` 09:04:48Z、`fanmingming/live` 08:25:04Z、`tinyproductlab/yimu-m3u-auto` 06:45:41Z、`NotYoungLang/tvbox-live-simple` 05:55:11Z、`raymondchanzip-cell/IPTV-Auto-Update` 05:50:23Z、`iptv-org/iptv` 05:02:38Z、`yy-niuma/live-tv` 04:59:53Z、`will2w/auto-m3u` 04:54:25Z、`cyccdma-jim/cinema-config` 04:44:47Z、`LiuQ780/m3utv` 03:31:15Z（`iptv.m3u8` 12,631 条，较 06:00 的 3,935 条 +8,696）、`kimwang1978/collect-txt` 03:25:56Z、`CCSH/IPTV` 02:17:16Z、`losaikit0923-cyber/mylist.m3u` 01:51:47Z、`Metruee/IPTV4self` 12-27 23:40:47Z、`dickens0904/crab-tv-live` 12-27 18:12:46Z、`svefnz/IPTVN` 12-27 11:18:11Z；较旧：`best-fan/iptv-sources` 12-26 21:02:42Z、`kf129378/iptv-playlist` 12-26 18:44:01Z、`doulinwan/aptv-live` 12-21 15:31:36Z（`out/tv.m3u`、`out/tv.txt` 仍 404 沿用 12-21 缓存）、`suxuang/myIPTV` 12-10 01:16:35Z；
  ⑦ **本轮 `scripts/test_streams.py` 改动（3 处）**：`_alias` 加 `trt2 / trt 2` → `trt2`「TRT 2」并纳入 `INTL_BRANDS`；`probe()` 媒体列表首分片非 200 时改用 `_last_segment()` 再试一次；新增 `_get_all()` 在播放列表被单次 read 截断时完整读取；
  ⑧ **抽查三轮**（seed 20261228 / 20261229 / 20261230，跳过央视组与白名单 8 条第 1 路，候选池 388 条）**20/20、19/20、19/20 = 58/60 = 97%**（失败 2 条：seed 20261229 抽中 翡翠台第 2 路 `183.62.8.58:50085/0017_1` 为 unsupported_port 非标端口、seed 20261230 抽中 中视新闻 `8.134.101.151/ctvnews` placeholder_vod 抖动——均为已知留观 / 不可测线，非本轮新换入线）。
- **换源记录（2026-12-28 06:00 早间全量轮）**：清缓存全量重测 25,899 个唯一地址（25,896 个来自上游 + 3 个补入）→ 首轮可拉 2,762，两轮瞬时失败重试后 4,297，低并发复测 33 条救回并存回 → **4,309 可拉（16.6%）**；
  `--stage build` 重建五组分组 → **433 条 / 269 频道**（线路 −3、频道 +5；309 条 URL 不变、127 条换掉或删除、124 条新增）。
  ① **港澳台 117 条 / 84 频道**：补回 / 救回 8 台（TVB经典台 `https://cdn3.indevs.in/stream/live/tvbc/` 3/3 138 ms；八大第一台 6/8、中天娱乐台 7/8、纬来电影台 3/3 的 `176868.cloud` 酒店源；Now新聞台 `cdn5.163189.xyz/163189/now` 3/3 22 ms、RTHK普通话台 3/3 229 ms、香港C+频道 3/3 346 ms、梅州客家生活 3/3 593 ms、卫视中文台 3/3 196 ms），新增 中天新聞台、好消息二台，无掉台；
  ② **国际频道 46 条 / 27 频道**：BBC One 救回（3/3 656 ms）、TRT World 救回（3/3 564 ms + 第 2 路 `av.hellasnet.tv/rst/trt/main_stream.m3u8` 637 ms），CGTN 法语 / CBS News / NBC News NOW 各 2→1；CNBC Asia 仍缺；
  ③ **地方台 232 条 / 138 频道**：160 条上限轮换进出（新增 嵊州综合、嘉兴新闻综合、上虞1新闻综合 (720p)、新昌休闲影视 (1080p)、南京教科、南京新闻综合、南宁影视娱乐、名山综合、太谷新闻综合、广西国际、梨园、海绵宝宝、福州 FZTV 三台、苏州4k、韩国EBS少儿 等；挤出 浙江休闲台、浙江公共新闻、浙江教育、浙江数码时代、浙江留学、浙江经济生活、浙江经视、浙江遂昌、浙江钱江都市、浙江钱江频道、中国蓝新闻、古县综合、清河经济综艺、白银综合 等，旧线 probe 仍通过）；
  ④ **央视 38 条 / 20 频道**：数量不变，随 LiuQ780 新版重取（CCTV-17 第 1 路换 `cdn5.163189.xyz/163189/cctv17` 30 ms，CCTV-4K 1,116 / 961 ms、CCTV-8K 667 ms）；
  ⑤ **本轮 `scripts/test_streams.py` 改动（2 处）**：`_alias` 加 `tvb经典台 / tvb千禧经典 / 千禧经典台` → `tvb_classic`「TVB经典台」并把 `tvb_classic` 加入 `HK_TW_KEEP`（今晨 src 里 indevs tvbc 那条叫「TVB千禧经典」，没别名被 `_keep` 滤掉）；`clean_url()` 清掉 URL 末尾字面转义符 `\r\n`（`?zzhed\r\n` 两条不再带脏后缀）；
  ⑥ **上游异动（06:11 CST fetch 的 pushed_at UTC）**：`hujingguang/ChinaIPTV` 22:07:47Z、`vbskycn/iptv` 22:07:07Z、`wnhhh/iptv-list` 22:05:39Z（1,088 条；香港组列 HOY77/78、TVB Plus、ViuTV、ViuTVsix、凤凰香港、无线新闻台、明珠台、翡翠台，仍不列 凤凰中文 / 凤凰资讯）、`raymondchanzip-cell/IPTV-Auto-Update` 22:01:39Z、`cyccdma-jim/cinema-config` 21:54:05Z、`iptv-org/iptv` 21:50:29Z、`CCSH/IPTV` 20:53:25Z、`fanmingming/live` 18:20:32Z、`kakaxi-1/IPTV` 18:46:19Z、`dickens0904/crab-tv-live` 18:12:46Z、`will2w/auto-m3u` 17:58:47Z、`NotYoungLang/tvbox-live-simple` 18:00:43Z、`LiuQ780/m3utv` 15:31:50Z、`sting2k1/iptv-aggregator` 13:54:11Z、`tinyproductlab/yimu-m3u-auto` 13:26:41Z、`svefnz/IPTVN` 11:18:11Z、`kimwang1978/collect-txt` 11:10:26Z、`Titancar98/hk-iptv` 07:59:53Z、`yy-niuma/live-tv` 04:35:02Z、`Metruee/IPTV4self` 12-26 23:32:08Z；较旧：`best-fan/iptv-sources` 12-26 21:02:42Z、`kf129378/iptv-playlist` 12-26 18:44:01Z、`doulinwan/aptv-live` 12-21 15:31:36Z、`losaikit0923-cyber/mylist.m3u` 12-25 15:25:39Z、`suxuang/myIPTV` 12-10 01:16:35Z；
  ⑦ **抽查三轮**（seed 20261228 / 20261229 / 20261230，跳过央视组与白名单 8 条第 1 路，候选池 387 条）**20/20、20/20、20/20 = 60/60 = 100%**（抽中 中天娱乐台 176868.cloud、TRT World `main_stream` 均通过）。
- **换源记录（2026-12-27 19:00 晚间检查换源轮）**：436 条逐条重测（强制 IPv4）→ 首轮可拉 333 / 非标端口跳过 37 / 失败 66，低并发（并发 8）复测 3 轮（累计 4 轮、取中位数）→ **可拉 390 / 非标端口跳过 37 / 确认失效 9**；
  重抓 25 仓库 / 79 播放列表（77/79 成功，12.2 MB）→ 对 58 个 canon 收集 531 条候选（41 可拉）3 轮复测，并独立复核 Kenji 18:16 报告 → 换 12 条、删 5 条、新增 5 条 → **436 条 / 264 频道**（线路持平、频道 +1；421 条 URL 不变）。
  ① **确认 9 条死链**：海峡卫视第 2 路 `cdn.qd.je/163189.php?id=hxws2` variant_fail；金鹰卡通第 2 路 mgtv 旧 token 410（新 token `phoneal` 复核 3/3 158 ms 后迅速 403，放弃换源改删，第 1 路 `shangyan G_JINYING` 795 ms 在位）；上虞新商都 重复线 URL 带字面 `\r\n`（`?zzhed\r\n`，0/4 segment_fail）；余姚新闻综合 `SXyuyao1/720p.m3u8`（无 token，0/4）与云和新闻综合 `SXyunhe1/720p.m3u8`（无 token，0/4）两条重复线；中天新闻台第 2 路 `douyincdn ztxw.flv` 404；纬来电影台 / 中天娱乐台 / 靖天电影台 的 `hrtv.118138.xyz` 520/timeout（与 Kenji 报告一致：hrtv 今日整站 520）。
  ② **换 12 条**：江苏卫视 快慢线对调（第 1 路 https `shangyan G_JIANGSU-HQ` 1,975 ms ↔ http 同址 731 ms）；安多卫视第 1 路 `play.kankanlive.com` 2,478 ms → `http://8.134.101.151/anduo` 743 ms（VLC 302 真流，个别轮 placeholder_vod 抖动）；海峡卫视第 2 路 → `https://10.fast.hidns.vip/163189/hxws/` 95 ms；中天新闻台第 2 路 → `http://8.134.101.151/ztxw` 536 ms；纬来电影台 → `http://176868.cloud/167a…/index.m3u8` 1,055 ms（kf129378 `bulem59` 酒店源）；中天娱乐台 → `http://176868.cloud/a6a0…/index.m3u8` 715 ms；TVB经典台 → `https://cdn3.indevs.in/stream/live/tvbc/` 106 ms（千禧经典台，原 hrtv 4,068 ms 2/4）；ViuTV 第 2 路 `viu6.flv` → `viu.flv` 160 ms（原错指 ViuTVsix，串台修复）；ABC News Live 第 1/2 路 → `abcn-live-08` 81 ms / `abcn-live-01` 138 ms（原 1,682 ms / 1/4 3,265 ms）；TRT World 第 1 路 `av.hellasnet.tv` 1,703 ms → `https://dash2.antik.sk/live/test_trt_world_atktv/playlist.m3u8` 722 ms。
  ③ **新增 5 条**：**八大第一台 补回** `http://176868.cloud/30ba…/index.m3u8`（kf129378 `bulem59` 3/3 685–756 ms，今晨掉台）；凤凰中文第 3 路 `https://cdn3.indevs.in/stream/live/fhzw/` 97 ms；明珠台第 3 路 `https://cdn3.indevs.in/stream/tvb/mzt/` 81 ms；TVB Plus 第 3 路 `https://cdn3.indevs.in/stream/tvb/tvbp/` 162 ms；CGTN 法语第 2 路 `amagi cgtn-fr rakuten` 42 ms。
  ④ **删 5 条**：上虞新商都残 URL 重复线；余姚新闻综合 / 云和新闻综合无 token 重复线；金鹰卡通第 2 路 410；靖天电影台 hrtv 死备线。
  ⑤ **Kenji 18:16 报告复核（3–4 轮实测）**：**江苏卫视 4K** `8.138.7.223/tv/jsws4k.php` 3/3 1,533 ms（仍走 litchi HLS；比现 shangyan 慢，未采用，成品无「江苏卫视4K」独立频道）；**NTD English amagi 新 URL** 3/3 284 ms（`ntda` 3/3 82 ms、LiuQ780 rakuten 3/3 480 ms），但 canon 未入表、成品原无此台，未新增；**凤凰 indevs `fhzw`** 3/3 87 ms（已加为第 3 路）；**明珠 indevs `mzt`** 3/3 81 ms、**TVB Plus indevs `tvbp`** 3/3 90 ms（已加备用路）；**CGTN 法语** `amagi rakuten` 3/3 61 ms（已补第 2 路）、`145.239.5.177/214` 3/3 595 ms（可用未采用）；**CNBC Asia** `freem3u.xyz?vid=9855` 0/3 仍 502，仍缺；**TRT 2** 无源（仍 403）；**Relay 新路径**（Now `855yf5`、明珠 `fy78e8`、翡翠 `cm462p`、CGTN 法语 `ek3za5` / `kf3bsr`）全部 0/3（`iptv.yang-1989.xyz` 中继今日整体不通，未采用）；**农林卫视 / CCTV文化精品** 候选（各 10–11 条）0/3 全败，仍缺；**东森综合台**仅 hrtv 1/3 不稳定，未补；**八大第一台 / 纬来电影台 / 中天娱乐台** 由 kf129378 新文件 `bulem59` 的 176868.cloud 源救回（见上）；**kf129378 根目录新 4 个 M3U 抽样**：`bulem59` 6 条抽 5 通（约 1 s）、`BlueMountainHotel2`（5700.de5.net）0/10、`hatvm3u`（58.99.33.2）0/5、`18+` 为酒店成人/购物频道；`bulem59` 多数名字带 4 位频道号（如 八大第一HD1043）会被 `_keep` 过滤、未整库接入 `sources.json`，留作后续建议；
  ⑥ **上游异动（19:08 CST fetch 的 pushed_at UTC）**：`hujingguang/ChinaIPTV` 11:07:49Z、`CCSH/IPTV` 11:05:28Z、`wnhhh/iptv-list` 10:41:53Z（1,641 条，较 06:08 版 +531 条：新增 714 条「境外其他」/152「美国」等国际频道与 `jsmov2.a.yximgs.com/bs3/video-hls` 点播条目；香港组只列 凤凰香港 / 无线新闻 / 明珠 / 翡翠 / TVB Plus / ViuTV / ViuTVsix / HOY，不再列 凤凰中文 / 凤凰资讯）、`vbskycn/iptv` 10:07:48Z、`kakaxi-1/IPTV` 09:29:23Z、`fanmingming/live` 08:21:25Z、`Titancar98/hk-iptv` 07:59:53Z、`tinyproductlab/yimu-m3u-auto` 05:51:48Z、`NotYoungLang/tvbox-live-simple` 05:42:13Z、`raymondchanzip-cell/IPTV-Auto-Update` 05:19:49Z、`yy-niuma/live-tv` 04:35:02Z、`will2w/auto-m3u` 04:23:31Z、`cyccdma-jim/cinema-config` 04:16:00Z、`LiuQ780/m3utv` 03:31:14Z（3,935 条，−3）、`sting2k1/iptv-aggregator` 03:26:56Z、`kimwang1978/collect-txt` 02:57:10Z、`iptv-org/iptv` 01:22:05Z、`Metruee/IPTV4self` 12-26 23:32:08Z；较旧：`best-fan/iptv-sources` 12-26 21:02:42Z、`kf129378/iptv-playlist` 12-26 18:44:01Z、`dickens0904/crab-tv-live` 12-26 18:23:06Z、`svefnz/IPTVN` 12-26 11:09:26Z、`losaikit0923-cyber/mylist.m3u` 12-25 15:25:39Z、`doulinwan/aptv-live` 12-21 15:31:36Z（`out/tv.m3u`、`out/tv.txt` 仍 404 沿用 12-21 缓存）、`suxuang/myIPTV` 12-10 01:16:35Z；
  ⑦ **本轮 `scripts/test_streams.py` 改动（2 处）**：`_alias` viutv6 加 `viutvsix`（修 ViuTV 第 2 路串台到 ViuTVsix 的根因）；`VOD_RELAY` 与 `_placeholder_reason` 的 `kwimgs.com/bs3/video-hls` 扩为 `/bs3/video-hls`（同族 yximgs 22 条一并拦）；
  ⑧ **抽查三轮**（seed 20261227 / 20261228 / 20261229，跳过央视组与白名单 8 条第 1 路，候选池 391 条）**19/20、17/20、18/20 = 54/60 = 90%**（失败 6 条：cztvcloud 4 条晚高峰 segment_fail（余姚姚江文化、庆元综合、永嘉新闻综合）、古县综合 timeout、翡翠台第 2 路 `218.13.139.26:9901` 抽中为 unsupported_port 非标端口——均为已知留观 / 不可测线，非本轮新换入线；新换入的 纬来电影台 `176868.cloud` 抽中通过）。
- **换源记录（2026-12-27 06:00 早间全量轮）**：清缓存全量重测 28,964 个唯一地址 → 首轮可拉 3,323，两轮瞬时失败重试后 4,745，低并发复测 352 条救回 74 → 4,819，拦掉 1 条快手录播线 → **4,818 可拉（16.6%）**；
  `--stage build` 重建五组分组 → **436 条 / 263 频道**（线路 +1、频道 −1；307 条 URL 不变、128 条换掉或删除、129 条新增）。
  ① **回归 3 台**：康巴卫视 `http://8.134.101.151/kangba` 435 ms（昨夜删掉快手占位线后掉台）、TVB经典台 `hrtv …VFZC57uP5YW45Y-w` 686 ms（昨晚 variant_fail 掉台）、民视无线台第 1 路换 `4gtv.cnlive.club/n7222a63c`（`tucableip` 462 ms 退作第 2 路）；
  ② **掉 3 台**：东森综合台、八大第一台（`hrtv` 502/timeout 无替代）、东森新闻美洲（与东森美洲卫视同 URL `38.64.72.148:80/hls/modn/list/2015/chunklist0.m3u8` 被去重）；地方台 160 条上限挤出 缙云新闻综合、缙云综合、祁门综合（旧线 probe 仍通过）；`新昌休闲影视 (1080p)`（https 版 connect_error，同流 http 版「新昌生活」在位）；CCTV文化精品、农林卫视、CNBC Asia 仍缺；
  ③ **央视 38 条 / 20 频道**：随 LiuQ780 12-27 03:00 CST 更新重取（第 1 路 `221.221.137.78:8000/tsfile/live/000N_1` 或 `110.241.189.123:808/hls/N`，第 2 路 `122.141.60.94:8888` 或 `110.241.189.123:808`），CCTV-4 只 1 条；CCTV-17 第 2 路换 `piccpndali…/cctv17_2` 716 ms（第 1 路 http shangyan 393 ms）；
  ④ **港澳台 117 条 / 81 频道**：`4gtv.cnlive.club` 全线低并发复测通过（民视第一台 51 ms、民视台湾台 41 ms、东森新闻台 / 华视 / 中视 / 中天新闻台 / TVBS 新闻台 等 41–100 ms 领跑第 1 路）；香港卫视第 1 路换 `piccpndali…/xianggangweishi_2` 788 ms；TVB经典台回归；
  ⑤ **国际频道 47 条 / 27 频道**：CGTN 法语 2→1（rakuten 源已不在今日条目）、France 24 English 第 1 路回 `live.france24.com/2037218` 57 ms（PBS 源 connect_error）、NHK World-Japan 第 2 路 `cdn.pishow.tv`、DW English / ABC News Live / Arirang TV / TRT World 换线；BBC One 1,295 ms、BBC News 1,007 ms、Bloomberg TV 1,004 ms 仍在位；CNBC Asia 仍缺（`freem3u.xyz?vid=9855` 502）；TRT 2 不在成品；
  ⑥ **本轮 `scripts/test_streams.py` 改动（1 处，已随提交同步）**：`VOD_RELAY` 与 `_placeholder_reason()` 加 `kwimgs.com/bs3/video-hls` → `placeholder_vod`（快手点播 CDN 录播；今日首轮 build 把 `txmov2.a.kwimgs.com/bs3/video-hls/5199687338554291078_hlsb.m3u8` 选成湖南卫视第 2 路，核对为 2,096 段 / 约 3.5 小时 / `#EXT-X-ENDLIST` 的录播视频，不是直播）；单条重测判假后重 build，湖南卫视第 2 路回到芒果 `hlsal-ldvt.qing.mgtv.com/…/HNWSZGST.m3u8` 663 ms；
  ⑦ **抽查三轮**（seed 20261227 / 20261228 / 20261229，跳过央视组与白名单 8 条第 1 路，候选池 390 条）**19/20、20/20、20/20 = 59/60 = 98%**（唯一失败：新昌新闻综合第 2 路 `42483.hlsplay.aodianyun.com/...` timeout，第 1 路 `l.cztvcloud.com` 在位）。
- **换源记录（2026-12-26 19:00 晚间检查换源轮）**：445 条逐条重测（强制 IPv4）→ 首轮可拉 344 / 非标端口跳过 36 / 失败 65，低并发（并发 6）复测 3 轮（累计 4 轮、取中位数）→ **可拉 405 / 非标端口跳过 36 / 确认失效 4**；
  逐条核对落地页再查出 **11 条假活占位**（probe 原来只看 200 就当活）→ 删 11 条、换 12 条、新增 1 条 → **435 条 / 264 频道**（线路 −10、频道 −4；423 条 URL 不变）。
  ① **确认 4 条死链（1 条换流、3 条删除）→ TVB经典台 掉台**：TVB经典台唯一线 `hrtv 118138` 4/4 variant_fail、无候选；金鹰卡通第 2 路 mgtv 旧 token 410（已换新流见下）；Now新聞台第 2 路 `cdn.qd.je/163189.php?id=now` 4/4 segment_http_404（第 1 路 `cdn5.163189.xyz/163189/now` 仍在；nowtelly 候选属 NOW USA/Spanish/Arabic 非同一台，不采用）；ViuTVsix 重复线 `70.39.201.210/gatt/?id=gat::viutv6` 404（`cdn.qd.je/163189.php?id=viu6` 仍在）；
  ② **查出 11 条假活占位（3 条换真流、8 条删除）→ CCTV文化精品、康巴卫视、农林卫视 掉台**：`206.187.210.30/sf/yt.php?l=0/1&type=play&id=...` 全部 302 到同一条快手 12 秒点播样片 `djvod.ndcimgs.com/upic/...`（ffprobe 12.17 s）→ CCTV-8K 第 2 路、安多卫视第 2 路、康巴卫视 2 条、农林卫视 2 条判 `placeholder_vod` 删除（安多卫视第 1 路 `8.134.101.151/anduo` 仍在；康巴卫视仅剩 `8.134.101.151/kangba` 但上游 `G_KANGBA` 空列表 no_segment、农林卫视 `G_NONGLIN` 空列表，均无可用替代）；`live.264788.xyz`（CCTV文化精品、金鹰卡通第 1 路）整站 302 到 `static.tv.darwinchow.com/status/error_account_pirated.mp4`（任何 UA、报错片）判 `placeholder_pirated` 删除，CCTV文化精品 12 条候选全失败掉台；`https://my5353.com/dsxw`（东森新闻台第 2 路）302 到 GitHub raw `new.mp4`（ffprobe 30.17 s 循环片）判 `placeholder_vod` 删除，第 1 路 `4gtv.cnlive.club` 136 ms 仍在；
  ③ **换 12 条**：天津卫视 快慢线对调（第 1 路 `newcntv.qcloudcdn.com` 4 轮 2,839 ms ↔ https `shangyan G_TIANJIN-HQ` 3/3 1,057 ms；原 http 第 2 路 639 ms 仍在）；兵团五师双河第 1 路 `?zxinjd` 2,743 ms → `?fbl=` 3/3 725 ms；ViuTV 第 1 路 `cdn.qd.je` 1,368 ms → 抖音CDN `viu.flv` 3/3 162 ms；民视第一台 `hami 1535` 2,017 ms → `4gtv.cnlive.club/nc56ba28` 3/3 138 ms；民视台湾台 `hami 1579` 1,736 ms → `4gtv.cnlive.club/nce5d867` 3/3 177 ms；France 24 English 第 1 路 `F24_FR_HI_HLS`（错标法语源，1,139 ms）→ `france24.lls.pbs.org` 3/3 46 ms（英文）；ABC News Live 第 1 路 `abcn-live-05` 1,148 ms → `jmp2.uk/plu-6508be683a0d700008c534e4.m3u8`（Pluto）3/3 316 ms；湖南卫视第 2 路 `8.138.7.223/tv/api.php?id=hnws4k`（→add.mp4 占位，播放器 UA 空 Location）→ 芒果 `hlsal-ldvt.qing.mgtv.com/.../HNWSZGST.m3u8` 3/3 957 ms；海峡卫视第 1 路 `migu3.php?id=hxws`（→aad.mp4 占位）→ `http://cdn5.163189.xyz/163189/hxws` 3/3 约 64 ms；金鹰卡通第 1 路 `live.264788.xyz` → `https://phoneal.qing.mgtv.com/.../JYKTMPP360.m3u8` 3/3 335 ms、第 2 路 → `shangyan G_JINYING` 3/3 521 ms；
  ④ **新增 1 条**：CGTN 法语第 2 路 `https://amg01314-cgtn-amg01314c2-rakuten-us-1319.playouts.now.amagi.tv/cgtn-fr-rakuten/playlist.m3u8`（Kenji 18:18 候选，3/3 53 ms，1080p；第 1 路官方 `francais-liveali` 3/3 873 ms 仍在）；
  ⑤ **Kenji 18:18 报告复核**：CGTN 法语 `145.239.5.177/214` 3/3 603 ms 可用未采用（取更快的 rakuten）；`iptv.yang-1989.xyz/cn/kf3bsr` 3/3 877 ms 但 302 到 `francais-liveali` 同 playlist（中继非独立线，且属占位高发域名）未采用；`0472.org/hls/cgtnf.m3u8` 404、`vbskycn`/`wnhhh` 标 CGTN法语 实为西语未采用；**江苏卫视 `8.138.7.223/tv/jsws4k.php` 今日实测仍 302 到 `litchi-play-encrypted.jstv.com/4klive/jsws4kpro.m3u8`（真 HLS、未加密、4/4 可拉，不是报告说的 MP4）**，但 2,282 ms 偏慢、无更快候选留观；**CNBC Asia 仍缺**（`freem3u.xyz/api/live/play.m3u8?vid=9855` 0/3 502，43 条 CNBC 标签无 Asia，不用 World/Europe 顶替）；TRT 2 不在成品；`LiuQ780` 仍 4,116→3,982 条、`host.docker.internal` 195 处已过滤；`doulinwan/aptv-live` 仍 404 沿用 12-21 缓存（已 6 日）；
  ⑥ **本轮 `scripts/test_streams.py` 改动（3 处，已随提交同步）**：`PLACEHOLDER_HINTS` 与 probe 重定向检查加 `error_account_pirated` / `darwinchow.com/status/` → `placeholder_pirated`；直链分支加「原始 URL 非 .mp4 但 final 是 .mp4」→ `placeholder_vod`（除非同主机且 `_player_redirect_ok()` 用 VLC UA 复核 302 到非 .mp4 真流——保住 `8.134.101.151` `aad.mp4` 与 `8.138.7.223/tv/gd.php`、`bj.php` 的 `add.mp4` 防盗链线）；实测 `8.138.7.223/tv/api.php?id=hnws4k`、`migu3.php?id=hxws`、`206.187.210.30`、`my5353.com/dsxw`、`live.264788.xyz` 均被判假，`8.134.101.151/cctv4k`、`8.138.7.223/tv/gd.php`、`bj.php` 仍 ok；
  ⑦ **留观未换**：121 条中位 >1000 ms（江苏卫视 2,282 ms、天津 qcloud 2,839、浙江 cztvcloud 1.0–8.1 s、津南一套 8,153 ms、嘉峪关综合 4,628 ms、祁门综合 3,973 ms、张掖新闻综合 3,430 ms、香港卫视 3,122 ms、`ezc.xtvantsc.xyz` / `hrtv` 1.1–2.5 s、BBC One 1,577 ms、Arirang 1,313 / 2,154 ms、安徽卫视 restream 2,208 ms）；山西卫视候选 `live.264788.xyz/.../shanxiweishi` 同为报错片未采用、康巴 `8.134.101.151/kangba` 上游 `G_KANGBA` 空列表未采用；
  ⑧ **抽查三轮**（seed 20261226 / 20261227 / 20261228，跳过央视组与白名单 8 条第 1 路，候选池 389 条）**19/20、18/20、17/20 = 54/60 = 90%**（失败 6 条：cztvcloud 5 条晚高峰 segment_fail（余杭未来E、萧山新闻综合、平湖民生休闲、平湖新闻综合、余姚综合）、安徽卫视 restream segment_http_404——均为已知留观慢线，非本轮新换入的线）。
- **换源记录（2026-12-26 06:00 早间全量轮）**：清缓存全量重测 29,359 个唯一地址 → 首轮可拉 3,675，两轮重试后 5,098，低并发复测 218 条救回 62 → 5,160，补测 41 条救回 2（CCTV-4K）→ **5,162 可拉**。
  与 12-25 19:00 版（439 / 269，`9fe972e`）相比 **445 条 / 268 频道**（线路 +6、频道 −1；269 条 URL 不变、170 条换掉或删除、176 条新增）。主要变化：
  ① 央视 40 条 / 21 频道（+1 条）：LiuQ780 12-25 23:32 CST 版把 16 台公网线第一路改为 `110.241.189.123:808/hls/N`，第 2 路取不同网段 `113.205.161.214:8089/newlive/live/hls/N/live.m3u8`；CCTV-4 过滤 `host.docker.internal` 后仍只 1 条 `110.241.189.123:808/hls/4`；CCTV-17 ×2、CCTV-4K ×2、CCTV-8K ×2、CCTV文化精品 ×1 不变（CCTV-8K 由 1 条补回 2 条）；
  ② 地方台 240 条 / 136 频道（+2 条 / −2 频道，160 条上限轮换）：回归/新增 津南一套、洞头综合、缙云新闻综合、缙云综合、浙江遂昌、浙江经济生活、浙江数码时代、嵊泗综合、浙江教育、浙江公共新闻、浙江钱江频道、浙江休闲台、浙江经视、祁门综合、清河经济综艺、浙江钱江都市、河北农民、白银综合；被挤出 新沂新闻、新沂生活、南宁都市生活、之江纪录、南京新闻综合、上虞1新闻综合、嘉兴新闻综合、福州少儿、韩国EBS少儿、新闻综合、南京教科、梨园、兵器科技、名山综合、太谷新闻综合、南宁影视娱乐 等（其中 7 个旧线 probe 仍通过，非死链，只是配额所限）；
  ③ 港澳台 119 条 / 84 频道（+3 条 / +1 频道）：新增 东森新闻美洲、中天娱乐台、TVB经典台、八大第一台；台视新闻台 并入 台视新闻、好消息二台 并入 好消息电视台（同 URL），明珠频道 上游改名 TVBPearl 并入明珠台；台视新闻 / 东森洋片台 / 卫视中文台 1→2，民视无线台 2→1；
  ④ 国际频道 46 条 / 27 频道（数量不变）：CGTN 西语 1→2、CGTN 法语 2→1、TRT World 改 `tv-trtworld.medya.trt.com.tr/master.m3u8` 217 ms；`CROSS_CONTAM["sky_news"]` 追加 `skynewsarabia`，去掉误归的 Sky News Arabia，Sky News 只留 cloudfront 1 条；BBC One / BBC Two / BBC News ×2 / CNN International ×2 / NHK World-Japan ×2 均在位；CNBC Asia 仍缺；
  ⑤ 白名单 8 条第 1 路全在位：翡翠台 `indevs fct` probe 117 ms（第 2 路 douyincdn `jade.flv` 157 ms、第 3 路 `cdn.qd.je/163189.php?id=fct` 96 ms）；明珠台第 1 路随 wnhhh 重新列出的 `120.234.44.98:18180/...@HHZT`（非标端口，云端测不了），第 2 路 `cdn.qd.je/163189.php?id=mzt` 110 ms；
  凤凰中文第 1 路回退写死 8445 1020_1（wnhhh 不再列凤凰中文），第 2 路 `cdn.qd.je/163189.php?id=fhzw` 101 ms；凤凰资讯 8445 + `cdn5.163189.xyz/163189/fhzx` 31 ms；TVB Plus `tvbp.flv`（probe connect_error）+ `cdn5.163189.xyz/163189/tvbp` 100 ms；无线新闻第 1 路回退 douyincdn `wxxw.flv` 161 ms + `cdn.qd.je/163189.php?id=wxxw` 121 ms；新唐人亚太 aplive200（本轮 probe connect_error，事后重测 3/3 通过）、美东 HD-NY 795 ms；
  ⑥ 抽查两轮（seed 20261226 / 20261227）**20/20 = 100%、20/20 = 100%（合计 40/40 = 100%）**。
- **换源记录（2026-12-25 19:00 晚间检查换源轮）**：438 条逐条重测（强制 IPv4）→ 首轮可拉 332 / 非标端口跳过 36 / 失败 70，
  低并发（并发 6）复测 1 轮后 379，再 2 轮（累计最多 5 轮）→ **可拉 402 / 非标端口跳过 36 / 失效 0**。换 1 条、新增 1 条 → **439 条 / 269 频道**（线路 +1、频道数不变；437 条 URL 不变）。
  ① 江苏卫视第 1 路 `http://8.138.7.223/tv/jsws4k.php`（5 轮中位 1,850 ms）→ `http://shangyan-livod-cdn.cmsrict.com/gitv_live/G_JIANGSU-HQ/G_JIANGSU-HQ.m3u8`（3/3，中位 791 ms；第 2 路 `xxqg1.php?id=jsws` 1,470 ms 未动）；
  ② 新增 **CGTN 法语 第 2 路** `https://amg01314-cgtn-amg01314c2-rakuten-us-1319.playouts.now.amagi.tv/cgtn-fr-rakuten/playlist.m3u8`（Kenji 18:18 报告候选，3/3，中位 39 ms，1080p H.264+AAC；第 1 路官方 `francais-liveali.cgtn.com` 3/3 中位 330 ms 仍在）；
  ③ 本轮无死链、无删源：首轮失败的 70 条均为晚高峰瞬时抖动，低并发复测后全部至少拉通一次（BBC One 5 轮 1/5，专项 3 轮 3/3 中位 941 ms；NHK World-Japan 两条 3/3 39 / 760 ms；CGTN 阿语 2 条 3/3 365 / 370 ms；TRT World 3/3 770 ms；Sky News 3/3 46 ms；DW English、CBS News、France 24、Euronews、Arirang、CNA、CNN International、ABC News Live、BBC News 均 3/3）；
  ④ Kenji 18:18 报告核对：CGTN 法语 rakuten 已补为第 2 路；`http://145.239.5.177/214/index.m3u8` 3/3 606 ms、`https://iptv.yang-1989.xyz/cn/wfn9mj.m3u8` 3/3 322 ms 可用但未采用（取更快的 rakuten，后者属占位高发域名）；`vbskycn` 的「CGTN法语」仍实为西语、未采用；BBC One 现线 3/3 941 ms；**CNBC Asia 仍缺**（iptv-org `sg.m3u` 的 `CNBC Asia HD` 源 `freem3u.xyz/api/live/play.m3u8?vid=9855` 3/3 全 502）；
  `https://tv-trtworld.medya.trt.com.tr/master.m3u8` 3/3 972 ms 略慢于现 TRT World 770 ms 未换，`tv-trtworld.live.trt.com.tr/master_1080.m3u8` connect_error；`i.mjh.nz/SamsungTVPlus/...Sky News` 404；Sky News Weather `weather_loop` 3/3 170 ms 但属另一台（`CROSS_CONTAM` 已拦，不采用）；
  ⑤ 晚高峰留观未换（慢但稳定，无更快候选或属保护项）：浙江 cztvcloud / ali-m-l 系列 1.0–7.7 s、嘉峪关综合 7,728 ms、南宁都市生活 6,807 ms、张掖新闻综合 3,644 ms、梅州客家生活 2,487 ms、明珠台第 2 路 2,283 ms、东森综合台 1,946 ms（3/3）、纬来电影台 2,466 ms（3/3）、香港卫视 1,700 ms（候选 `http://8.134.101.151/hks` 3/3 1,547 ms 提速有限未换）、`ezc.xtvantsc.xyz` 系列 1.1–1.6 s、`jlntv.cn` 系列 1.1–1.6 s、卫视中文台 1,380 ms（唯一线）；
  ⑥ 白名单 8 条第 1 路全在位（未参与比较替换）：翡翠台 `indevs fct` 297 ms（5 轮 2/3）、明珠台 50085（非标端口）、凤凰中文 `bobohome…:20247`（非标端口）、凤凰资讯 8445（非标端口）、TVB Plus `tvbp.flv` 162 ms、无线新闻 `mptcp wxxw.flv` 161 ms、新唐人亚太 `aplive200` 279 ms、美东 `HD-NY` 664 ms（2/3，波动）；wnhhh 19:08 CST 版重新列出明珠台 `120.234.44.98:18180/…@HHZT` 与翡翠台 `183.62.8.58:50085/…0017_1`（国内非标端口 CDN，云端测不了），明早 build 会按当日 wnhhh 更新明珠台第 1 路与翡翠台第 2 路；
  ⑦ 上游异动（19:08 CST fetch，77/79 成功、12.3 MB）：`wnhhh/iptv-list` 11:08Z、`hujingguang/ChinaIPTV` 11:07Z、`vbskycn/iptv` 10:07Z、`sting2k1/iptv-aggregator` 09:41Z、`kakaxi-1/IPTV` 09:33Z、`iptv-org/iptv` 09:23Z、`Titancar98/hk-iptv` 08:23Z、`fanmingming/live` 08:22Z、`tinyproductlab/yimu-m3u-auto` 06:11Z、`NotYoungLang/tvbox-live-simple` 05:39Z、`raymondchanzip-cell/IPTV-Auto-Update` 05:35Z、`yy-niuma/live-tv` 04:51Z、`will2w/auto-m3u` 04:46Z、`cyccdma-jim/cinema-config` 04:37Z、`CCSH/IPTV` 03:56Z、`LiuQ780/m3utv` 03:31Z、`kimwang1978/collect-txt` 03:27Z、`kf129378/iptv-playlist` 02:12Z、`dickens0904/crab-tv-live` 00:33Z、`Metruee/IPTV4self` 00:02Z；
  较旧：`svefnz/IPTVN` 12-24 11:46Z、`best-fan/iptv-sources` 12-23 21:44Z、`losaikit0923-cyber/mylist.m3u` 12-22 23:49Z、`doulinwan/aptv-live` 12-21 15:31Z、`suxuang/myIPTV` 12-10 01:16Z。`doulinwan/aptv-live/out/tv.m3u`、`out/tv.txt` 仍 404 沿用旧缓存；`LiuQ780/m3utv` 4,116 条、仍含 `host.docker.internal` 195 处（已过滤），央视组 39/21 原样不动；
  ⑧ 抽查三轮（seed 20261226 / 20261227 / 20261228，跳过央视组与白名单 8 条第 1 路，候选池 392 条）**20/20、20/20、20/20 = 60/60 = 100%**。
- **换源记录（2026-12-25 06:00 早间全量轮）**：清缓存全量重测 29,372 个唯一地址 → 首轮可拉 3,613，两轮重试后 5,156，低并发复测 126 条救回 61 → **5,217 可拉**。
  与 12-24 19:00 版（439 / 263，`2b6e3b2`）相比 **438 条 / 269 频道**（线路 −1、频道 +6；321 条 URL 不变、118 条换掉或删除、117 条新增）。主要变化：
  ① 央视 39 条 / 21 频道（数量不变，换源）：LiuQ780 12-24 23:31 CST 版把 16 台公网线统一成 `110.241.188.197:808/hls/N`，第 2 路改成新地址 `113.206.103.227:8089/newlive/live/hls/N/live.m3u8`；CCTV-4 过滤 `host.docker.internal` 后仍只 1 条 `110.241.188.197:808/hls/4`；CCTV-17 ×2、CCTV-4K ×2、CCTV-8K ×1、CCTV文化精品 ×1 不变；
  ② 地方台 238 条 / 138 频道（+1 条 / +6 频道，160 条上限轮换）：回归/新增 康巴卫视、农林卫视、武义新闻综合、永嘉新闻综合、浙江教科影视、汪清综合、福州少儿、亳州农村（2 条）、延边-2；
  被挤出 文成综合、长春综合、白山新闻综合、通化新闻、任丘综合、吉林市新闻综合、农安新闻综合、平泉综合、嘉兴新闻综合 等（旧线 probe 仍通过，非死链，只是配额所限）；东南卫视 2→1；
  ③ 港澳台 116 条 / 83 频道（+2 条、频道数不变）：Now新聞台 补回第 2 路 `cdn.qd.je/163189.php?id=now`（99 ms）、中天新闻台补回第 2 路 `ztxw.flv`（211 ms）、中天亚洲台补到 2 条；台视新闻 2→1；HOY资讯台 显示名变为 香港-HOY资讯台（同一 `cdn.qd.je/163189/hoy78`）；
  ④ 国际频道 45 条 / 27 频道（−4 条、频道数不变）：**CGTN 西语 归位**（`CROSS_CONTAM["cgtn_ar"]` 屏蔽被错标的 `espanol-liveali`，西语 238 ms 1 条；阿语 2 条 `0472.org/hls/cgtna.m3u8` 112 ms + `arabic-liveali.cgtn.com` 313 ms）；
  **Sky News** 去掉 `weather_loop` 误归（`CROSS_CONTAM["sky_news"]`），只留 cloudfront `d25w9q07b2mtmw` 276 ms 1 条；CGTN 法语 `francais-liveali` 436 ms 1 条、TRT World 1 条；BBC One / BBC Two / CBS News / CNN Headline News / NBC News NOW 经低并发复测回归；CNBC Asia 仍缺；
  ⑤ 白名单 8 条第 1 路全在位：翡翠台 `indevs fct` probe 98 ms；明珠台第 1 路 50085 0018_1（wnhhh 不含明珠台，回退写死），第 2 路 `cdn5.163189.xyz/163189/mztvtt` 81 ms；
  凤凰中文第 1 路随 wnhhh 05:36 版改为 `bobohome.ignorelist.com:20247/fengshows?id=2.m3u8`（非标端口，云端测不了；原 `cdn3.indevs.in/stream/live/fhzw/` 不在列表，curl 仍 200），第 2 路 `cdn.qd.je/163189/fhzw` 83 ms；凤凰资讯 8445 + `cdn.qd.je/163189/fhzx` 35 ms；
  TVB Plus `tvbp.flv`（probe connect_error）+ `cdn5.163189.xyz/163189/tvbp` 23 ms；无线新闻 `pull-f5-mptcp…wxxw.flv`（probe connect_error）+ `cdn.qd.je/163189.php?id=wxxw` 118 ms；新唐人亚太 aplive200 313 ms、美东 HD-NY 290 ms；
  ⑥ 抽查两轮（seed 20261226 / 20261227）**20/20 = 100%、20/20 = 100%（合计 40/40 = 100%）**。
- **换源记录（2026-12-24 19:00 晚间检查换源轮）**：443 条逐条重测（强制 IPv4）→ 首轮可拉 330 / 非标端口跳过 36 / 失败 77，
  低并发（并发 6）复测 1 轮 + 2 轮（累计最多 5 轮）后 可拉 402 / 非标端口跳过 36 / 失效 5。换 3 条、删 5 条、新增 1 条（439 条 / 263 频道）。
  ① 内蒙古卫视第 1 路 `https://live.264788.xyz/channel/neimengguweishi?streamid=3e7340...`（5 轮中位 1,644 ms）→ `http://shangyan-livod-cdn.cmsrict.com/gitv_live/G_NEIMENGGU/G_NEIMENGGU.m3u8`（3/3，中位 778 ms）；
  ② 浙江卫视第 1 路 `https://ali-xwl.cztv.com/live/channel011080Plxw.m3u8`（5 轮中位 1,935 ms）→ `http://ali-xwl.cztv.com/live/channel4k2160p.m3u8`（3/3，中位 171 ms）；
  ③ TVBS新聞台第 1 路 `http://ezc.xtvantsc.xyz/litv.php?id=4gtv-4gtv072`（4 轮中位 4,389 ms，3/4 通过）→ `https://hami.gxdx.org/hami/1560.m3u8?key=...&direct=1`（3/3，中位 990 ms）；
  ④ 删 中天新闻台第 2 路 `http://128.14.206.166/.../ztxw.flv`（5/5 timeout；第 1 路 `4gtv.cnlive.club` 140 ms 仍在）、RTHK 33 第 2 路 `cdn.metvbox.stream/.../709494.m3u8`（5/5 segment_http_404；第 1 路 `cdn.qd.je/163189.php?id=rthk33` 369 ms 仍在）、
  **HOY IBC (76)** `metvbox 709270`、**RTHK 34** `metvbox 708892`、**民视影剧台** `hrtv 5rCR6KeG`（均 5/5 失败、无同台可用候选，3 个单源台掉台）；
  ⑤ 新增 CGTN 法语第 2 路 `https://amg01314-cgtn-amg01314c2-rakuten-us-1319.playouts.now.amagi.tv/cgtn-fr-rakuten/playlist.m3u8`（3/3，中位 55 ms，1080p H.264 最高档；Kenji 报告候选）；
  ⑥ Kenji 报告其余核对：BBC One `r.eu.cdn-redge.media/.../bbc_one` 3/3 中位 971 ms 仍稳；CNBC Asia 仍缺（只找到 World/Europe/Arabiya，不强凑）；凤凰资讯 `hrtv` 000 与本次无关（主力用 8445 + `cdn.qd.je/163189/fhzx` 312 ms）；
  `LiuQ780` 12-24 11:31 CST 版仍含 `host.docker.internal` 195 处（`_liuq_usable()` 已过滤，央视组 39/21 不动）；`145.239.5.177/214` 3/3 619 ms、`iptv.yang-1989.xyz/cn/bah2td` 3/3 511 ms 可用但未采用（选了更快的 rakuten；yang-1989 属占位高发域名）；`vbskycn` 的「CGTN法语」仍实为西语，未采用；
  ⑦ 上游异动：`iptv-org/iptv`、`vbskycn/iptv` 默认分支由 `main` 改为 `master`（`sources.json` 已同步改正并重抓）；`wnhhh/iptv-list` 19:07 更新，新列明珠台 `120.234.44.98:18180`、翡翠台 `gd.wsd.gd.cn:1698`（翡翠台 fixed 不受影响；明珠台明早 build 会按新 wnhhh 取第 1 路）；`LiuQ780` 仍 4,087 频道含 195 处 `host.docker.internal`；`doulinwan/aptv-live` `out/tv.m3u`/`out/tv.txt` 仍 404（沿用旧缓存）；
  ⑧ 抽查三轮（seed 20261224 / 20261225 / 20261226）20/20、20/20、19/20（合计 59/60 = 98%；未过 东森综合台 `hrtv` 单次 segment_fail，主轮 2/5 通过）。
  翡翠台第 1 路 `indevs fct` 3/3 中位 97 ms、明珠台 `indevs mzt` 3/3 73 ms；新唐人亚太 99 ms、美东首轮 404 后复测 1/4 通过 654 ms。
- **换源记录（2026-12-24 06:00 早间全量轮）**：清缓存全量重测 29,175 个唯一地址 → 首轮可拉 3,430，两轮重试后 4,820，低并发复测救回 107 → **4,925 可拉**。
  与 12-23 19:00 版（443 / 274，`b55d785`）相比 **443 条 / 266 频道**（线路 ±0、频道 −8；366 条 URL 不变、77 条换掉或删除、77 条新增）。主要变化：
  ① 央视 39 条 / 21 频道（−1 条）：LiuQ780 12-23 23:31 CST 版给 CCTV-4 的 5 条里 4 条是本机 `host.docker.internal:5000`，`_liuq_usable()` 过滤后只剩 1 条公网线 `221.221.137.78:8000/tsfile/live/0004_1.m3u8`；其余台 2 条、CCTV-8K / CCTV文化精品 各 1 条；
  ② 地方台 237 条 / 132 频道（+3 条 / −6 频道，160 条上限轮换）：回归/新增 上虞新商都、庆元新闻综合、中国蓝新闻、兵团五师双河新闻综合；
  被挤出 永嘉新闻综合、汪清综合、沐川综合、汶川新闻综合、河北农民、延边-2、广西国际、亳州农村、福州少儿、泸县新闻综合（只有 亳州农村 真失效 404；余者上游仍在、只是配额所限）；
  ③ 港澳台 119 条 / 86 频道（−3 条 / −2 频道）：**Now新聞台 修回 `http://cdn5.163189.xyz/163189/now`**（97 ms；今晨 iptv-org 的 `nowtelly.com` NOW News USA/Spanish 被前缀别名误归进 Now新聞台，已 `CROSS_CONTAM` 拦掉）；
  新增 台视新闻台、民视影剧台、明珠频道；掉 中天综合台 / 中天娱乐台（上游删源）、东森新闻美洲（与 东森美洲卫视 同 URL 被去重）、TVB经典台（502）、公视（timeout）；
  ④ 国际频道 48 条 / 27 频道（+1 条，频道数不变）：**CGTN 法语 恢复**（`cgtn_fr` 别名补 `cgtnfrench` → 官方 1080p `francais-liveali.cgtn.com` 255 ms，1 条；上一版第 2 路 `145.239.5.177/214` 已被上游删除）；TRT World、CGTN 西语 各 1→2 条；CNBC Asia 仍缺；
  ⑤ 白名单 8 条第 1 路全在位：翡翠台 `indevs fct` probe 112 ms；明珠台第 1 路 50085 0018_1（wnhhh 不含明珠台，回退写死），第 2 路 `cdn.qd.je/163189.php?id=mzt` 96 ms；
  凤凰中文第 1 路随 wnhhh 05:39 版改为 `cdn3.indevs.in/stream/live/fhzw/`（probe 单次 connect_error，curl 200 / 2.1 s），第 2 路 `cdn.qd.je/163189/fhzw` 43 ms；凤凰资讯 8445 + `cdn.qd.je/163189/fhzx` 61 ms；
  TVB Plus `tvbp.flv` 160 ms、无线新闻 `wxxw.flv` 157 ms；新唐人亚太 aplive200 272 ms、美东 HD-NY 268 ms；
  ⑥ 抽查两轮（seed 20261224 / 20261225）**20/20 = 100%、20/20 = 100%（合计 40/40 = 100%）**。
- **换源记录（2026-12-23 19:00 晚间检查换源轮）**：441 条逐条重测（强制 IPv4）→ 首轮可拉 327 / 非标端口 38 / 失败 76，
  失败与 >1000 ms 的 227 条以并发 6 再复测 3 轮后可拉 402 / 非标端口 38 / 失效 1。换 3 条、删 1 条、新增 3 条（443 条 / 274 频道）。
  ① 浙江卫视第 1 路 `https://ali-xwl.cztv.com/live/channel011080Plxw.m3u8`（4 轮中位 1,717 ms）→ `http://ali-m-l.cztv.com/channels/lantian/channel001/1080p.m3u8`（3/3，中位 671 ms）；
  ② 浙江少儿第 1 路 `https://ali-xwl.cztv.com/live/channel081080Plxw.m3u8`（4 轮中位 1,282 ms）→ `http://ali-m-l.cztv.com/channels/lantian/channel008/1080p.m3u8`（3/3，中位 661 ms）；
  ③ ABC News Live 第 1 路 `https://abc-news-dmd-streams-1.akamaized.net/out/v1/701126012d044971b3fa89406a440133/index.m3u8`（1,603 ms）→ `https://abcnews-livestreams.akamaized.net/out/v1/173a6e46d5c5423d9611bc7fb7899c73/abcn-live-05-cmaf-manifest/abcn-live-05-index.m3u8`（3/3，中位 77 ms）；
  ④ 删 Now新聞台第 2 路 `https://cdn.qd.je/163189.php?id=now`（5/5 segment_http_404；第 1 路 `cdn5.163189.xyz/163189/now` 187 ms 仍在）；
  ⑤ 新增 **CGTN 法语**：`https://francais-liveali.cgtn.com/hls/LSvev95OuFZtKLc6CeKEFYXj220802LSTeV6PO0Ut9r71Uq3k5goCA220802cd/playlist.m3u8`（1080p H.264+AAC 3/3 256–623 ms，与 `iptv.yang-1989.xyz/cn/7f946g.m3u8` 中继同源，取官方直链）、`http://145.239.5.177/214/index.m3u8`（720p 3/3 596–611 ms）；`amg01314...rakuten` 候选（3/3 309–854 ms）与 `iptv.yang-1989.xyz` 中继未采用；
  ⑥ 新增 **BBC One**：`https://r.eu.cdn-redge.media/livehls/oeu/mt/live/bbc_one/live.livx/playlist.m3u8`（3/3 947–1,570 ms，640x360–1280x720 H.264+AAC）；
  ⑦ Kenji 报告其余提示核对：`doulinwan/aptv-live` `out/tv.m3u`/`out/tv.txt` 仍 404（沿用旧缓存）；`LiuQ780` 仍含 `host.docker.internal`（`_liuq_usable()` 已过滤，晚间轮不动央视组）；凤凰 `_audio` 纯音频线仍在备用池/未进主力；`sting2k1` 的 `rthk33` 标错未采用；
  ⑧ 首轮 76 条失败（港澳台 / 国际频道 connect_error 瞬时抖动 + 浙江 cztvcloud 晚高峰等）低并发复测后仅 1 条确认死链；`l.cztvcloud.com` 晚高峰 20 多条偏慢照旧留观不删。
  抽查三轮（seed 20261223 / 20261224 / 20261225）20/20、19/20、20/20（合计 59/60 = 98%；未过 浙江国际 360p 线单次 timeout，主轮 626 ms 通过）。
  翡翠台第 1 路 `indevs fct` 复核 200 / 1080p25（`stream_0.php` 200）、明珠台 `indevs mzt` 主列表与 `stream_0.php` 200；新唐人亚太 aplive200 200、美东 HD-NY master 200。
- **换源记录（2026-12-23 06:00 早间全量轮）**：清缓存全量重测 28,147 个唯一地址 → 首轮可拉 3,501，重试后 5,084，低并发复测救回 365 → **5,097 可拉**。
  与 12-22 19:00 版（431 / 266，`39d745e`）相比 **441 条 / 272 频道**（线路 +10、频道 +6；313 条 URL 不变、118 条换掉或删除、128 条新增）。主要变化：
  ① 央视 40 条 / 21 频道（数量不变）：LiuQ780 12-22 23:31 CST 版在最前面塞了 `host.docker.internal:5000` 本机 Docker 代理地址，
  `scripts/test_streams.py` 的 `load_liuq_cctv()` 现在跳过本机主机名，改取公网 IPTV 直连（第 1 路 12 台 `221.221.137.78:8000`、CCTV-3 / 8 / 11 / 14 / 15 `110.241.188.197:808`；
  第 2 路 `110.241.188.197:808` / `221.7.175.154:8445` / `183.239.248.218:8181`）；CCTV-4K 第 2 路 `cctvnews.php?id=cctv4k` 1,866 ms，CCTV-8K 604 ms、CCTV-17 ×2、CCTV文化精品 在位；
  ② 地方台 234 条 / 138 频道（数量不变，160 条上限轮换）：回归 人间卫视、南京教科、南京新闻综合、南宁都市生活、泸县新闻综合、福州少儿、蕭山生活頻道 (720p)、韩国EBS少儿，
  挤出 上虞新商都、中国蓝新闻、嵊泗综合、庆元新闻综合、洞头综合、津南一套、浙江休闲台、浙江公共新闻（非死链）；
  ③ 港澳台 114→123 条 / 82→88 频道：**Now新聞台 归回港澳台**（显式 hktw 别名生效，`cdn5.163189.xyz/163189/now` 108 ms、`cdn.qd.je/163189.php?id=now` 154 ms 两条都测通），
  新增 RTHK普通话台、TVB经典台、东森新闻美洲、东森综合台、公视；无掉台（台视财经台、非凡系列、东森新闻台等经低并发复测回归）；
  ④ 国际频道 43→44 条 / 25 频道：BBC Two、CBS News、TRT World 经低并发复测回归；CNBC Asia 仍缺（`freem3u.xyz` 502，无同台候选）、BBC One、CGTN 法语仍缺；
  ⑤ 白名单 8 条第 1 路全在位：翡翠台 `indevs fct` 复核仍 200 / 1080p25；明珠台第 1 路 `183.62.8.58:50085` 0018_1（wnhhh 12-23 05:35 版不含明珠台），第 2 路 `indevs mzt` 200 / 1080p25；
  凤凰中文 / 资讯 8445（第 2 路 `cdn.qd.je/163189/fhzw`、`/fhzx` 测通，资讯 ffprobe 1080p H.264 视频）；TVB Plus 第 1 路随 wnhhh 回到 douyincdn `tvbp.flv`（162 ms）；无线新闻 douyincdn `wxxw.flv`（164 ms）；
  新唐人亚太 aplive200 200（79 ms）、美东 HD-NY master 200 / 1080p 子列表与分片可拉（probe 单次 segment_http_404 属瞬时）；
  抽查两轮（seed 20261223 / 20261224）**20/20 = 100%、20/20 = 100%（合计 40/40 = 100%）**。
  注：06:00–07:00 首轮 probe、重试与 build 期间网络抖动很大，很多原本好用的线路测出 3–4.7 s 的 TTFB 被 build 跳过（港澳台一度 72 频道、国际频道 22 频道），
  低并发复测后全部恢复；未因假死删台。
- **换源记录（2026-12-22 19:00 晚间检查换源轮）**：431 条逐条重测（强制 IPv4）→ 首轮可拉 310 / 非标端口 38 / 失败 85，
  失败与 >1000 ms 的 202 条以并发 6 再复测 3 轮后 可拉 390 / 非标端口 38 / 失效 5。换 7 条、删 2 条（431 条 / 266 频道）。
  ① 金鹰卡通第 1 路 `phonehw.qing.mgtv.com` 旧 token（410，4 轮 0/4）→ wnhhh 新 token `http://phoneal.qing.mgtv.com/nn_live/nn_x64/Y2RuZXhfaWQ9.../JYKTMPP360.m3u8`（3/3，中位 253 ms）；
  ② 浙江国际第 1 路 `ali-xwl.cztv.com/live/channel101080Plxw.m3u8`（1,940 ms）→ `https://ali-m-l.cztv.com/channels/lantian/channel010/1080p.m3u8`（3/3，中位 912 ms）；
  ③ 贵州卫视第 1 路 `live.264788.xyz/channel/guizhouweishi`（1,070 ms）→ `https://cdn.metvbox.stream/v2/live/hv5gxvmgu90u/b490f5a4578e0e98/708850.m3u8`（3/3，中位 115 ms）；
  ④ ABC News Live 第 1 路 `abc-news-dmd-streams-1.akamaized.net/.../index_5.m3u8`（1,230 ms）→ `https://d4ybyqrhce41r.cloudfront.net/v1/master/3fec3e5cac39a52b2132f9c66c83dae043dc17d4/prod-xumo-linear-nbcu-hlsv3/master.m3u8?ads.channelId=99991626`（3/3，中位 465 ms）；
  ⑤ 凤凰卫视资讯台第 2 路 `playtv-live.ifeng.com/live/06OLEEWQKN4_audio.m3u8`（ffprobe 证实纯音频 AAC×2、无视频）→ `https://cdn6.cc.cd/163189/fhzx`（3/3，中位 66 ms，分片 ffprobe 1080p H.264 + AAC）；
  ⑥ 中视新闻第 2 路 `hrtv.118138.xyz`（variant_fail，4 轮 0/4）→ `http://8.134.101.151/ctvnews`（3/3，中位 631 ms）；
  ⑦ Arirang TV 第 2 路 `freem3u.xyz/api/live/play.m3u8?vid=111`（502，4 轮 0/4）→ `https://amdlive-ch02-ctnd-com.akamaized.net/arirang_3ch/smil:arirang_3ch.smil/playlist.m3u8`（3/3，中位 76 ms）；
  ⑧ 删 2 条死链：民视综艺台第 2 路 `hrtv.118138.xyz/hr/5rCR6KeG57u86Im6.m3u8`（502，无可用候选；第 1 路 4gtv 仍在）、CNBC Asia 唯一下线 `freem3u.xyz/api/live/play.m3u8?vid=9855`（502，同站 `vid=111` 亦 502，无同台候选）→ **CNBC Asia 掉台**；
  ⑨ 首轮 85 条失败（地方台 / 国际频道 connect_error 瞬时抖动 + 浙江 cztvcloud 晚高峰等）低并发复测后大部分恢复，只有上面 5 条确认死链；
  浙江 `l.cztvcloud.com` 晚高峰 20 多条偏慢照旧留观不删；嘉峪关综合（6,502 ms）/ 张掖新闻综合（4,597 ms）/ 津南一套（4,342 ms）/ 南宁影视娱乐（4,038 ms）等慢线无 ≥30% 更快稳定候选，保留；
  吉林市新闻综合候选 3 轮中位 1,359 ms 较当前 1,326 ms 无提速，未换。
  抽查三轮（seed 20261222 / 20261223 / 20261224）18/20、20/20、18/20（合计 56/60 = 93%；未过 武义新闻综合 / 余杭未来E cztvcloud 晚高峰 segment_fail、民视台湾台第 2 路 hami http_400）。
  翡翠台第 1 路 `indevs fct` 复核仍 200 / 1080p25（`stream_0.php` 200）、明珠台 `indevs mzt` 主列表与 `stream_0.php` 200；新唐人亚太 aplive200 200、美东 HD-NY master 200。
- **换源记录（2026-12-22 06:00 早间全量轮）**：清缓存全量重测 28,570 个唯一地址 → 首轮可拉 3,140，3 轮重试后 5,003，另低并发复测救回 51 条 → **5,054 可拉**。
  与 12-21 19:00 版（413 / 252，`e962c98`）相比 **433 条 / 267 频道**（线路 +20、频道 +15；318 条 URL 不变、95 条删除或换掉、115 条新增）；
  与 12-21 06:00 早间（427 / 260，`0114572`）比线路 +6、频道 +7。主要变化：
  ① 央视 40 条 / 21 频道（不变）：LiuQ780 12-21 20:18 CST 版换到 `221.221.137.78:9000`（12 台第 1 路）/ `42.227.91.112:9003` / `221.7.175.154:8445` / `118.122.144.115:8888` 一系，
  第 2 路 `42.227.91.112:9003` / `118.122.144.115:8888` / `221.7.175.154:8445` / `42.227.91.32:9003`；CCTV-4K 第 2 路 `cctvnews.php?id=cctv4k` 经低并发复测回归（1,484 ms），CCTV-8K（672 ms）、CCTV-17 ×2、CCTV文化精品 在位；
  ② 地方台 218→234 条 / 126→138 频道：回归 广德生活、武义 / 永嘉 / 汪清 / 洞头新闻综合、河北农民、浙江公共新闻 / 休闲台 等被 160 条上限挤出的 8 个台，
  新增 名山综合、嵊泗综合、延边-2、汶川新闻综合、沐川综合、津南一套；余姚新闻综合 (576p)、蕭山生活頻道 (720p) 两个带码率后缀的旧名不再单列；
  ③ 港澳台 111→115 条 / 80→82 频道：新增 三立新闻台、中天娱乐台、中天综合台、卫视中文台、纬来电影台、TW台视新闻；掉台 Now新聞台（`cdn.qd.je/163189/now` segment 404，候选不可用）、东森新闻美洲、澳门莲花卫视；lskk 17 个台湾单源台、东森戏剧台仍无源；
  ④ 国际频道 44 条 / 25→26 频道：新增 **CNBC Asia**（`freem3u.xyz/api/live/play.m3u8?vid=9855`）；CBS News、TRT World 首轮 connect_error 经低并发复测恢复；BBC One、CGTN 法语仍缺；
  ⑤ 白名单 8 条第 1 路全在位：翡翠台 `indevs fct` 复核仍 200 / 1080p25（子列表 200、分片可拉）；
  明珠台第 1 路仍为写死回退地址 `183.62.8.58:50085` 0018_1（wnhhh 12-22 06:06 版不含明珠台；非标端口，云端测不了），第 2 路换成同服务商 `https://cdn3.indevs.in/stream/tvb/mzt/`（复核 200 / 1080p25 可拉）；
  凤凰中文 / 资讯 8445；TVB Plus 第 1 路随 wnhhh 06:06 版变为 `167.88.62.43:64012/0.ts`（非标端口），原 douyincdn `tvbp.flv` 退第 2 路；无线新闻 douyincdn `wxxw.flv`；新唐人亚太 200 / 美东 master 200；
  抽查两轮（seed 20261222 / 20261223）**20/20 = 100%、19/20 = 95%（合计 39/40 = 97.5%）**（未过：吉林卫视第 2 路 `cdn.metvbox.stream` segment_http_404）。
  注：06:02–07:20 首轮 probe 与重试大量 `connect_error` / `timeout` 属晨间网络瞬时抖动（手工 `curl -4` 复核 NHK World、`dash2.antik.sk`、`tv-trtworld.medya.trt.com.tr`、`lineup.cbsivideo.com`、`france24.lls.pbs.org`、`shangyan-livod-cdn.cmsrict.com`、`srs.iyb983.cn`、`livepull.hellohakka.cn` 等当时都 200），
  低并发复测后恢复，未因假死删台。
- **换源记录（2026-12-21 19:00 晚间检查换源轮）**：413 条逐条重测（强制 IPv4）→ 首轮可拉 311 / 非标端口 38 / 失败 78，
  失败与 >1000 ms 的 224 条以并发 6 再复测 3 轮后 可拉 373 / 非标端口 38 / 失效 16。换 5 条（2 条死线 + 3 条慢线）、删 14 条死链（413 条 / 252 频道）。
  ① 海峡卫视第 1 路 `vca.easy747.com/.../269806.ts`（401 死线，4 轮 0/4）→ `https://10.fast.hidns.vip/163189/hxws/`（3/3，中位 126 ms）；
  ② 金鹰卡通第 1 路 `phoneal.qing.mgtv.com/.../JYKTMPP360.m3u8`（旧 token 410，4 轮 0/4）→ wnhhh 新 token `https://phoneal.qing.mgtv.com/nn_live/nn_x64/Y2RuZXhfaWQ9.../JYKTMPP360.m3u8`（3/3，中位 621 ms）；
  ③ France 24 English 第 1 路 `live.france24.com/.../master_2300.m3u8`（1,862 ms）→ `https://france24.lls.pbs.org/index.m3u8`（3/3，中位 56 ms，1080p）；
  ④ CGTN 纪录第 1 路 `english-livetx.cgtn.com/hls/yypdjlctzb_hd.m3u8`（1,988 ms）→ `https://hlspackager.akamaized.net/live/DB/CGTN_DOCUMENTARY/HLS/CGTN_DOCUMENTARY.m3u8`（3/3，中位 72 ms，1080p）；
  ⑤ TRT World 第 1 路 `av.hellasnet.tv/rst/trt/main_stream.m3u8`（1,787 ms）→ `https://dash2.antik.sk/live/test_trt_world_atktv/playlist.m3u8`（3/3，中位 773 ms）；
  ⑥ 删 14 条死链：哈尔滨新闻综合 ×2 / 娱乐 ×2 / 资讯 ×2 / 都市咨询 ×1 / 影视 ×2 / 生活 ×2（`stream.hrbtv.net` DNS 已无 A 记录，候选仅剩同域名及超时内网源，全部不可用）；怀仁综合 ×1、古县综合 ×2（`*.live.sxmty.com` 404，同域名别无他源）；
  ⑦ 首轮 78 条失败（国际频道整组 connect_error 瞬时假死 + 哈尔滨 DNS + 浙江 cztvcloud / kankanlive 等）低并发复测后大部分恢复，只有上面 16 条确认死链；
  浙江 `l.cztvcloud.com` 晚间高峰 20 多条偏慢、张掖新闻综合（7,179 ms）/ 嘉峪关综合（6,498 ms）/ 亳州农村（3,465 ms）无更快候选保留。
  抽查三轮（seed 20261221 / 20261222 / 20261223）19/20、16/20、19/20（合计 54/60 = 90%；未过的基本是浙江晚高峰 cztvcloud 与天祝综合 kankanlive 抖动）。
  翡翠台第 1 路 `indevs fct` 复核仍 200 / 1080p25（子列表与分片可拉）、明珠台 `indevs mzt` 复核 200；新唐人亚太 aplive200 200、美东 HD-NY master 200。
- **换源记录（2026-12-21 06:00 早间全量轮）**：清缓存全量重测 29,267 个唯一地址 → 首轮可拉 3,230，3 轮重试后 5,116，另低并发复测救回 35 条 → **5,151 可拉**。
  与 12-20 19:00 版（426 / 263，`02cc1bf`）相比 **427 条 / 260 频道**（线路 +1、频道 −3；334 条 URL 不变、92 条删除或换掉、93 条新增）；
  与 12-20 06:00 早间（426 / 263）比线路 +1、频道 −3。主要变化：
  ① 央视 38→40 条 / 20→21 频道：LiuQ780 12-20 23:31 CST 版换到 `42.227.91.112:9003`（CCTV-1~3、5~7、9~13、15 共 12 台第 1 路）/ `60.4.229.220:809`（CCTV-4 / 5+ / 8 / 14 / 16）一系；
  CCTV-8K（`8.134.101.151/cctv8k`，624 ms）回归，CCTV-4K 补回第 2 路（`cctvnews.php?id=cctv4k`，1,420 ms），CCTV-17 ×2、CCTV文化精品 在位；
  ② 地方台 232 条 / 137→134 频道：回归 / 新增 南宁影视娱乐、嘉峪关综合、天祝综合、怀仁综合、新沂新闻 / 新沂生活、新闻综合、梨园；
  掉台 兵团五师双河新闻综合（`liveout.btzx.com.cn` 404 死链），另有 广德生活、武义 / 永嘉 / 汪清 / 洞头新闻综合、河北农民、武进生活、浙江公共新闻 / 教育 / 休闲台
  因地方台 160 条上限被今天排序在前的新频道挤出（属既有上限规则，非死链，上游与备用池仍在）；
  ③ 港澳台 114→111 条 / 82→80 频道：回归 / 新增 Now新聞台（`cdn.qd.je/163189.php?id=now`）、澳门莲花卫视（`epg.cdn.loc.cc/lotus`）；
  掉台 TVB经典台（hrtv 502）、纬来电影台（hrtv segment_fail）；TW台视新闻 并入 台视新闻、凤凰香港台 并入 凤凰卫视香港台（同流改名归一）；
  lskk 17 个台湾单源台、东森戏剧台仍无源；
  ④ 国际频道 42→44 条 / 24→25 频道：**TRT World 回归**（`av.hellasnet.tv`、`tv-trtworld.medya.trt.com.tr`）；BBC Two 仍在，BBC One、CGTN 法语仍缺；
  ⑤ 白名单 8 条第 1 路全在位：翡翠台 `indevs fct` 复核仍 200 / 1080p25（子列表 200、分片 4.34 MB 真 MPEG-TS）；
  明珠台第 1 路随 wnhhh 12-21 05:39 版重新列出为 `183.62.8.58:50085/...0018_1`（非标端口，云端测不了；同服务商 `indevs mzt` 复核 200 / 分片 4.17 MB 可拉），第 2 路 `cdn.qd.je/163189.php?id=mzt`；
  凤凰中文 / 资讯仍 8445、TVB Plus 第 1 路随 wnhhh 变回 douyincdn `tvbp.flv`、无线新闻 douyincdn；新唐人亚太 200 / 美东 master 200（probe 抽到过期分片，手工复核 200）；
  抽查两轮（seed 20261221 / 20261222）均 **20/20 = 100%**。
  注：首轮 probe 与前两轮重试（06:09–06:46）大量 `connect_error` / `timeout` 属晨间网络瞬时抖动（手工 `curl -4` 复核 `ali-xwl.cztv.com`、`jwcdnqx.hebyun.com.cn`、`n-5-1.eu.cdn-redge.media`、`hrtv.118138.xyz`、`srs.iyb983.cn` 等当时都 200），
  末轮与低并发复测后恢复，未因假死删台。
- **换源记录（2026-12-20 19:00 晚间检查换源轮）**：426 条逐条重测（强制 IPv4）→ 首轮可拉 334 / 非标端口 38 / 失败 54，
  失败与 >1000 ms 的 195 条以并发 6 再复测 3 轮后 可拉 388 / 非标端口 38 / 失效 0。只换 5 条慢线、删 0 条（仍是 426 条 / 263 频道）。
  ① 西藏卫视第 1 路 `live.264788.xyz/channel/xizangweishi?...`（4 轮中位 1,774 ms）→ `http://shangyan-livod-cdn.cmsrict.com/gitv_live/G_XIZANG/G_XIZANG.m3u8`（3/3，中位 904 ms）；
  ② 宁夏卫视第 1 路 `live.264788.xyz/channel/ningxiaweishi?...`（1,855 ms）→ `http://shangyan-livod-cdn.cmsrict.com/gitv_live/G_NINGXIA/G_NINGXIA.m3u8`（3/3，中位 676 ms）；
  ③ 浙江卫视第 1 路 `http://ali-xwl.cztv.com/live/channel01720Plxw.m3u8`（1,701 ms）→ `http://ali-xwl.cztv.com/live/channel011080Plxw.m3u8`（3/3，中位 102 ms）；
  ④ 海峡卫视第 1 路 `http://cdn5.163189.xyz/163189/hxws2`（2,295 ms）→ `https://10.fast.hidns.vip/163189/hxws/`（3/3，中位 88 ms）；
  ⑤ 香港卫视第 1 路 `http://8.134.101.151/hks`（1,692 ms）→ `https://piccpndali.v.myalicdn.com/audio/xianggangweishi_2.m3u8`（3/3，中位 842 ms）；
  ⑥ 首轮 54 条失败（国际频道整组 connect_error 瞬时假死 + 浙江 cztvcloud / 纬来 hrtv 等）低并发复测后全部恢复，一条没删是假死；
  浙江 `l.cztvcloud.com` 晚间高峰 20 多条偏慢照旧留观不删不换；亳州农村第 1 路（4 轮中位 3,376 ms）、张掖新闻综合（6,748 ms）无更快候选保留。
  抽查两轮（seed 20261220 / 20261221）20/20 与 19/20（合计 39/40 = 98%）。
  翡翠台第 1 路 `indevs fct` 复核仍 200 / 1080p25（子列表与分片可拉）、明珠台 `indevs mzt` 复核 200（分片可拉）；新唐人亚太 aplive200 200、美东 HD-NY master 200。
- **换源记录（2026-12-20 06:00 早间全量轮）**：清缓存全量重测 29,515 个唯一地址 → 首轮可拉 3,332，3 轮重试后 **5,474 可拉**。
  与 12-19 19:00 版（426 / 262）相比 **426 条 / 263 频道**（线路 0、频道 +1；313 条 URL 不变、113 条删除或换掉、113 条新增）；
  与 12-19 06:00 早间（430 / 263）比线路 −4、频道持平。主要变化：
  ① 央视 40→38 条 / 21→20 频道：LiuQ780 今晨（03:00 CST）换到 `60.220.167.141:9003` / `60.4.229.220:809` / `113.206.73.74:8089` 一系；
  CCTV-8K（`8.134.101.151/cctv8k`，2,907 ms）超阈值掉台，CCTV-4K 第 2 路（`cctvnews.php?id=cctv4k`，2,565 ms）超阈值剩 1 条；
  ② 地方台 232 条 / 138→137 频道：新增 武义 / 永嘉 / 洞头 / 汪清新闻综合、余姚新闻综合 (576p)、蕭山生活頻道 (720p)、浙江公共新闻 / 教育 / 休闲台、河北农民、古县综合、武进生活；
  掉台 嵊州 / 嵊泗综合、天祝综合、苏州4k、南京新闻综合 / 南京教科、南宁影视娱乐、嘉峪关综合、名山综合、井研综合、韩国EBS少儿、人间卫视；
  ③ 港澳台 112→114 条 / 80→82 频道：新增 凤凰香港台、东森新闻美洲、香港C+频道、纬来电影台、梅州客家生活；
  掉台 Now新聞台、RTHK普通话台、三立新闻台；lskk 17 个台湾单源台仍未回归，东森戏剧台仍无源；
  ④ 国际频道 42 条 / 23→24 频道：**BBC Two 回归**（`n-5-1.eu.cdn-redge.media`）；BBC One、TRT World 仍无可用线，CGTN 法语仍缺；
  ⑤ 白名单 8 条第 1 路全在位：翡翠台 `indevs fct` 复核仍 200 / 1080p25（子列表 200、分片 4.5 MB 可拉）；
  明珠台因 wnhhh 05:36 列表不再列出而回退写死地址 `183.62.8.58:50085`（非标端口，云端测不了；同服务商 `indevs mzt` 复核仍 200 可拉），第 2 路 `cdn.qd.je/163189.php?id=mzt`；
  凤凰中文 / 资讯仍 8445、TVB Plus 第 1 路随 wnhhh 改为 `167.88.62.43:64012/0.ts`、无线新闻 douyincdn；新唐人亚太 / 美东在位。
  抽查 20 条（seed 20261220，跳过央视组与白名单第 1 路，候选池 380 条）18/20 = 90%（2 条未过均为浙江 `l.cztvcloud.com` 早间抖动）。
  注：首轮 probe 与第一轮重试（06:02–06:28）大量 `connect_error` / `segment_fail` 属瞬时抖动（手工 `curl` 复核 4gtv.cnlive.club、38.64.72.148、hrtv 等均 200），
  第 3 轮低并发重试后恢复 586 条，未因假死删台。
- **换源记录（2026-12-19 19:00 晚间检查换源轮）**：430 条逐条重测（强制 IPv4）→ 首轮可拉 333 / 非标端口 36 / 失败 61，
  失败与 >1000 ms 的 192 条以并发 6 再复测 3 轮后 可拉 388 / 非标端口 36 / 失效 6。换 4 条、删 4 条（港澳台 116→112 条 / 81→80 频道）。
  ① 海峡卫视第 2 路 `vca.easy747.com` 401 死链 → `http://cdn5.163189.xyz/163189/hxws`（3/3，1,006/79/64 ms，中位 79 ms）；
  ② Now新聞台 唯一线路 `cdn.qd.je/163189/now` 分片 404 → `https://cdn.qd.je/163189.php?id=now`（3/3，218/122/49 ms，中位 122 ms）；
  ③ 延边卫视第 1 路 `http://srs.iyb983.cn/video/CYS/index.m3u8`（4 轮中位 2,249 ms）→ 同路径 https（3/3，中位 341 ms）；
  ④ 江苏卫视第 1 路 `8.138.7.223/tv/xxqg1.php?id=jsws`（中位 2,190 ms）→ `http://shangyan-livod-cdn.cmsrict.com/gitv_live/G_JIANGSU-HQ/G_JIANGSU-HQ.m3u8`（3/3，中位 672 ms）；
  ⑤ 删 4 条：靖天电影台第 2 路 hrtv（502）、民视无线台第 2 路 `master.tucableip.com`（404）、三立新闻台第 2 路 hrtv（variant_fail）、
  东森戏剧台 `vca.easy747.com`（401，唯一线路，掉台）；候选里的 `iptv.yang-1989.xyz/tw/6ck7km.m3u8`（东森戏剧）分片实为 `.ico/.gif/.avif` 静态图占位，判假未用；
  ⑥ 首轮 61 条失败里 55 条（国际台整组 connect_error、hrtv 等）低并发复测恢复，一条没删是假死；
  浙江 `l.cztvcloud.com` 晚间高峰 20 多条 1–5 s 偏慢照旧留观不删不换。抽查两轮（seed 20261226 / 20261227）20/20 与 19/20（合计 39/40 = 98%）。
  翡翠台第 1 路 `indevs fct` 复核仍 200 / 1080p25（分片可拉）、明珠台第 1 路 `indevs mzt` 复核 200（分片可拉）；新唐人亚太 aplive200 200、美东 HD-NY master 200 + 1080p 最新分片 200。
- **换源记录（2026-12-19 06:00 早间全量轮）**：清缓存全量重测 29,535 个唯一地址 → 可拉 5,530（首轮 3,394 + 2 轮重试共救回 2,136）。
  与 12-18 19:00 版（429 / 262）相比 **430 条 / 263 频道**（线路 +1、频道 +1；284 条 URL 不变、145 条删除或换掉、146 条新增）；
  与 12-18 06:00 早间（453 / 279）比线路 −23、频道 −16（港澳台 98→81，−17.3%）。主要变化：
  ① 央视 38→40 条 / 20→21 频道：LiuQ780 今晨（05:31 CST，列表头「更新时间 2026-12-19 02:47:16」）第一路换成
  `60.220.167.141:9003` / `221.221.137.78:8000` / `120.211.62.180:8000` 一系；`CCTV文化精品` 的唯一源 `live.264788.xyz` 恢复回归，
  CCTV-4K 补到 2 条；
  ② 港澳台 119→116 条 / 81 频道（台数不变但换了一批）：回归/新增 东森戏剧台（`easy747`）、中天亚洲台、RTHK普通话台、
  TVB经典台、Now新聞台、台视新闻台、好消息二台；掉台 东森新闻美洲、八大综合台、凤凰香港台、卫视中文台、民视影剧台、
  纬来电影台、香港C+频道；昨晚 `lskk` 掉台的 17 个台湾单源台全部未回归（57 条 lskk 入口仍 `placeholder_tokenerror`）；
  昨晚换上的 hrtv 10 条今晨多个 502 / 连接失败（仅三立新闻台 / 靖天电影台 2 条还在，中视改回 `wowza`、中视新闻改 `8.134.101.151/ctvnews`）；
  ③ 地方台 231→232 条 / 138 频道：回归 东莞新闻综合、兵器科技、嘉兴新闻综合、太谷新闻综合、康巴卫视、山东教育卫视、苏州4k、
  哈尔滨新闻综合、南京新闻/教科、南宁影视娱乐、韩国EBS少儿、井研综合、名山综合 等；掉台 河北农民、津南一套、延边-2、
  浙江休闲台 / 公共新闻 / 教育 / 数码时代 / 民生休闲 / 留学、武义 / 永嘉 / 汪清 / 洞头 / 平遥 等；
  ④ 国际频道 41→42 条 / 23 频道：CNN Headline News 回归，BBC Two 掉台（BBC One、TRT World 仍未回来）；
  ⑤ 白名单 8 条第 1 路全在位：明珠台第 1 路随 wnhhh 06:36 版变为 `https://cdn3.indevs.in/stream/tvb/mzt/stream_0.php`
  （实测 200、分片 2.06 MB 可拉），翡翠台第 2 路随 wnhhh 改为 `jade.flv`；翡翠台 `indevs fct` 复核仍 200 / 1080p25
  （子列表 200、分片可拉）；新唐人亚太 / 美东手工复核 master / 分片均 200。抽查 20 条（seed 20261225）20/20 = 100%。
- **换源记录（2026-12-18 19:00 晚间检查换源轮）**：453 条逐条重测 → 首轮可拉 379 / 非标端口 38 / 失败 36，
  低并发 3 轮复测后 可拉 378 / 非标端口 38 / 失效或占位 37。换 14 条、删 24 条（港澳台 143→119 条 / 98→81 频道）。
  ① 36 条 `lskk.top`（台湾 34 个台）token 失效，301 到 `pan.dfkj.live/tokenerror.mp4`（10 秒报错短片，probe 现判
  `placeholder_tokenerror`）：12 条经 3 轮复测 3/3 换新源（`hrtv.118138.xyz` 以台视 / 中视 / 中视新闻 / 三立新闻台 /
  三立综合台 / 民视影剧台 / 民视综艺台 / 纬来电影台 / 八大综合台 / 靖天电影台，`hami.gxdx.org` 民视第一台 / 民视台湾台），
  其余 24 条删除、17 个单源台掉台（三立台湾台、三立都会台、东森幼幼台、东森综合台、中天亚洲台 / 娱乐台 / 综合台、
  中视菁采台、八大娱乐台 / 综艺台、公视、民视旅游台、纬来体育台 / 日本台 / 综合台、靖天国际 / 欢乐台），
  另有 12 个台删掉 lskk 备用线、保留其它可用线路；
  ② 金鹰卡通第 2 路 `mgtv` 链接 4/4 返 410，换成 wnhhh 新 token 源（3/3，245–965 ms）；
  ③ 河北农民第 1 路 `jwcdnqx.hebyun.com.cn` 持续 1.3–2.1 s，换成 `radio.pull.hebtv.com/live/hebnczx.m3u8`（3/3，687–811 ms）；
  ④ 海峡卫视第 1 路 1.6 s 偏慢，同频道候选 `8.138.7.223/tv/migu3.php?id=hxws` 实为 aad.mp4 占位（判假未用），原线保留；
  ⑤ 首轮 36 条失败里 35 条（国际台整组 connect_error、hrtv 等）低并发复测全部恢复，一条没删是假死；
  浙江 `l.cztvcloud.com` 晚间高峰少量分片拉不到照旧留观不删。抽查两轮（seed 20261223 / 20261224）均 19/20 = 95%。
  翡翠台第 1 路 `indevs fct` 复核仍 200 / 1080p25（分片 4.26 MB）。
- **换源记录（2026-12-18 06:00 早间全量轮）**：清缓存全量重测 29,144 个唯一地址 → 可拉 5,405（首轮 3,205 + 3 轮重试）。
  与 12-17 19:00 版相比 318 条 URL 不变、142 条删除/换掉、135 条新增，主要变化：
  ① 央视整组随 LiuQ780 今晨（05:31 CST，列表头「更新时间 2026-12-18 03:40:41」）最新列表换到
  `61.138.99.166:1080` / `60.220.167.141:9003` / `221.221.137.78:9000` 一系；`CCTV文化精品` 的唯一源
  `live.264788.xyz` 连接失败，整台暂缺（央视 39→38 条 / 21→20 频道）；
  ② 掉台：东森戏剧台（`easy747` 401）、东森电影台（`hrtv` 分片失败）、RTHK普通话台、BBC One（`cdn-redge` 连接失败）、
  TRT World、CNN Headline News、康巴卫视（ttfb 3,085 ms 超阈值）、东莞新闻综合、兵器科技、嘉兴新闻综合、
  太谷新闻综合、新沂生活、武进新闻/生活、永昌综合、沐川综合；
  ③ 回归 / 新增：中天综合台、卫视中文台、凤凰香港台、人间卫视、九台综合、广西国际、延边-2 / 延边2、
  敦化一套、德惠综合、句容党建、嘉峪关综合、天祝综合、平遥新闻综合、津南一套、广德生活、嵊泗综合、
  浙江民生休闲、浙江留学等；台视新闻台并入台视新闻、好消息二台并入好消息电视台、浙江经济生活并入浙江经济；
  ④ 港澳台新增台湾台视新闻 / 4gtv 等线路，同时 浙江 `l.cztvcloud.com` 早间 58 条全在线（昨晚 9 条晚间高峰
  已恢复，未删未换是对的）；`play.kankanlive.com` 的永昌综合仍拉不到（variant_fail）掉台，嘉峪关综合 / 天祝综合 /
  张掖新闻综合在（张掖 2,645 ms 偏慢）；
  ⑤ 白名单 8 条第 1 路全在位（翡翠台 `indevs fct` 复核 200 / 1080p25 / 4.26 Mbps；wnhhh 今晨给翡翠台第 2 路
  `218.13.139.26:9901`、明珠台 18180、凤凰中文/资讯 8445、TVB Plus/无线新闻 douyincdn），均未参与比较替换。
  抽查 20 条（跳过央视组与白名单第 1 路）20/20 = 100%。
- **换源记录（2026-12-17 19:00 晚间检查换源轮）**：460 条逐条重测 → 首轮可拉 389 / 非标端口 38 / 失败 33，
  低并发复测 202 条后 可拉 407 / 非标端口 38 / 失效 15。换 1 条（甘肃卫视第 2 路 8.138.7.223 → GITV `G_GANSU-HQ`），
  删 0 条。首轮判死的 hrtv 东森洋片 / 纬来电影 / 东森电影、ViuTVsix `cdn.qd.je`、甘肃 423 复测全部恢复；
  永昌综合 `kankanlive` 子列表拉不到留观；浙江 `l.cztvcloud.com` 58 条里 9 条晚间高峰照旧留观不删。
  抽查两轮 17/20、15/20（未过的基本都是浙江晚高峰 CDN）。翡翠台第 1 路 `indevs fct` 复核仍 200 / 1080p25。
- **换源记录（2026-12-17 06:00 早间全量轮）**：清缓存全量重测 26,310 个唯一地址 → 可拉 4,704。
  与 12-16 19:00 版相比 259 条不变、181 条删除、201 条新增，主要变化：
  ① 央视整组随 LiuQ780 最新列表换到 `221.221.137.78:9000` / `60.220.167.141:9003` 一系，
  并补回 CCTV-16 第 2 路、新增 CCTV-8K；
  ② 江苏卫视 / 广东卫视原来的 2023 年点播 `.mp4`（快手上传的老视频）按新规则判为点播，换成 GITV 直播源
  （`G_JIANGSU-HQ` / `G_GUANGDONG-HQ`）；
  ③ 东森戏剧台 → `easy747` 的 TS、东森综合台 → `lskk`（昨晚用的 yang-1989 `ftpux4` / `mtkmzh` 今早也变成
  `#EXT-X-PLAYLIST-TYPE:VOD` + `/__assets/…/seg_00000.bmp` 静态占位）；
  ④ 无线新闻第 2 路用回 `cdn.qd.je`（wnhhh 今早新给的 `cdn.metvbox.stream` 分片 404）；
  ⑤ 港澳台新增 8 个台湾新闻 / 综合台，国际频道补回 BBC One / BBC Two；
  ⑥ 删掉延边卫视误用 `SXxinchang2`（浙江新昌）的那条串台线，该 URL 仍以「新昌休闲影视」的正当名义留在地方台。
  抽查两轮：19/20、20/20。
- **新增的三条判假规则（2026-12-17，写进 `probe()`）**：① 播放列表 / 地址里出现 `nosignal_h264`
  （`epg.pw` 全站占位）；② `#EXT-X-PLAYLIST-TYPE:VOD` 且带 `/__assets/` 或单段静态图
  （`iptv.yang-1989.xyz` 的假直播）；③ 分片或直链是 `.bmp/.svg` 图片、直链是 `.mp4` 点播文件。
  这三类以前都会被误判成「可拉」，12-17 判假 181 条 + 285 条、12-18 判假 171 条占位流 + 279 条点播 mp4。
  另有 build 阶段的串台屏蔽：`延边卫视` 若指到浙江新昌的 `SXxinchang2` 流（上游反复回带），
  只按「频道 + 地址」这一对剔除，不误伤真正叫「新昌休闲影视」的那条。
- **换源记录（2026-12-16 19:00 晚间检查换源轮）**：463 条逐条重测 → 可拉 383 / 非标端口 35 / 失效 45。
  换 12 条（北京、内蒙古卫视与 Arirang / Al Jazeera English / CGTN 法语 5 条慢线或错语种线，
  东森戏剧台 / 中视 / 三立都会 / 三立台湾 / 纬来体育 / 三立新闻 / 东森综合 7 条 epg.pw 断线），
  删 23 条死线（15 条 epg.pw 全站 nosignal 占位、3 条 hrtv 502、4 条 yang-1989 VOD 占位、延边卫视串台线 1 条）。
  浙江 `l.cztvcloud.com` 19 条晚间高峰限流照旧留观不删；抽查 20 条 19/20 = 95%。
- **换源记录（2026-12-13 19:00 晚间巡检换源轮）**：把成品里的 458 条线路逐条云端重测
  （先 `--conc 24`，失败与 >1000 ms 的再用 `--conc 6` 复测）：**可拉 422 条、无法判定 4 条
  （国内非标端口）、失效 32 条**。失效集中在 `epg.pw/stream/*`（26 条挂）和
  `128.14.206.166/*/ztxw.flv`（404）等；`iptv.yang-1989.xyz` 的 15 条其实是双栈域名、
  测速机没有 IPv6 出口造成的假超时，探测改强制 IPv4 后全部恢复（TTFB 0.1–0.4 s），**未替换**。
  实际改动：**29 条换源（17 条失效 + 12 条首路偏慢换快）+ 16 条死链删除**，总条数 458 → 442、频道 274 → 268。
  香港/台湾各有几台（中天亚洲台、三立台湾台、纬来综合台）上游所有源同时失效、无替补，暂缺；
  其余受影响频道都换到了可用源（东森系列、纬来体育、八大、中视、台视、民视系列、
  东方卫视、CCTV-16、金鹰卡通等），新换的 29 条复测全部通过。
- **新源对比（2026-12-13 19:00，本人发来两个源要求「取长补短」）**：
  - `LiuQ780/m3utv`（`iptv.m3u8`）：4,473 条 / 4,413 个唯一地址，其中 1,291 条走国内非标端口
    （808 / 8081 / 9003 / 9000 / 1935 / 998 / 8000 等，和 wnhhh 那批国内直连同类），
    云端能测的 3,122 条里通过 1,157 条（37%）。与现有主力**同频道可测源只有 8 个，且没有一条更快
    （最接近的 BBC Two 807 ms vs 964 ms 未达替换阈值）**；它的价值在 60 个已有频道的国内直连备用
    （深圳卫视、CCTV-1/5/6/7/8/9/12、湖南/浙江/江苏/山东/东方/北京等），已挑 **106 条**
    （每台 2 条、不同主机）放进 `iptv-unverified.m3u` 备用池，未动主力。
  - `sting2k1/iptv-aggregator` 的 `IPTV_Nodes/CCSH.m3u`：4,830 条 / 4,737 个唯一地址，其中
    **4,267 条与已有的 `CCSH/IPTV/live.m3u` 完全重合**（同一个 CCSH 池的镜像），新增 510 条、
    可测 367 条、通过 22 条；这 22 条都是我们没收的县级台或点播剧（梨园、苏州新闻综合、邯郸公共、
    双流综合等），没有比现有主力更快更稳的；143 条非标端口里只有 1 个频道与现有重合。
    **结论：作为镜像上游收录、本轮不换源。**
- **港台第 1 路（2026-12-13 11:55 / 15:15）**：按本人选择，明珠台 / 凤凰中文 / 凤凰资讯 /
  TVB Plus / 无线新闻台 改用 wnhhh 的国内直连源作第 1 路（详见上一节），原测通线路留作第 2 路；
  翡翠台按本人指定改为 indevs 的 `cdn3.indevs.in/stream/live/hlt/` 作第 1 路
  （云端验证 200 + 1080p50，分片 4.6 MB 可拉，TTFB ≈ 0.1 s；该入口 2026-12-15 19:00 起 404，
  19:45 已按本人同意换成同服务商新入口 `https://cdn3.indevs.in/stream/tvb/fct/`）。
- 因此：**除央视那 40 条（含 34 条 LiuQ780 国内直连）与港台白名单那 8 条的第 1 路外，主力文件里的每一条都是在本次云端实测中真拉到流分片的**；
  备用池里的则是「大概率国内可用、但本次无法验证」，建议在电视上试过再删。

## 上游仓库（致谢）

★ = 仓库主人 GitHub 加星的活跃源，本次全部纳入搜集与测速。

| 仓库 | ★ | 最近推送 | 抓取文件数 |
|---|---|---|---|
| [best-fan/iptv-sources](https://github.com/best-fan/iptv-sources) | ★ | 2026-12-25 | 3 |
| [CCSH/IPTV](https://github.com/CCSH/IPTV) | ★ | 2026-12-25 | 2 |
| [cyccdma-jim/cinema-config](https://github.com/cyccdma-jim/cinema-config) | ★ | 2026-12-25 | 2 |
| [dickens0904/crab-tv-live](https://github.com/dickens0904/crab-tv-live) | ★ | 2026-12-25 | 2 |
| [doulinwan/aptv-live](https://github.com/doulinwan/aptv-live) | ★ | 2026-12-21 | 3 |
| [fanmingming/live](https://github.com/fanmingming/live) | ★ | 2026-12-25 | 3 |
| [hujingguang/ChinaIPTV](https://github.com/hujingguang/ChinaIPTV) | ★ | 2026-12-25 | 8 |
| [iptv-org/iptv](https://github.com/iptv-org/iptv) |   | 2026-12-25 | 17 |
| [kakaxi-1/IPTV](https://github.com/kakaxi-1/IPTV) | ★ | 2026-12-25 | 3 |
| [kf129378/iptv-playlist](https://github.com/kf129378/iptv-playlist) | ★ | 2026-12-25 | 6 |
| [kimwang1978/collect-txt](https://github.com/kimwang1978/collect-txt) | ★ | 2026-12-25 | 1 |
| [LiuQ780/m3utv](https://github.com/LiuQ780/m3utv) |   | 2026-12-25 | 1 |
| [losaikit0923-cyber/mylist.m3u](https://github.com/losaikit0923-cyber/mylist.m3u) | ★ | 2026-12-25 | 3 |
| [Metruee/IPTV4self](https://github.com/Metruee/IPTV4self) | ★ | 2026-12-25 | 2 |
| [NotYoungLang/tvbox-live-simple](https://github.com/NotYoungLang/tvbox-live-simple) | ★ | 2026-12-25 | 1 |
| [raymondchanzip-cell/IPTV-Auto-Update](https://github.com/raymondchanzip-cell/IPTV-Auto-Update) | ★ | 2026-12-25 | 1 |
| [sting2k1/iptv-aggregator](https://github.com/sting2k1/iptv-aggregator) |   | 2026-12-25 | 1 |
| [suxuang/myIPTV](https://github.com/suxuang/myIPTV) | ★ | 2026-12-10 | 3 |
| [svefnz/IPTVN](https://github.com/svefnz/IPTVN) | ★ | 2026-12-25 | 3 |
| [tinyproductlab/yimu-m3u-auto](https://github.com/tinyproductlab/yimu-m3u-auto) | ★ | 2026-12-25 | 2 |
| [Titancar98/hk-iptv](https://github.com/Titancar98/hk-iptv) | ★ | 2026-12-25 | 4 |
| [vbskycn/iptv](https://github.com/vbskycn/iptv) | ★ | 2026-12-25 | 3 |
| [will2w/auto-m3u](https://github.com/will2w/auto-m3u) | ★ | 2026-12-25 | 1 |
| [wnhhh/iptv-list](https://github.com/wnhhh/iptv-list) | ★ | 2026-12-25 | 2 |
| [yy-niuma/live-tv](https://github.com/yy-niuma/live-tv) | ★ | 2026-12-25 | 2 |

### 其他参考

- [iptvs.hacks.tools](https://iptvs.hacks.tools/)（用户推荐的全球直播源搜索站）：
  页面有 Cloudflare 人机校验，脚本抓不到批量文件；其分类预览给出的订阅文件放在
  `live.hacks.tools`。抽查发现该站 `#EXTINF` 频道名与流并不一一对应（如标着
  Animax(HK) 的其实是 cctv-5），质量参差，**故未并入自动测速**，仅供人工参考。
  已核对可用的一个分类订阅：`https://live.hacks.tools/tv/ipv4/categories/hong_kong.m3u`
  （香港频道，需浏览器/播放器能过 CF）。其余分类地址按其站内「预览」按钮给出的
  `iptv.hacks.tools/domestic/IPv4 直播源/category/<分类名>/m3u` 形式取。

## 自动更新（脚本）

```bash
python3 scripts/fetch_sources.py          # 刷新 sources.json 并下载全部上游
python3 scripts/test_streams.py --stage probe --conc 60   # 实测（可断点续跑）
python3 scripts/test_streams.py --stage build             # 生成 dist/（末尾自动套港台白名单 + 央视 LiuQ780）
python3 scripts/test_streams.py --stage priority          # 只补港台 / 央视白名单，不重测（幂等）
python3 scripts/compare_wnhhh.py probe                    # 与 wnhhh/iptv-list 同轮对比
python3 scripts/compare_wnhhh.py report                   # 逐台对比结论
```

- `sources.json` 是唯一上游清单，加/减源只改这里（含 star 标记、最近推送时间）。
- 探测结果缓存在 `work/results.json`，中断后再跑会跳过已测条目；
  `--retry-failed` 只重试瞬时失败（连接/超时），最多 3 轮。
- 生成过 EPG 头：`x-tvg-url="https://live.fanmingming.cn/e.xml"`（央视/卫视节目单）。

## 免责声明

所有直播源均来自互联网公开分享的上游仓库，本仓库只做聚合、去重、测速与整理，
不存储、不转码、不分发任何流媒体内容。源站随时可能失效或变更，请自行判断合规使用。
