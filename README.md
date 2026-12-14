# Commemoration Paradox ｜ 纪念日佯谬

研究已故公众人物的诞辰与忌日如何进入新闻，以及有限日历上的纪念负荷如何随时间累积。

**v0.1 · 2026-12-14 · 研究设计阶段**。试验月份为 2025 年 9 月。尚未采集新闻样本、拟合模型或估计社会记忆半衰期。仓库中的实测记录仅涉及文献检索和档案可达性，不能用于计算纪念事件数。

## 从哪里开始

| 文档 | 内容 |
|---|---|
| [Research Proposal v0.1](docs/proposal-v0.1.md) | 研究问题、收敛条件、可辨识性和阶段目标 |
| [文献与原创性](docs/literature.md) | 直接先例、证据等级、未解决问题和查重范围 |
| [档案与成本](docs/sources.md) | GDELT、Media Cloud、CC-NEWS、媒体档案、商用库及人物基准 |
| [采集方案](docs/pilot.md) | 新闻发现、人物抽样、多语核验和漏检审计 |
| [字段字典](docs/schema.md)与[空表](data/templates/) | 人物、机会、报道、来源及裁决关系 |
| [进度日志](PROGRESS.md)与[协作规范](AGENTS.md) | 工作状态、复查要求及后续步骤 |

已有研究观察到忌日提及次峰，也研究过整十周年新闻。这里拟将明确纪念与普通提及区分，比较每一次合格机会是否得到报道。月度试验先检验“能找到什么、会漏掉什么”。可核报道数给出观测下限，独立人物框提供包含未命中者的分母。

## 离线复现

从仓库根目录执行，采用 Python 3.12 标准库，本次环境为 3.12.14。

```bash
python -m unittest discover -s tests -v
python scripts/plan.py
python scripts/audit.py
```

第二条只输出按日检索计划，冻结版见 [calendar_plan.csv](research/calendar_plan.csv)。日期窗口、12 种语言的初始词表和抽样种子见 [pilot.json](config/pilot.json)。词表未做母语验证，不能作为语言白名单。第三条校验引用、批量检索账目和表结构。当前无自动抓取新闻或拟合程序。

## 可选联网复查

以下命令读取六个 GDELT 文件头、一个 CC-NEWS 清单，或检索 Crossref 题录，不会抓取新闻正文。输出路径必须为新文件。数据库排序、配额和可用性会变化。

```bash
mkdir -p runs
python scripts/probe_archives.py runs/archive_recheck.json
python scripts/search_literature.py runs/crossref_recheck.csv
```

[归档快照](research/archive_probe_2026-12-14.json)、[Crossref 题录](research/crossref_2026-12-14.csv)、[补充题录](research/supplementary_2026-12-14.csv)与[检索日志](research/search_log.csv)保存原始定位信息。Crossref 按[检索式行号](research/queries.txt)编号，若中断，可追加起始编号参数写入另一新文件，按 query_id 和 rank 对账。补充检索按日志 URL 复查，失败无结果不能记作零命中。

## 数据隔离

空目录不随 Git 分发，可执行 `mkdir -p data/{raw,candidates,verified,simulated} runs outputs`（Bash）。原文及受限数据仅按授权保存在本地，默认不入 Git。模拟数据另存且不得写入观测表。保存可公开元数据前复核许可和来源。当前仅本地版本管理，未推送远端。
