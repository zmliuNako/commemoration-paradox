# 字段字典与数据契约 v0.1

[空表模板](../data/templates/)只含表头。每份观测表须绑定运行清单和许可。统一 UTF-8 CSV、首行英文蛇形字段名、稳定字符串 ID、ISO 8601 日期、UTC 时间戳、多值用 JSON 数组。无数据留空并附缺失原因，不可将空值填零。单值日期不能无损表示的原文、精度或历法冲突，在来源证据中保留各说法，不强行合并。ID 变更保留旧新映射。

| 文件与行单位 | 主键、要点 |
|---|---|
| people · 人物 | person_id 为内部稳定键。name 保留常用原文名，wikidata_id 可空、非空须为唯一 Q 号。nationalities、occupations 保留来源值及标准码，多国籍和多职业不覆写。birth_date、death_date 另附精度、历法、来源 URLs 及修订号。不得以出生地自动填国籍 |
| opportunities · 人物日类型机会 | opportunity_id 唯一，另约束 person_id、event_date、kind 唯一。全框保留，包括未抽中者。stratum、frame_size、sample_size、inclusion_probability 保留设计信息。search_status 取 not_selected、pending、found、not_found、incomplete，run_ids 能追溯零命中。不得把新闻发现的框外人物补写为事前抽中 |
| events · 已核人物日 | event_id 唯一，person_id 与 event_date 联合唯一。kinds 取 birth、death 的去重数组。independent_media_count 为各类型共用的已证实独立编辑来源数，publisher_count 为刊登媒体数。story_cluster_count 计稿源簇，unresolved_origins 单列。存在未知来源时前者为保守下界 |
| articles · 刊载记录 | article_id 唯一。保留 original_url 和 canonical_url、媒体 media_id、首发 published_date、时区、更新、原稿语言、档案、回查时间及许可允许的哈希。相同稿源可对应多个刊载，story_cluster_id 关联，origin_media_id 指向编辑来源，origin_status 区分 original、syndicated、translated、unknown |
| media · 媒体登记 | media_id 唯一。媒体名称、域名、编辑部、母集团、所在国、范围、类型、资格及证据 URL。独立性按 editorial_unit 裁决，历史更名按版本留痕 |
| links · 候选报道与人物日类型关系 | link_id 唯一。允许一稿多人、同人双类型、多稿一事。记录原报周年、历法、日差、发起方 initiator、同期触发 context_trigger、裁决和排除理由。发起方区分媒体、公共机构、家属、民间团体、其他、未知，触发因素多值记录作品发行、奖项、相关突发事件等，不确定时标未知。框外或未决可缺 opportunity_id，只有核准者关联 event_id。尚无人物可配的初筛拒绝亦分配 link_id，保留空缺原因 |
| reviews · 逐次独立判断 | review_id 唯一，关联 link_id。编码人使用内部代号。初审、复审、裁决分别追加，保留证据 URL 和段落/页码/时间码，无许可不存整篇原文 |
| runs · 检索批次 | run_id 唯一。来源、路径、清单或查询地址、版本、参数、区间、时间、状态、分页、截尾、重试、结果哈希、提交、配置及许可。参数去掉令牌和密钥 |
| discoveries · 来源命中 | run_id、source_record_id、article_id 联合键。保留多渠道命中和定位信息，不能以 URL 去重抹去发现路径 |
| coverage · 渠道覆盖 | run_id、media_id、language、day、day_basis、exposure_unit 联合键。区分按索引日与首发日，覆盖状态 complete、partial、unavailable、not_run。计数单位跨层变化须标明 |

## 派生口径与质控

- kind 为 birth 或 death。公历已核日的 anniversary_years 等于纪念年减相应起始年。years_since_death 是死亡至纪念日的完整公历年，若当年忌日未到再减 1。诞辰时可以为零。offset_days 为当地首发日减纪念日，提前为负。详见[计算函数](../scripts/plan.py)。
- 核验状态 verification_status 取 pending、verified、excluded、unresolved。原因建议使用 living、obituary、list、incidental、non_media、no_explicit_anniversary、wrong_date、identity_conflict、inaccessible、calendar_conflict、outside_window 等受控码。转载作为刊载记录保留，不重复增加独立来源。
- 生成主表前校验外键、日期先后、周年类型、来源可复核、同一人物日唯一、媒体计数可由已核链接重新聚合。按事件、类型和文章展开可还原用户要求的全部字段。展开表不可直接按行计算日均数。
- 主报告只用主窗已核记录。另在相同快照按窗口重新聚合媒体数与事件数。发布时写出筛选条件、输出哈希和缺失原因表。
