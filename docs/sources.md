# 2025 年 9 月新闻档案与成本审计

核查日 2026-12-14。金额为核查时公开美元标价，未下单、未启用计费。文中区分三种证据。**已探测**仅表示指定文件头或索引返回成功，**文档**表示官方列明能力，**待验**表示尚缺账户、授权或当月实测。媒体数与语种数是各机构自己的不同口径，不能相加或作为全球覆盖率。

## 优先选择

建议先用 GDELT GKG 两条归档流做跨语标题和人物线索检索，Media Cloud 做正文关键词补漏，选定媒体自有档案校准两者遗漏。无 API 密钥时先做 GKG 文件核验与公开档案小样。机构库用于付费墙和地方媒体查漏。CC-NEWS 是网页存档备选，下载整月成本高。Pageviews 只能做注意力对照。

### 已探测的归档

[Python 探测器](../scripts/probe_archives.py)与[逐请求记录](../research/archive_probe_2026-12-14.json)保留 URL、UTC、状态、字节数、修改时间和清单哈希。只对六个 ZIP 发 HEAD，另读了一个 4,363 字节的压缩路径表。

| GKG 文件时间标签 | 英文流字节 | 跨语流字节 |
|---|---:|---:|
| 09-01 00:00 | 3,374,764 | 3,643,346 |
| 09-15 12:00 | 6,108,619 | 12,745,354 |
| 09-30 23:45 | 5,826,811 | 5,362,874 |

六次均 HTTP 200。按 15 分钟间隔，9 月理论上每流 2,880 个时隙。仅用三对大小的均值粗算约 36 GB 压缩量，两流合计，不含缓冲日。时点非随机，不能视为实际总量或置信区间。采购存储前用清单逐项求和。另查 [CC-NEWS 当月路径表](https://data.commoncrawl.org/crawl-data/CC-NEWS/2025/09/warc.paths.gz)，556 个不同 WARC 路径，文件名日期覆盖 30 天。文件数、时隙数都不等同新闻数、独立媒体数或合格纪念数。未解压新闻、验证正文或抽查文章召回。

### 公开与学术渠道

| 来源与核验链接 | 时间、语言与内容 | 接口、成本和限制 |
|---|---|---|
| [GDELT 2.0 说明](https://blog.gdeltproject.org/gdelt-2-0-our-global-world-in-realtime/) · [数据页](https://www.gdeltproject.org/data.html) | 2015-02-19 起，15 分钟批次。官方启动时称实时翻译 65 种语言，另有英文流。2025 实际各语种曝光待量化 | 公开文件，无需密钥。按[英文](https://data.gdeltproject.org/gdeltv2/masterfilelist.txt)及[跨语](https://data.gdeltproject.org/gdeltv2/masterfilelist-translation.txt)清单筛 GKG。无正文授权，计算、流量和存储另计。事件表的行为编码不保证标记纪念性质 |
| [GKG 2.1 字典](https://data.gdeltproject.org/documentation/GDELT-Global_Knowledge_Graph_Codebook-V2.1.pdf) · [标题规则](https://blog.gdeltproject.org/unescaping-article-titles-in-the-gkg-2-0/) | 取 DocumentIdentifier、SourceCommonName、V2Persons、AllNames、TranslationInfo 和 Extras 中的 PAGE_TITLE。2019 年起提供页面标题，非 ASCII 可能转义 | 按字典解析制表符，解 HTML 实体再作 Unicode 标准化。记录缺标题率、误识别、跨语转译。批次时间不能代替媒体首发日，原文也可能已撤下 |
| [分区 GKG](https://blog.gdeltproject.org/announcing-partitioned-gdelt-bigquery-tables/) · [BigQuery 计价](https://cloud.google.com/bigquery/pricing) · [成本控制](https://cloud.google.com/bigquery/docs/best-practices-costs) | 与 GKG 文件属同源，不能算第二次独立捕获。表 gdelt-bq.gdeltv2.gkg_partitioned，先查字段与当月分区 | 文档，未运行。按需分析示例区价每月首 1 TiB 免费，超额约 $6.25/TiB，随地域和账户变。按 _PARTITIONTIME 剪裁、仅选所需列、先 dry run，设 maximum_bytes_billed。LIMIT 不能保证省扫描费 |
| [DOC 2.0 首发](https://blog.gdeltproject.org/gdelt-doc-2-0-api-debuts/) · [2018 更新](https://blog.gdeltproject.org/doc-2-0-updates-1-5-year-searching-and-updated-mobile-interface/) | 早期三个月说法已更新，2018 公告称起点 2017-01-01，非时间线仅取指定区间最后三个月。当前后端可回溯性待验 | 文章列表最多 250 条。此次[单条历史探测](https://api.gdeltproject.org/api/v2/doc/doc?query=anniversary&mode=artlist&maxrecords=1&format=json&startdatetime=20250901000000&enddatetime=20250901235959)链路超时返回 503，不能推论零事件或已取消归档。仅补查，按日/小时及媒体拆分，触顶标截尾 |
| [Media Cloud Search](https://www.mediacloud.org/media-cloud-search) · [FAQ](https://www.mediacloud.org/documentation/faqs) · [Python v4](https://github.com/mediacloud/api-client) | 100 多国的媒体集合，约 20 种语言有搜索处理支持。RSS、站点地图，单源仅从开始采集起。可搜正文，导出 URL 和元数据，不能下载正文 | 账户和 API key。默认每周 4,000 次，部分端点每分钟 2 次，提额另议。开放工具，默认额度未见列价。先对每集合试查当月，记录集合版本、请求和翻页令牌。见[语法](https://www.mediacloud.org/documentation/query-guide)、[日期](https://www.mediacloud.org/documentation/story-guide)和[勘误](https://www.mediacloud.org/documentation/errata)，注意关联推荐文误命中 |
| [CC-NEWS](https://commoncrawl.org/blog/news-dataset-available) · [下载](https://commoncrawl.org/get-started) · [条款](https://commoncrawl.org/terms-of-use) | 2016 年以来，全球新闻网页的 WARC。按抓取时间组织，存在重复、缺站、正文抽取及编码问题 | HTTPS 免费读取，云算力、存储等另计。没有据此确认可用的逐篇全文搜索接口。仅在可定位文件与偏移或有预算的小分片中回查，勿假定普通 CC-MAIN 索引覆盖 CC-NEWS。第三方网页权利仍受保护 |
| [The Guardian Open Platform](https://open-platform.theguardian.com/access/) | 单一媒体体系，适合作为英文站内核对渠道。待验日期范围和实际检出 | 非商业开发密钥公开说明为 1 次/秒、500 次/日，可访问文本。商业说明单列文本与数据挖掘等用途，使用前核对本项目授权。其他媒体站内公开日期页、纸版目录或 sitemap 逐站登记可用期和限制 |

### 商业和机构渠道

| 来源 | 覆盖与回溯 | 价格及取舍 |
|---|---|---|
| [NewsAPI.org 价格](https://newsapi.org/pricing) · [Everything](https://newsapi.org/docs/endpoints/everything) | 页面称 15 万以上来源，语言过滤清单有限。免费仅回看一个月，现已无法覆盖目标月。Business 标示最长五年 | Developer 100 次/日且仅开发，Business 月付 $449 含 25 万次/月。每页最多 100，content 最多 200 字符，需另核正文。历史在档不保证该媒体当时已收录 |
| [NewsAPI.ai / Event Registry](https://newsapi.ai/plans) | 标示 15 万以上媒体、50 多种语言，付费回溯至 2014。免费 2,000 tokens 一次性仅近 30 天 | 5K 月付 $90，含 5,000 tokens。历史文章每检索年每次 5 tokens，最多 100 篇，单年约 1,000 次满额查询。摘要、事件接口另算。核对全文留存、重复折叠与研究发布权 |
| [Factiva](https://www.dowjones.com/business-intelligence/factiva/) | 厂商称 33,000 来源、200 国、33 种语言，含付费媒体与通讯社 | 机构授权或询价，单独有 Feeds & APIs。逐刊核对 2025-09 在档期、延迟、重复版、导出条数和文本挖掘许可 |
| [Nexis Uni](https://www.lexisnexis.com/en-us/products/nexis-uni.page) | 页面称 17,000 多来源，含法律与商业内容，不能当作新闻媒体数 | 学术机构订阅，公开页未给统一采购价或批量配额。检索席位、自动化授权和数据交付另核。先查馆藏再决定是否补购 |

### 人物基准和外部对照

- [Wikidata 转储](https://www.wikidata.org/wiki/Wikidata:Database_download)提供周更 JSON 等格式。[在线目录](https://dumps.wikimedia.org/wikidatawiki/entities/)滚动更新，本次未在当前目录确认 2025-08 快照。优先核对历史镜像来源和校验值，缺失时使用明确标时的回顾性框，并记录人物条目创建时间与事后修订风险。[日期格式](https://www.wikidata.org/wiki/Help:Dates)含精度与历法。[WDQS](https://www.mediawiki.org/wiki/Wikidata_Query_Service/User_Manual)公开端点单次 60 秒，单客户端每 60 秒累计 60 秒处理预算。用于小批核对，不能用超时结果充当总体。结构化数据按 [CC0 说明](https://www.wikidata.org/wiki/Wikidata:Data_access)使用，仍保留来源与修订。
- [Wikimedia Analytics API](https://doc.wikimedia.org/generated-data-platform/aqs/analytics-api/reference/page-views.html)提供自 2015-07-01 起的页面访问数据。[政策](https://doc.wikimedia.org/generated-data-platform/aqs/analytics-api/documentation/access-policy.html)要求 User-Agent，按身份限流，建议串行，数据 CC0。按语言版、历史标题及重定向、user 和日粒度记录。页面缺失与零访问分离。热度会受首页推荐及同名事件影响，不能作为新闻或独立的召回金标准。

## 经费与决策

先走公开归档和已有机构权限，新增接口订阅预算暂定为零。将成本拆为接口费、计算与存储、允许的内容调取费、分语种人工复核工时。小试记录每百条候选核验分钟数、每新增唯一事件的工时及各源独有发现。若同一冻结样本中付费库能明显补回缺失地区或无法核实的正文，再评估授权。任何来源尚未实测的语种、日期和全文可得率一律标未知。
