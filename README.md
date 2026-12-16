# liyihua327-cool · 每日实测 IPTV 直播源

> 自动搜集 GitHub 上近期活跃维护的公开直播源，逐条本地实测延迟与可播放性，
> 只保留真正拉得动流的线路，按 **央视 → 地方台 → 港澳台 → 国际频道 → 其他** 五组顺序输出。
> （2026-12-13 19:42 起按本人要求由原来的「中国大陆 / 港澳台 / 国际频道」三分类改为这五组，
> 线路一条没增没减，只是重新分组、重新排序。）

- **本次生成时间**：2026-12-16 19:00 **晚间检查换源轮**（Asia/Shanghai；在 06:00 早间成品 463 条 / 279 频道的
  基线上，重抓全部上游 79 个文件 → 对现有 463 条线路逐条云端重测（并发 24，失败与 >1000 ms 的 193 条
  用并发 6 复测）→ 只替换 / 删除需要动的线路，不重跑全量 build，其余条目与五分组顺序逐字节不变）
- **上游**：25 个 GitHub 仓库 / 79 个播放列表（其中 22 个是仓库主人加星的活跃源），本次 79 个文件**全部下载成功**（12.9 MB）
- **本轮晚间重测（463 条）**：首轮可拉 362 / 非标端口 35 / 失败 66；低并发复测 193 条后
  **可拉 383 / 非标端口 35 / 失效 45**
- **抽查**：随机 20 条（跳过 8 条港台白名单第 1 路与央视 LiuQ780 线路）重新探测 → **19/20 = 95%**
  （唯一未过是浙江晚高峰的 `l.cztvcloud.com` 上虞新商都）
- **与上一版对比**（2026-12-16 06:57：463 条 / 279 频道）：**440 条 / 278 个频道**
  （线路 −23、频道 −1，**没有触发任何告警**）
- **各组变化**：央视 37 条 / 20 频道不变；地方台 232 → **230 条**（138 频道不变）；
  港澳台 150 → **132 条 / 96 → 95 频道**（东森电影台两路都是 epg.pw 断线、无可用替补，暂缺）；
  国际频道 44 → **41 条**（25 频道不变）
- **换源 12 条**：北京卫视（2771→GITV 622 ms）、内蒙古卫视（1700→GITV 687 ms）、
  Al Jazeera English（1075 ms 的 AJA 阿语流→同 CDN 的 AJE 英语流 242–398 ms）、
  Arirang TV（1740→1gch 518 ms）、CGTN 法语（yang-1989 占位→CGTN 官方法语直链 388 ms）、
  东森戏剧台（→ yang-1989 ftpux4 实流）、中视（→ ottlive）、三立都会台 / 三立台湾台 / 纬来体育台 /
  三立新闻台（→ lskk）、东森综合台（→ yang-1989 mtkmzh 实流）
- **删除 23 条死线**：`epg.pw` 全站转为 nosignal 占位（15 条）、`hrtv.118138.88.xyz` 502 / 分片失败（3 条）、
  yang-1989 VOD 占位线（4 条：TVB Plus 第 2 路、CGTN 俄语 / 纪录 / 英）、延边卫视串台线 SXxinchang2（1 条）
- **发现两类假「通过」**：晚上 `epg.pw` 全部线路改成指向 `files4.ott.pm/.../nosignal_h264` 的占位流；
  `iptv.yang-1989.xyz` 部分线路返回 `#EXT-X-PLAYLIST-TYPE:VOD` + `/__assets/.../seg_00000.bmp` 单张静态占位图。
  两者能通过原 probe，但不是直播；已按死线处理（能换的 12 条换源，其余删）
- **浙江县级台 CDN 晚间高峰依旧**：`l.cztvcloud.com` 19 条分片拉不到（播放列表正常），
  与 12-14 / 12-15 19:00 同一模式，**一条没删没换**，等明早 06:00 复核
- **白名单 8 条第 1 路逐条核对在位、未参与比较替换**：翡翠台 `indevs fct`（fixed，402 ms）→ `jade.flv` → `cdn.qd.je`；
  明珠台 → `112.92.129.96:9898`（非标端口）；凤凰中文 `8445`（非标端口）；
  凤凰资讯 `43.152.224.209/qctv.fengshows.cn/live/0701pin72.flv`（flv 活流）；
  TVB Plus / 无线新闻 douyincdn；新唐人亚太 aplive200（318 ms）、美东 HD-NY（仍在亚太台下一行）
- **央视 37 条 / 20 频道**：仍是 LiuQ780 国内直连（第 1 路 `61.138.99.166:1080`、第 2 路 `110.72.79.28:808`），
  云端一条都测不了，按规则不参与淘汰与替换

## 文件说明

| 文件 | 内容 | 条目 |
|---|---|---|
| `liyihua327-cool.m3u` | **主文件**：全部测通线路，按 央视 → 地方台 → 港澳台 → 国际频道 → 其他 五组排列 | 440 |
| `liyihua327-cool.txt` | 主文件的 TXT 版（TVBox / 影视仓直接导入，`#genre#` 分组同上） | 440 |
| `iptv-cn.m3u` | 仅中国大陆（同一文件内先 央视 37 条、再 地方台 230 条） | 267 |
| `iptv-hktw.m3u` | 仅港澳台 | 132 |
| `iptv-intl.m3u` | 仅国际频道（CNN / BBC / NHK 等） | 41 |
| `iptv-all.m3u` / `iptv-all.txt` | 与主文件内容一致（兼容旧文件名） | 440 |
| `iptv-unverified.m3u` | 备用池：云端测不通、但国内网络有机会可用的源（已去掉提到央视主力的线路，分组标签同五组） | 939 |

### 分组口径（2026-12-13 19:42 起）

| 顺序 | 分组 | 内容 | 当前 |
|---|---|---|---|
| 1 | `央视` | CCTV 系（CCTV-1 ~ 17、CCTV-4K、CCTV-5+，以及带 CCTV 名头的付费频道）；线路全部来自 `LiuQ780/m3utv`，组内按台号排 | 20 频道 / 37 条 |
| 2 | `地方台` | 各省卫视（含金鹰卡通、卡酷少儿、哈哈炫动等上星频道）+ 各省市地方频道；组内卫视排前面 | 138 频道 / 230 条 |
| 3 | `港澳台` | 香港、澳门、台湾频道（含 8 个白名单台，第 1 路国内直连 / 官方直链优先） | 95 频道 / 132 条 |
| 4 | `国际频道` | CNN、BBC、NHK、Arirang、TRT World 等，以及 CGTN 英/纪录/法/西/俄/阿 | 25 频道 / 41 条 |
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

**央视（20 个频道 / 37 条线路）** —— 2026-12-13 20:05 起整组改用 `LiuQ780/m3utv` 的对应频道
- CCTV-1 ~ CCTV-15、CCTV-5+ 体育赛事：每台 2 条，全部是 LiuQ780 里的国内 IPTV 直连
  （2026-12-16 这一版第 1 路多为 `61.138.99.166:1080`、第 2 路 `110.72.79.28:808`，
  取不同 IP 段、跨运营商）
- CCTV-16 奥林匹克：今天 LiuQ780 只给了 1 条（`221.221.137.78:8000`），所以央视组 37 条（上一版 38 条）。
- CCTV-17：LiuQ780 里没有这个台，保留原来的 2 条云端测通线路。
- CCTV-4K 超高清：LiuQ780 里没有 4K，用云端实测通过的上游补 1 条。
- CCTV文化精品：LiuQ780 里没有，保留原来的 1 条（云端实测 1,910 ms 可拉）。
- CCTV-8K：两边的源里都没有，暂无。

**地方台（138 个频道 / 230 条线路）**
- 上星台 43 个：湖南、浙江、江苏、东方、北京、广东、深圳、山东、安徽、湖北、四川、
  河南、河北、江西、辽宁、黑龙江、吉林、陕西、山西、广西、云南、贵州、甘肃、
  青海、宁夏、新疆、西藏、内蒙古、海南、东南、重庆、厦门、海峡、兵团、延边、
  农林、三沙、康巴、安多、人间，以及金鹰卡通、卡酷少儿、哈哈炫动
- 省市地方台 95 个：北京新闻、广东珠江、广州综合/新闻、哈尔滨系列、南京系列、
  浙江各市县台（浙江经视、浙江民生、浙江钱江、余姚、永嘉、洞头……）、吉林各县市台、
  福州/苏州等区县台等（本期新增南宁影视娱乐、南宁都市生活、广西国际、德惠、敦化、
  汪清、汾西、延边-2 等；浙江台名沿用上游的完整名：浙江经视 / 浙江新闻 / 浙江经济 /
  浙江民生 / 浙江钱江都市等）

**港澳台（95 个频道 / 132 条线路）**
- 香港：TVB 翡翠台、明珠台、无线新闻台、TVB Plus、TVB 娱乐新闻台、
  凤凰卫视中文台 / 资讯台 / 香港台、ViuTV、ViuTVsix、HOY TV(77) / HOY IBC(76)、
  RTHK 31/32/33/34、TVBS 亚洲台
- 澳门：澳视澳门、澳视澳門台、澳门莲花
- 台湾：中天新闻/综合/娱乐/亚洲、东森新闻/财经/综合/戏剧/电影/洋片/幼幼/美洲/超視美洲/中國台、
  三立新闻/iNEWS/台湾/都会/综合、民视新闻/无线/台湾/影剧/综艺/旅游/第一、
  台视/台视新闻/台視財經、中视/中视新闻/中视菁采/中視菁采、华视/华视新闻、公视、
  TVBS 新闻/欢乐/歡樂、八大娱乐/综合/综艺、寰宇新闻/寰宇新闻台湾/寰宇新聞台灣、
  纬来体育/日本/电影/育乐/综合、卫视中文台、大爱、好消息/好消息二台、非凡商業台、
  新唐人亚太台、新唐人美东（纽约版 1080p）、靖天系列、KLT-靖天国际
  　（12-16 晚：东森电影台两路都是 epg.pw 断线、无可用替补，暂缺；
  三立新闻台 / 三立台湾台 / 三立都会台 / 纬来体育台改走 lskk，东森戏剧台 / 东森综合台改走 yang-1989 实流，中视第 2 路走 ottlive；
  早间新增的香港卫视、香港C+频道、鏡電視新聞台仍在；
  凤凰香港台与「凤凰卫视香港台」是同一个 `fhhk` 流，上游两个台名，暂列两条、未合并）

**国际频道（25 个频道 / 41 条线路）**
CNN International、CNN Headline、BBC News、NHK World-Japan、
Bloomberg TV、Sky News、Al Jazeera English、DW English、France 24 English、
Euronews、CNA、Arirang TV、TV5Monde、VOA、ABC News Live、CBS News、
NBC News NOW、Fox News、TRT World、CGTN（英/纪录/法/西/俄/阿）
（12-16 晚：CGTN 法语改走 CGTN 官方法语直链，CGTN 俄语 / 纪录 / 英删掉 yang-1989 占位线后官方线升为第 1 路；
BBC Two、RT 仍无可用线路暂缺；BBC News / CNN / NHK / TRT World 仍在。CNBC / MSNBC 此前就已无可用源）

## 港台「国内直连优先」白名单（2026-12-13 起）

云端测速机在美国，只能连 80/443 端口；国内 IPTV 内网 CDN 的港台源都是 9901 / 50085 /
8445 这类非标端口，在这里一律测不了。按本人要求，下面这几个台**以国内直连源作主力第 1 路**，
云端测通的线路保留为第 2 路备用：

| 频道 | 第 1 路（主力） | 备用 |
|---|---|---|
| 翡翠台 (TVB) | **`https://cdn3.indevs.in/stream/tvb/fct/`**（本人实测最流畅；2026-12-15 19:45 旧入口 hlt 404，换成同服务商新入口，写死不被覆盖） | 第 2 路：wnhhh 当天的国内直连（今天取到 `http://128.14.206.166/pull-f5.flive.douyincdn.com/live/jade.flv`）；第 3 路 `https://cdn.qd.je/163189.php?id=fct` |
| 明珠台 (TVB) | `http://112.92.129.96:9898/hls/110/index.m3u8`（wnhhh 2026-12-15 18:33 版给的新地址，非标端口、云端测不了） | 云端最佳 1 条（`cdn.qd.je/163189.php?id=mzt`）；12-15 用的 indevs mzt 仍在备用池 |
| 凤凰卫视中文台 | `http://221.7.175.154:8445/tsfile/live/1020_1.m3u8?key=txiptv&playlive=1&authid=0`（wnhhh 今天改回这一条） | 云端最佳 1 条 |
| 凤凰卫视资讯台 | `http://43.152.224.209/qctv.fengshows.cn/live/0701pin72.flv`（wnhhh 2026-12-16 版新给的地址，80 端口、flv 直链，云端实测可拉） | 云端最佳 1 条（`cdn6.cc.cd/163189/fhzx`）；原 `8445` 的 1021_1 与 `bobohome` 仍在备用池 |
| TVB Plus | `http://128.14.206.166/pull-f5.flive.douyincdn.com/live/tvbp.flv` | 无（原第 2 路 `iptv.yang-1989.xyz/hk/6xf9gt.m3u8` 是 VOD 占位，12-16 晚已删，仅留第 1 路） |
| 无线新闻台 | `http://128.14.206.166/pull-f5.flive.douyincdn.com/live/wxxw.flv` | 云端最佳 1 条 |
| 新唐人亚太台 | **`https://live.ntdtv.com/aplive200/playlist.m3u8`**（官方直链，写死不被覆盖） | 无（只此一条，不挂备用） |
| 新唐人美东 | **`https://ntd02.akamaized.net/HD-NY/index.m3u8`**（官方 HD-NY，1080p，写死不被覆盖） | 无（只此一条，不挂备用） |

- 规则写在 `scripts/test_streams.py`（`HK_TW_PRIORITY`）：每次 build 末尾都会从最新的
  `src/wnhhh__iptv-list__iptv.m3u` 重新取这几个台的地址，无条件置顶为第 1 路，
  不会因为「云端非 80/443 端口测不了」被剔回备用池；wnhhh 哪天不提供就退回写死的地址。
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
  已按 URL 去重。第 1 路取 LiuQ780 自己排在最前的（2026-12-16 这版为 `61.138.99.166:1080/hls/…`），
  第 2 路取列表里第一个**不同 IP 段**的源（`110.72.79.28:808` 等），保证跨运营商。
- **保留的台**：LiuQ780 里没有的 `CCTV-17`（2 条）、`CCTV文化精品`（1 条）原样保留；
  顺手把当时缺的 **`CCTV-4K 超高清`** 用云端实测通过的上游补了 1 条；`CCTV-8K` 两边的源都没有。
  今天 LiuQ780 的 CCTV-16 只有 1 条（`221.221.137.78:8000`），整组 37 条。
- **台标**：用 LiuQ780 自带的 `Jarrey/iptv_logo`（走 `ghfast.top` 代理），顺带修正了原来
  CCTV-1 带着 CCTV15 台标、CCTV-4 带着 CCTV4K 台标这类弄错。
- **规则在脚本里**：`scripts/test_streams.py` 的 `LIUQ_CCTV_TARGETS` + `LIUQ_CCTV_FALLBACK`
  + `enforce_cctv_from_liuq()`。`--stage build` 末尾和 `--stage priority` 都会自动从最新
  `src/LiuQ780__m3utv__iptv.m3u8` 重新取地址；列表挂了或格式变了就退回脚本里写死的 34 条兜底地址。
  这些线路**不进云端淘汰逻辑**，也**不会留在 `iptv-unverified.m3u` 里重复**。
- **限制（重要）**：LiuQ780 的 CCTV 全是国内移动 / 联通 IPTV 内网直连（端口 808 / 9003 / 9000 /
  998 / 1080 / 8088…），美国云的测速机连不出去，**这 37 条里没有一条经过云端实测**（同一原因，
  备用的 100 多条 LiuQ780 源也都没测）。能不能播、快不快，只能在国內家宽的电视上实放验证；
  哪台不行就在 TV 上反馈，改 `LIUQ_CCTV_FALLBACK` 换对应台的第 1 / 2 路（或从 LiuQ780 列表里另挑一条）。

## 测速方法与统计

1. **抓取**：`scripts/fetch_sources.py` 读取 `sources.json`（25 仓库 / 79 文件），
   全部下载到 `src/`，同时记录每个仓库的 `pushed_at`、star 数、License。
2. **解析去重**：`scripts/test_streams.py` 支持 `.m3u` / `.m3u8` / `.txt(#genre#)`，
   按流地址去重（59,000+ → 28,422）。
3. **并发实测**（HTTP 200/206、跟随 301/302）：
   - 记录 **TTFB**（首包时间）；
   - 对 HLS：校验返回体确实是 `#EXTM3U`，若是 master playlist 会继续下钻到
     **子播放列表 → 第一条媒体分片**，确认分片真能拉到数据（排除「假 200 HTML 报错页」）；
   - 对直链（.ts/.flv/.mp4 等）：确认前 32KB 是媒体字节而不是网页；
   - 单条超时 10s（连接 6s），瞬时失败自动重试，最多 3 轮。
4. **筛选**：TTFB ≤ 2500ms 且内容校验通过；同名频道按「延迟 + 带宽 + 是否国内 CDN 特征」
   打分，每台保留最优 2 条；剔除 VOD 轮播（huya/yy/metsou 等）、播放器 .swf 页、
   4K/HEVC 测试片、购物/宗教等噪声频道。

五分组条目数（与 m3u / txt 里的分组一一对应）：

| 顺序 | 分组 | 线路 | 频道 |
|---|---|---|---|
| 1 | 央视 | 37 | 20 |
| 2 | 地方台 | 230 | 138 |
| 3 | 港澳台 | 132 | 95 |
| 4 | 国际频道 | 41 | 25 |
| 5 | 其他 | 0 | 0 |
| | **合计** | **440** | **278** |

实测结果分布（按测速时的地区口径统计：央视 + 地方台 = 中国大陆）：

| 地区 | 线路 | 频道 | TTFB 中位 | 最快 | 最慢 |
|---|---|---|---|---|---|
| 央视（仅 4 条可测） | 37 | 20 | 1,718 ms | 851 ms | 1,763 ms |
| 地方台（212 条可测） | 230 | 138 | 485 ms | 68 ms | 6,176 ms |
| 港澳台（128 条可测） | 132 | 95 | 134 ms | 38 ms | 3,268 ms |
| 国际频道 | 41 | 25 | 255 ms | 36 ms | 1,013 ms |

（以上是 **2026-12-16 19:00 晚间检查换源轮**逐条重测的 TTFB；换上的 12 条取 3 轮验证的最后一轮值。
央视 37 条里 33 条是 LiuQ780 国内直连（808 / 1080 / 9000 / 8088 等非标端口），云端测不了，
1,718 ms 只是剩下 4 条（CCTV-17 ×2、CCTV-4K、CCTV文化精品）的值。
港澳台 132 条里 2 条是国内非标端口（凤凰中文 8445、明珠台 9898），凤凰资讯 flv 与本轮未过的
18 条 `l.cztvcloud.com`（浙江晚高峰，播放列表正常、分片拉不到）无法计入；地方台最慢 6,176 ms 与
港澳台最慢 3,268 ms 也是浙江晚高峰的 cztvcloud 线路。
中位数随并发与到各地的路由波动，本表只用来说明线路活不活，不代表国内秒播体验。）

本轮晚间重测（463 条，并发 24 → 失败 / >1000 ms 的 193 条并发 6 复测）：可拉 383 / 非标端口 35 /
失效 45；首轮 362 可拉。更换 12 条 + 删除 23 条后为 440 条 / 278 频道。
早间全量数据（2026-12-16 06:00，28,422 个唯一地址）见 notes.md。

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
- 因此：**除央视那 37 条（LiuQ780 国内直连）与港台白名单那 8 条的第 1 路外，主力文件里的每一条都是在本次云端实测中真拉到流分片的**；
  备用池里的则是「大概率国内可用、但本次无法验证」，建议在电视上试过再删。

## 上游仓库（致谢）

★ = 仓库主人 GitHub 加星的活跃源，本次全部纳入搜集与测速。

| 仓库 | ★ | 最近推送 | 抓取文件数 |
|---|---|---|---|
| [iptv-org/iptv](https://github.com/iptv-org/iptv) |  | 2026-12-16 | 17 |
| [fanmingming/live](https://github.com/fanmingming/live) | ★ | 2026-12-16 | 3 |
| [vbskycn/iptv](https://github.com/vbskycn/iptv) | ★ | 2026-12-16 | 3 |
| [hujingguang/ChinaIPTV](https://github.com/hujingguang/ChinaIPTV) | ★ | 2026-12-16 | 8 |
| [wnhhh/iptv-list](https://github.com/wnhhh/iptv-list) | ★ | 2026-12-16 | 2 |
| [cyccdma-jim/cinema-config](https://github.com/cyccdma-jim/cinema-config) | ★ | 2026-12-16 | 2 |
| [dickens0904/crab-tv-live](https://github.com/dickens0904/crab-tv-live) | ★ | 2026-12-15 | 2 |
| [Titancar98/hk-iptv](https://github.com/Titancar98/hk-iptv) | ★ | 2026-12-15 | 4 |
| [losaikit0923-cyber/mylist.m3u](https://github.com/losaikit0923-cyber/mylist.m3u) | ★ | 2026-12-14 | 3 |
| [will2w/auto-m3u](https://github.com/will2w/auto-m3u) | ★ | 2026-12-16 | 1 |
| [yy-niuma/live-tv](https://github.com/yy-niuma/live-tv) | ★ | 2026-12-16 | 2 |
| [NotYoungLang/tvbox-live-simple](https://github.com/NotYoungLang/tvbox-live-simple) | ★ | 2026-12-16 | 1 |
| [raymondchanzip-cell/IPTV-Auto-Update](https://github.com/raymondchanzip-cell/IPTV-Auto-Update) | ★ | 2026-12-16 | 1 |
| [tinyproductlab/yimu-m3u-auto](https://github.com/tinyproductlab/yimu-m3u-auto) | ★ | 2026-12-16 | 2 |
| [kf129378/iptv-playlist](https://github.com/kf129378/iptv-playlist) | ★ | 2026-12-16 | 6 |
| [doulinwan/aptv-live](https://github.com/doulinwan/aptv-live) | ★ | 2026-12-16 | 3 |
| [best-fan/iptv-sources](https://github.com/best-fan/iptv-sources) | ★ | 2026-12-15 | 3 |
| [CCSH/IPTV](https://github.com/CCSH/IPTV) | ★ | 2026-12-16 | 2 |
| [kakaxi-1/IPTV](https://github.com/kakaxi-1/IPTV) | ★ | 2026-12-16 | 3 |
| [kimwang1978/collect-txt](https://github.com/kimwang1978/collect-txt) | ★ | 2026-12-16 | 1 |
| [svefnz/IPTVN](https://github.com/svefnz/IPTVN) | ★ | 2026-12-16 | 3 |
| [suxuang/myIPTV](https://github.com/suxuang/myIPTV) | ★ | 2026-12-10 | 3 |
| [sting2k1/iptv-aggregator](https://github.com/sting2k1/iptv-aggregator) |  | 2026-12-16 | 1 |
| [LiuQ780/m3utv](https://github.com/LiuQ780/m3utv) |  | 2026-12-16 | 1 |
| [Metruee/IPTV4self](https://github.com/Metruee/IPTV4self) | ★ | 2026-12-16 | 2 |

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
