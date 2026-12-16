# Data and research interview appendix / 数据及研究面试

| Question / 问题 | Verified answer / 实际回答 |
| --- | --- |
| Why these official datasets? 为什么选择这些来源？ | **中文**：SAMHSA 描述调查估计与服务覆盖，DBHDS 提供州级运营，CMS 提供质量及 Medicare 基准。**EN**: These public sources cover complementary populations and provide definitions, reporting windows and provenance. |
| How did you align data? 如何关联？ | **中文**：使用地理、指标、窗口和单位对齐已发布聚合。**EN**: Shared dimensions support matching compatible aggregates. There is no cross-source patient identifier or person-level join. |
| Why can some comparisons not be made? 为什么部分数据不可直接比较？ | **中文**：CMS 受益人、NSDUH 调查总体与 DBHDS 服务对象不同。**EN**: Eligibility, geography, age and time can change the denominator. Similar labels are insufficient to align cohorts. |
| How did you handle granularity? 粒度如何处理？ | **中文**：保留机构、事件、年度州级统计和调查估计各自粒度。**EN**: Facility quality is keyed by facility, measure and period. TEDS admissions and discharges are events and may repeat a person. |
| How were zero, NULL, decimals and duplicates handled? | **中文**：保留真实零值和原始抑制文本；缺失数值为 NULL；COPY 使用显式定点小数。**EN**: Recorded CMS evidence shows 21,165 rows, 5,036 unavailable scores and 1,531 true zeros. The replay verified distinct keys and unchanged fact hashes. |
| How did you use weights, intervals and denominators? | **中文**：NSDUH 沿用官方加权估计与区间，TEDS 与 URS 使用各自官方分母。**EN**: I retained the published survey estimates and intervals; I checked administrative rates against their own counts and did not invent confidence intervals. |
| How did you validate data quality? | **中文**：做字段、键、行数、缺失值、精度和负向导入校验。**EN**: A bad numeric COPY was rejected, the target remained empty, and the approved scheduled quality insert reported zero duplicate keys. |
| How was cross-tool parity demonstrated? | **中文**：Excel Desktop、DuckDB、已记录的 Power BI 和 Snowflake 检查共享四个 CMS 计数。**EN**: I checked total, observed, missing and genuine zeros plus Excel filter and benchmark recalculation. The native selector returned 0.36 and 0.32 for the verified choices. |
| How did the Snowflake migration stay idempotent? | **中文**：先 Stage COPY，再 MERGE，保持业务键及受控更新。**EN**: The same authenticated connection ran migrations twice. Both fact snapshots retained their counts, hashes and maximum load timestamps. |
| How did the automatic quality Task pass? | **中文**：受批准角色仅在测试窗运行；Warehouse 自动恢复问题修复后取得真实调度结果并清理。**EN**: The scheduled run recorded SUCCEEDED, with Query ID 01c91876-020a-7a07-0014-052a0004d0d6. Cleanup restored the owner, disabled auto-resume and removed the temporary role. |
| How did you protect health data? | **中文**：只发布允许的聚合，保留抑制规则，原始文件与现场证据受保护。**EN**: The accessible Git and Release surfaces were inspected. Expired or unavailable records remain explicit scope limits. |
| Why are Studies 4–6 partial? | **中文**：已取得官方服务地区、出院和 Medicare 住院证据；板级分母、长期分层结局和精神科专属利用率仍缺。**EN**: The available inputs support narrow verified findings. They leave catchment access and comparable long-term outcomes unresolved. |
| How would you extend it? | **中文**：先取得批准的细粒度聚合、对齐地理和人群，再进入独立 staging 与质量门禁。**EN**: The planned design validates provenance, keys and denominators before exposing new measures to any dashboard or report. |
