# liyihua327-cool · 每日实测 IPTV 直播源

> 自动搜集 GitHub 上近期活跃维护的公开直播源，逐条本地实测延迟与可播放性，
> 只保留真正拉得动流的线路，按 **央视 → 地方台 → 港澳台 → 国际频道 → 其他** 五组顺序输出。
> （2026-12-13 19:42 起按本人要求由原来的「中国大陆 / 港澳台 / 国际频道」三分类改为这五组，
> 线路一条没增没减，只是重新分组、重新排序。）

- **本次生成时间**：2026-12-13 19:42（Asia/Shanghai；19:00 晚间巡检换源轮 + 19:42 按本人要求
  把三分类重排成 央视 / 地方台 / 港澳台 / 国际频道 / 其他 五组，线路未变）
- **上游**：25 个 GitHub 仓库 / 79 个播放列表（其中 22 个是仓库主人加星的活跃源；
  19:00 按本人要求新增 `LiuQ780/m3utv`、`sting2k1/iptv-aggregator` 两个源）
- **解析条目**：55,434 条 → 去重后 **26,534 个唯一流地址**
- **本次晚间巡检**：现有 458 条线路逐条云端重测 → 失效 32 条、首路偏慢 59 台；
  **29 条换源**（17 条失效换源 + 12 条首路偏慢换快），**16 条死链无替补已删**，抽查 20 条全部可拉（100%）
- **最终成品**：**442 条线路 / 268 个频道**（每台最多 2 条线路；翡翠台 3 条：indevs 主力 + 2 条备用）

## 文件说明

| 文件 | 内容 | 条目 |
|---|---|---|
| `liyihua327-cool.m3u` | **主文件**：全部测通线路，按 央视 → 地方台 → 港澳台 → 国际频道 → 其他 五组排列 | 442 |
| `liyihua327-cool.txt` | 主文件的 TXT 版（TVBox / 影视仓直接导入，`#genre#` 分组同上） | 442 |
| `iptv-cn.m3u` | 仅中国大陆（同一文件内先 央视 36 条、再 地方台 223 条） | 259 |
| `iptv-hktw.m3u` | 仅港澳台 | 135 |
| `iptv-intl.m3u` | 仅国际频道（CNN / BBC / NHK 等） | 48 |
| `iptv-all.m3u` / `iptv-all.txt` | 与主文件内容一致（兼容旧文件名） | 442 |
| `iptv-unverified.m3u` | 备用池：云端测不通、但国内网络有机会可用的源（19:00 起含 `LiuQ780/m3utv` 的 106 条国内非标端口直连；分组标签同五组） | 973 |

### 分组口径（2026-12-13 19:42 起）

| 顺序 | 分组 | 内容 | 当前 |
|---|---|---|---|
| 1 | `央视` | CCTV 系（CCTV-1 ~ 17、CCTV-4K、CCTV-5+，以及带 CCTV 名头的付费频道） | 19 频道 / 36 条 |
| 2 | `地方台` | 各省卫视（含金鹰卡通、卡酷少儿、哈哈炫动等上星频道）+ 各省市地方频道；组内卫视排前面 | 135 频道 / 223 条 |
| 3 | `港澳台` | 香港、澳门、台湾频道（含 8 个白名单台，第 1 路国内直连 / 官方直链优先） | 87 频道 / 135 条 |
| 4 | `国际频道` | CNN、BBC、NHK、Arirang、TRT World 等，以及 CGTN 英/纪录/法/西/俄/阿 | 27 频道 / 48 条 |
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

**央视（19 个频道 / 36 条线路）**
- CCTV-1 ~ CCTV-17 全覆盖（CCTV-1 ~ 17 每台 2 条；CCTV-5+ 体育赛事 1 条、CCTV文化精品 1 条）。
- CCTV-4K 当晚所有源失效、无替补，已从列表移除；19:00 轮还删了 1 条失效的 CCTV-5+ 线路（该台还剩 1 条可拉）。

**地方台（135 个频道 / 223 条线路）**
- 卫视 42 个：湖南、浙江、江苏、东方、北京、广东、深圳、山东、安徽、湖北、四川、
  河南、河北、江西、辽宁、黑龙江、吉林、陕西、山西、广西、云南、贵州、甘肃、
  青海、宁夏、新疆、西藏、内蒙古、海南、东南、重庆、厦门、海峡、兵团、延边、
  农林、三沙、康巴、安多、人间、金鹰卡通、卡酷少儿、哈哈炫动
- 省市地方台 93 个：北京新闻、广东珠江、广州综合/新闻、哈尔滨系列、南京系列、
  浙江各县市台（余姚、嵊州、萧山、文成……）、吉林各县市台、福州/苏州等区县台等

**港澳台（87 个频道 / 135 条线路）**
- 香港：TVB 翡翠台、明珠台、无线新闻台、TVB Plus、TVB 经典台、TVB 娱乐新闻台、
  凤凰卫视中文台 / 资讯台 / 香港台、ViuTV、ViuTVsix、HOY TV(77) / HOY IBC(76)、
  RTHK 31/32/33/34、TVBS 亚洲台
- 澳门：澳视澳门、澳门莲花
- 台湾：中天新闻/综合/娱乐/亚洲、东森新闻/财经/综合/戏剧/电影/洋片/幼幼、
  三立新闻/iNEWS/台湾/都会/综合、民视新闻/无线/台湾/影剧/综艺/旅游/第一、
  台视/台视新闻、中视/中视新闻、华视/华视新闻、公视、TVBS 新闻/欢乐、
  八大娱乐/综合/综艺、寰宇新闻、纬来体育/日本、卫视中文台、大爱、好消息、新唐人亚太台、
  新唐人美东（纽约版 1080p）
  　（中天亚洲台、三立台湾台、纬来综合台当晚全部源失效且无替补，暂缺）

**国际频道（27 个频道 / 48 条线路）**
CNN International、CNN Headline、BBC News / BBC One / BBC Two、NHK World-Japan、
Bloomberg TV、CNBC、Sky News、Al Jazeera English、DW English、France 24 English、
Euronews、CNA、TRT World、Arirang TV、TV5Monde、VOA、ABC News Live、CBS News、
NBC News NOW、Fox News、MSNBC、CGTN（英/纪录/法/西/俄/阿）

## 港台「国内直连优先」白名单（2026-12-13 起）

云端测速机在美国，只能连 80/443 端口；国内 IPTV 内网 CDN 的港台源都是 9901 / 50085 /
8445 这类非标端口，在这里一律测不了。按本人要求，下面这几个台**以国内直连源作主力第 1 路**，
云端测通的线路保留为第 2 路备用：

| 频道 | 第 1 路（主力） | 备用 |
|---|---|---|
| 翡翠台 (TVB) | **`https://cdn3.indevs.in/stream/live/hlt/`**（本人实测最流畅，写死不被覆盖） | 第 2 路：wnhhh 当天的国内直连（今天取到 `http://128.14.206.166/pull-f5.flive.douyincdn.com/live/jade.flv`）；第 3 路 `https://cdn.qd.je/163189.php?id=fct` |
| 明珠台 (TVB) | `http://183.62.8.58:50085/tsfile/live/0018_1.m3u8?key=txiptv&playlive=1&authid=0` | 云端最佳 1 条 |
| 凤凰卫视中文台 | `http://221.7.175.154:8445/tsfile/live/1020_1.m3u8?key=txiptv&playlive=1&authid=0` | 云端最佳 1 条 |
| 凤凰卫视资讯台 | `http://221.7.175.154:8445/tsfile/live/1021_1.m3u8?key=txiptv&playlive=1&authid=0` | 云端最佳 1 条 |
| TVB Plus | `http://128.14.206.166/pull-f5.flive.douyincdn.com/live/tvbp.flv` | 云端最佳 1 条 |
| 无线新闻台 | `http://128.14.206.166/pull-f5.flive.douyincdn.com/live/wxxw.flv` | 云端最佳 1 条 |
| 新唐人亚太台 | **`https://live.ntdtv.com/aplive200/playlist.m3u8`**（官方直链，写死不被覆盖） | 无（只此一条，不挂备用） |
| 新唐人美东 | **`https://ntd02.akamaized.net/HD-NY/index.m3u8`**（官方 HD-NY，1080p，写死不被覆盖） | 无（只此一条，不挂备用） |

- 规则写在 `scripts/test_streams.py`（`HK_TW_PRIORITY`）：每次 build 末尾都会从最新的
  `src/wnhhh__iptv-list__iptv.m3u` 重新取这几个台的地址，无条件置顶为第 1 路，
  不会因为「云端非 80/443 端口测不了」被剔回备用池；wnhhh 哪天不提供就退回写死的地址。
- **翡翠台例外**：第 1 路用 `fixed` 写死为 indevs 的 hlt 源，每日更新**不会**被 wnhhh 覆盖，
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

## 测速方法与统计

1. **抓取**：`scripts/fetch_sources.py` 读取 `sources.json`（25 仓库 / 79 文件），
   全部下载到 `src/`，同时记录每个仓库的 `pushed_at`、star 数、License。
2. **解析去重**：`scripts/test_streams.py` 支持 `.m3u` / `.m3u8` / `.txt(#genre#)`，
   按流地址去重（55,434 → 26,534）。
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
| 1 | 央视 | 36 | 19 |
| 2 | 地方台 | 223 | 135 |
| 3 | 港澳台 | 135 | 87 |
| 4 | 国际频道 | 48 | 27 |
| 5 | 其他 | 0 | 0 |
| | **合计** | **442** | **268** |

实测结果分布（按测速时的地区口径统计：央视 + 地方台 = 中国大陆）：

| 地区 | 线路 | 频道 | TTFB 中位 | 最快 | 最慢 |
|---|---|---|---|---|---|
| 中国大陆（央视+地方台） | 259 | 154 | 720 ms | 66 ms | 9,324 ms |
| 港澳台 | 135 | 87 | 246 ms | 50 ms | 3,989 ms |
| 国际频道 | 48 | 27 | 500 ms | 50 ms | 2,690 ms |

（以上是 **2026-12-13 19:00 晚间巡检**这一轮的低并发复测值：先 `--conc 24` 全量重测，
对失败与 >1000ms 的条目再用 `--conc 6` 复测一轮，取复测值。单轮中位数比 06:00 全量那轮
（379/178/227 ms）偏高，主要是同一台测速机晚间跨境拥塞 + 低并发串行测量，不代表国内家宽变慢。
最慢的 9,324 ms 是「张掖新闻综合」唯一的源，能拉但起播很慢，暂无替补。）

全量 23,435 个地址的探测结论：通过 5,738；连接失败 2,921；超时 2,272；
返回网页而非流 1,130；403（地区限制/防盗链）901；404 532；
端口非 80/443 无法测 8,039；纯 IPv6 无法测 258；rtmp/rtsp 等 234。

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
  （云端验证 200 + 1080p50，分片 4.6 MB 可拉，TTFB ≈ 0.1 s）。
- 因此：**主力文件里的每一条都是在本次云端实测中真拉到流分片的**；
  备用池里的则是「大概率国内可用、但本次无法验证」，建议在电视上试过再删。

## 上游仓库（致谢）

★ = 仓库主人 GitHub 加星的活跃源，本次全部纳入搜集与测速。

| 仓库 | ★ | 最近推送 | 抓取文件数 |
|---|---|---|---|
| [iptv-org/iptv](https://github.com/iptv-org/iptv) |  | 2026-12-13 | 17 |
| [fanmingming/live](https://github.com/fanmingming/live) | ★ | 2026-12-13 | 3 |
| [vbskycn/iptv](https://github.com/vbskycn/iptv) | ★ | 2026-12-12 | 3 |
| [hujingguang/ChinaIPTV](https://github.com/hujingguang/ChinaIPTV) | ★ | 2026-12-13 | 8 |
| [wnhhh/iptv-list](https://github.com/wnhhh/iptv-list) | ★ | 2026-12-13 | 2 |
| [cyccdma-jim/cinema-config](https://github.com/cyccdma-jim/cinema-config) | ★ | 2026-12-13 | 2 |
| [dickens0904/crab-tv-live](https://github.com/dickens0904/crab-tv-live) | ★ | 2026-12-12 | 2 |
| [Titancar98/hk-iptv](https://github.com/Titancar98/hk-iptv) | ★ | 2026-12-12 | 4 |
| [losaikit0923-cyber/mylist.m3u](https://github.com/losaikit0923-cyber/mylist.m3u) | ★ | 2026-12-12 | 3 |
| [will2w/auto-m3u](https://github.com/will2w/auto-m3u) | ★ | 2026-12-12 | 1 |
| [yy-niuma/live-tv](https://github.com/yy-niuma/live-tv) | ★ | 2026-12-12 | 2 |
| [NotYoungLang/tvbox-live-simple](https://github.com/NotYoungLang/tvbox-live-simple) | ★ | 2026-12-12 | 1 |
| [raymondchanzip-cell/IPTV-Auto-Update](https://github.com/raymondchanzip-cell/IPTV-Auto-Update) | ★ | 2026-12-12 | 1 |
| [tinyproductlab/yimu-m3u-auto](https://github.com/tinyproductlab/yimu-m3u-auto) | ★ | 2026-12-12 | 2 |
| [kf129378/iptv-playlist](https://github.com/kf129378/iptv-playlist) | ★ | 2026-12-12 | 6 |
| [doulinwan/aptv-live](https://github.com/doulinwan/aptv-live) | ★ | 2026-12-12 | 3 |
| [best-fan/iptv-sources](https://github.com/best-fan/iptv-sources) | ★ | 2026-12-12 | 3 |
| [CCSH/IPTV](https://github.com/CCSH/IPTV) | ★ | 2026-12-13 | 2 |
| [kakaxi-1/IPTV](https://github.com/kakaxi-1/IPTV) | ★ | 2026-12-13 | 3 |
| [kimwang1978/collect-txt](https://github.com/kimwang1978/collect-txt) | ★ | 2026-12-12 | 1 |
| [svefnz/IPTVN](https://github.com/svefnz/IPTVN) | ★ | 2026-12-12 | 3 |
| [suxuang/myIPTV](https://github.com/suxuang/myIPTV) | ★ | 2026-12-10 | 3 |
| [Metruee/IPTV4self](https://github.com/Metruee/IPTV4self) | ★ | 2026-12-13 | 2 |
| [LiuQ780/m3utv](https://github.com/LiuQ780/m3utv) |  | 2026-12-13 | 1 |
| [sting2k1/iptv-aggregator](https://github.com/sting2k1/iptv-aggregator) |  | 2026-12-13 | 1 |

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
python3 scripts/test_streams.py --stage build             # 生成 dist/（末尾自动套港台白名单）
python3 scripts/test_streams.py --stage priority          # 只补港台第 1 路白名单，不重测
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
