# 文献范围综述与原创性核查 v0.1

检索日 2026-12-14。结论是**问题有直接先例，综合设计值得验证，现有证据不足以宣称首创**。尤其不能将死后关注衰减、双指数模型、首个忌日次峰、单人忌日报道或整十周年效应写成首次发现。

## 如何检索与复查

这是按预先列出的主题和定向追踪进行的范围综述，未注册，未做双人独立系统评价或效应量合并。检索记录和核心阅读清单分开保存。

| 路径 | 实际范围及限制 |
|---|---|
| [Crossref](https://api.crossref.org/works) | [13 条英中文检索式](../research/queries.txt)，每条 query.title 取前 20，未限年份，保存[260 个题录位次](../research/crossref_2026-12-14.csv)，按 DOI 去重 225 个。排序偏词面，命中大量纪念专刊和同名异义文献。429 后从第 7 组恢复 |
| Europe PMC | 标题/摘要组合 collective memory 与 news、Wikipedia、anniversar*，另查 public figures 与 memory，三组分别返回 7、2、14 条。偏生命科学和开放获取文献 |
| OpenAlex | 题名 anniversary journalism，题名或摘要中集体记忆、新闻、周年、生日等组合。成功批次返回 37、41、7、14、35 条，另一次 commemoration paradox 短语检索返回 0。匿名接口限流，部分 death anniversaries、Olbers 等组合重试仍失败，不能按零篇计 |
| 追踪与定向校核 | 沿 West 等的参考文献回查声望持续性与实证遗忘研究。另按题名、作者、DOI 复查周年新闻、Pantheon、幂律与名称冲突。阅读下表所列原文段落或摘要。此路径补充的文章未全含在批量检索数量中 |

[补充检索地址和失败日志](../research/search_log.csv)与[逐条结果](../research/supplementary_2026-12-14.csv)共对应 157 条位次。两份批量检索合计 417 条位次，344 个不同的非空 DOI，另有 30 条无 DOI 位次（29 个不同题名）。这些是检索规模，不是精读篇数或相互独立的研究数。可重跑 [Crossref 脚本](../scripts/search_literature.py) 或按日志 URL 重取 JSON，按 DOI 小写去重、无 DOI 时比对标题与作者。数据库会更新，以冻结结果为准。

筛选优先级依次为已故人物周年和新闻、有时间序列的集体记忆、周年新闻与编辑选择、传记基准及推断方法。排除纯祝寿或个人追悼文本、刊物周年说明、临床个体记忆及无关同名材料。只有题名者只作线索。以下年份采用在线发表年或注明卷期年。摘要级指核对出版社网页或 [Crossref 单篇元数据](https://api.crossref.org/works/10.1177/0002764211419356)所载摘要，原文级指查阅可访问正文相应段落。DOI 链接用于定位，摘要元数据可在 api.crossref.org/works/ 后追加相应 DOI 复核。

## 直接影响研究设计的证据

| 文献、出处与证据层级 | 核查到的内容 | 对本项目的约束 |
|---|---|---|
| West, Leskovec & Potts (2021), [Postmortem memory of public figures in news and social media](https://doi.org/10.1073/pnas.2106152118)，PNAS，[原文图 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8463883/) | 2,362 名公众人物死前后各一年，英语网络新闻及 Twitter。提及量在死亡时激增，首个忌日附近有小次峰，使用平移幂律 | 最直接的定量先例。需从一般提及中分出明确周年纪念，比较首年之后多个年代，并处理生前知名度和职业 |
| Labiano & Gastón-Lorente (2024), [Periodismo y memoria](https://doi.org/10.15581/001.27.2.022)，Memoria y Civilización，摘要 | 研究 Miguel Ángel Blanco 遇害的三个重要周年，分析西班牙全国和巴斯克地区报刊的 470 篇报道 | 人物忌日报道已有直接研究。事件象征性与地方选择可能压过一般遗忘规律 |
| Brona (2016), [Rocznice urodzin weteranów…](https://doi.org/10.15804/siip201621)，Świat Idei i Polityki，摘要 | 分析中国政治人物百年及 120 周年诞辰典礼和正式讲话 | 制度性纪念可选择性抬高整年强度。另标发起主体，讲话本身不作新闻 |
| Keith (2012 卷期), [Forgetting the Last Big War](https://doi.org/10.1177/0002764211419356)，American Behavioral Scientist，摘要 | 巴黎解放 65 周年报道与此前 60 周年研究比较，非整十周年报道较少 | 整十增强已有案例，不能从单次历史事件外推全球人物效应，必须控制相邻年份差异 |
| Chu (2021 在线), [Remembering 1989](https://doi.org/10.1177/1750698020988749)，摘要 | 香港一份报纸 30 期周年版、487 篇报道，数量和重要性随时间上升 | 允许增强、复现与非单调变化，预设衰减可能误导 |
| Song & Lee (2017 在线), [‘Collective memories’ of global media events](https://doi.org/10.1177/1464884917720304)，摘要 | 1990—2014 年英美精英报纸中的两个历史事件周年报道，比较叙事与国家差异 | 固定媒体面板，记录媒体地区，不能直接以语言推国别 |
| van de Rijt 等 (2013), [Only 15 Minutes?](https://doi.org/10.1177/0003122413480362)，摘要 | 英语媒体姓名记录中，低关注层轮换快，高关注层可长期稳定 | 从仍有报道者倒选样本会偏向声望上尾。以独立框保留零命中者，并对名望门槛做敏感性分析 |

## 模型、触发和基准

| 文献与证据层级 | 已知结果及适用界限 |
|---|---|
| Candia 等 (2019 卷期，2018 在线), [The universal decay of collective memory and attention](https://doi.org/10.1038/s41562-018-0474-5)，Nature Human Behaviour，[摘要](https://www.nature.com/articles/s41562-018-0474-5) | 论文、专利、音乐、电影和传记注意力呈双指数特征。文中传记交流记忆的 20–30 年不能移作年度纪念半衰期 |
| Igarashi 等 (2022), [A two-phase model of collective memory decay with a dynamical switching point](https://doi.org/10.1038/s41598-022-25840-9)，Scientific Reports，[原文数据部分](https://www.nature.com/articles/s41598-022-25840-9) | 五类事件含名人死亡，研究指数转幂律的分段动力学。只取 300 天以避开周年访问上升。分段模型和两指数混合回答不同问题 |
| García-Gavilanes 等 (2017), [The memory remains](https://doi.org/10.1126/sciadv.1602368)，Science Advances，[原文](https://pmc.ncbi.nlm.nih.gov/articles/PMC5381953/) | 新空难可激活旧空难页面访问。同期新闻、影视作品及奖项等触发应单独编码，避免把所有峰值归给日历 |
| Macedo 等 (2026), [Cultural proximity reveals a local premium in collective memory](https://doi.org/10.1093/pnasnexus/pgag308)，PNAS Nexus，[原文](https://pmc.ncbi.nlm.nih.gov/articles/PMC13641167/) | 多语 Wikipedia 人物访问及识别实验显示国家和语言邻近优势。把报道语言、媒体地区与人物关联分开；该文晚于试验月，属于设计参考 |
| Roediger & DeSoto (2014), [Forgetting the presidents](https://doi.org/10.1126/science.1259627)，Science，摘要 | 不同调查时期的美国总统自由回忆及次序任务。个人回忆可独立检验，新闻命中不能代替这种任务 |
| Yu 等 (2016), [Pantheon 1.0](https://doi.org/10.1038/sdata.2015.75)，Scientific Data，[原文](https://www.nature.com/articles/sdata201575) | 11,341 名人物，入选要求超过 25 个维基百科语言版。适合高知名度敏感性框，天然筛掉很多地方人物 |
| Laouenan 等 (2022), [A cross-verified database of notable people, 3500BC–2018AD](https://doi.org/10.1038/s41597-022-01369-4)，Scientific Data，[原文](https://www.nature.com/articles/s41597-022-01369-4) | 约 229 万人，约三分之一不在英文维基百科，低知名度端存在信息误差。适合核查年代、职业及语言偏差，不能假设有精确生日和完整近期死亡信息 |
| Clauset, Shalizi & Newman (2009), [Power-Law Distributions in Empirical Data](https://doi.org/10.1137/070710111)，摘要 | 提醒尾部噪声与对数图最小二乘的风险。本项目拟比较条件二项概率曲线，并非直接对死亡年龄样本做幂律分布检验 |

## 可以提出的贡献及查重边界

- **已有工作**涵盖周年新闻、个人身后提及、地域偏向、整十复苏及多种衰减形式。积分关系也可由队列累加直接推出。奥伯斯类比适合提出问题，不能单独支撑方法创新。
- **尚未在上述已核文献中找到完全相同的组合**为跨语言正式新闻中，按明确诞辰和忌日逐条核验、同人同日去重、区分独立编辑来源、以事先冻结的含未命中人物框估计发现概率，并把年度机会与长期日历负荷联系起来。这是可检验的候选贡献。若无法估计选择函数，成果仍可限定为新闻观测和覆盖审计。
- **命名有相近用法**。Chen (2025) [Cancel Culture, the Paradox of Commemoration, and the Need for Public Interest Relations](https://doi.org/10.3138/cjc-2024-0102) 的摘要讨论大学更名及争议叙事。建议保留工作名，投稿加副标题“已故公众人物周年新闻的选择与长期累积”，防止混同。一次短语检索为零并不能证明名称唯一。
- **未覆盖边界**包括 CNKI、万方、Scopus、Web of Science、ProQuest 学位论文及未收录地方语言档案。后续用“诞辰/忌日/逝世纪念＋周年报道/纪念新闻＋集体记忆/遗忘”、anniversary journalism、posthumous fame、obituary、commemorative cycles、jubiläum、natalicio、anniversaire de décès、Olbers 与 calendar saturation 等组合补检。重点前向追踪 West、Keith 和 Labiano，双人复筛、登记排除理由后再更新原创性表述。
