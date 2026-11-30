# Behavioral Health Data & Systems Analytics Lab — Full Project Implementation

## 0. 项目执行授权与最终目标
请以 Senior Data Engineer、Senior Data and Systems Analyst、Healthcare BI Analyst、Research Software Engineer 和 QA Engineer 的综合角色，自主完成一个生产级质量的公开数据研究与分析项目。

项目名称：

Behavioral Health Data & Systems Analytics Lab

Repository:

`behavioral-health-analytics-lab`

建议工作目录：

`D:\prj\behavioral-health-analytics-lab`

GitHub repository:

`hwen020/behavioral-health-analytics-lab`

目标公网服务名称：

`behavioral-health-analytics-lab`

这是一个独立的、使用美国政府公开数据的精神健康服务研究及决策支持平台，面向以下应用场景：

- State Behavioral Health Administration
- State Psychiatric Hospitals
- Community Services Boards
- Public Health Research
- Healthcare Data Analytics
- Healthcare Business Intelligence
- Government Data and Systems Analysis
- Healthcare Quality Improvement
- Health Services Research
重点针对 Virginia Department of Behavioral Health and Developmental Services (DBHDS) 的 Senior Data and Systems Analyst 岗位所涉及的数据分析、数据系统、医疗服务运营、统计研究、质量控制、Snowflake 和 Power BI 能力。

同时使项目能够长期复用于其他政府、医院、大学及公共卫生机构的技术岗位。

所有公开内容使用专业英文。

不要在公开 README、项目代码、研究报告或在线 Demo 中提及求职动机、具体申请记录、招聘邮件或私人信息。

明确标注：

Independent research project based on publicly available government data. Not affiliated with or endorsed by SAMHSA, Virginia DBHDS, or CMS.

## 1. 执行规则
本任务不是仅生成项目设计、空架构或 Mock Demo，而是完成真实数据获取、研究、工程实现、分析报告、测试、发布和公网验收。

必须：

- 优先使用真实公开政府数据。
- 尽可能纳入所有相关且合法可获取的数据集。
- 不得以少量模拟数据替代真实研究。
- 不得伪造研究结果、数据量、测试结果或部署成功记录。
- 不得虚构不存在的 API、数据字段、数据年份或下载地址。
- 自动发现实际可用数据版本，不硬编码未经验证的最新年份。
- 保留每个数据源的官方文档和来源链接。
- 不得获取受限患者信息、PHI 或未经授权的医疗记录。
- 不绕过网站登录、安全验证、访问限制或下载限制。
- 不创建患者级跨数据库身份匹配。
- 不使用数据进行个体疾病预测或诊断。
- 不修改已有项目仓库及已有云端服务。
- 不将任何密码、Token、私人邮箱或真实公司信息提交到公开仓库。
- 不产生未经授权的云服务费用。
- 遇到非核心依赖阻塞时，继续完成其他可以独立执行的模块。
除非需要人工登录、账户授权、付费确认或不可逆操作，否则不要反复询问，直接推进。

## 2. 现有项目复用
首先只读检查以下已有仓库及其最新有效版本：

- `hwen020/professional-education-analytics`
- `hwen020/cognitive-aging-research-lab`
- `hwen020/aging-genomics-lab`
- `hwen020/wearable-mobility-research-pipeline`
- `hwen020/transportation-gis-roadway-analytics-lab`
核对真实仓库名称、分支和 Release。

优先复用可合法复用的通用模块：

- 数据获取及校验。
- 数据集版本管理。
- Streamlit Dashboard。
- Statistical Analysis。
- Excel Workbook Generator。
- PDF Report Generator。
- 地理数据可视化。
- Docker 部署。
- GitHub Actions CI。
- Render Free 部署。
- 390px 响应式页面。
不得直接复制任何包含原雇主商业信息、第三方私有数据或不明确授权的代码。

记录复用来源、版本和改动。

禁止修改、删除或覆盖上述原始仓库。

## 3. 全量数据源发现
不要将下列清单视为数据源上限。

首先建立完整的 Public Data Source Inventory，系统性遍历三个官方机构的数据目录、年度发布页面、历史归档、公开 API、Dashboard 导出功能及数据字典。

优先获取机器可读格式：

- CSV
- JSON
- Parquet
- Excel
- SAS transport
- Stata
- SPSS
- 官方 API
- 可合法导出的 Dashboard 数据
对仅以 PDF 或 HTML 表格发布的数据，建立独立的提取和校验流程。

### 3.1 SAMHSA
官方入口：

[https://www.samhsa.gov/data/](https://www.samhsa.gov/data/)

[https://www.samhsa.gov/data/data-we-collect](https://www.samhsa.gov/data/data-we-collect)

[https://datatools.samhsa.gov/](https://datatools.samhsa.gov/)

重点发现以下数据：

**A. National Survey on Drug Use and Health — NSDUH**

[https://www.samhsa.gov/data/data-we-collect/nsduh-national-survey-drug-use-and-health/datafiles](https://www.samhsa.gov/data/data-we-collect/nsduh-national-survey-drug-use-and-health/datafiles)

获取：

- 最新可用 Public Use File。
- 可比较的历史年度文件。
- National Findings。
- State Estimates。
- Substate Estimates。
- Codebooks。
- Methodology Reports。
- Survey Weighting Documentation。
- Serious Mental Illness estimates。
- Any Mental Illness estimates。
- Substance Use Disorder estimates。
- Treatment utilization。
- Unmet treatment needs。
- Co-occurring mental health and substance use conditions。
必须遵循复杂抽样设计。

不能从不包含州级地理标识的公开微观数据擅自计算 Virginia 州级患病率。

州级估计优先使用官方发布的州级统计表。

**B. Mental Health Client-Level Data — MH-CLD**

[https://www.samhsa.gov/data/data-we-collect/mh-cld-mental-health-client-level-data/datafiles](https://www.samhsa.gov/data/data-we-collect/mh-cld-mental-health-client-level-data/datafiles)

获取可用年度公开数据及数据字典。

研究：

- Clients served。
- Age groups。
- Demographic characteristics。
- Diagnosis categories。
- Service setting。
- Employment status。
- Living arrangement。
- Treatment outcomes，限真实可用字段。
- State reporting coverage。
- 年度变化及群体差异。
不得将该数据库中的服务对象数量解释为整个州人口的精神疾病患病人数。

**C. Mental Health Treatment Episode Data Set — MH-TEDS**

发现官方历史数据、归档文件、报告及数据字典。

研究历史精神健康服务情况，并记录与 MH-CLD 的口径差异和可能重复覆盖。

**D. Treatment Episode Data Set — TEDS**

[https://www.samhsa.gov/data/data-we-collect/teds-treatment-episode-data-set](https://www.samhsa.gov/data/data-we-collect/teds-treatment-episode-data-set)

[https://www.samhsa.gov/data/data-we-collect/teds-treatment-episode-data-set/datafiles](https://www.samhsa.gov/data/data-we-collect/teds-treatment-episode-data-set/datafiles)

尽可能获取：

- TEDS-A Admissions。
- TEDS-D Discharges。
- Historical annual datasets。
- State-level tables。
- Treatment characteristics。
- Primary substance。
- Referral source。
- Service setting。
- Treatment completion。
- Discharge reason。
- Length of stay，若字段支持。
必须明确 admissions/discharges 是治疗事件，不一定是独立个人。

不得在不存在有效连接键的情况下匹配入院和出院个人记录。

**E. National Substance Use and Mental Health Services Survey — N-SUMHSS**

[https://www.samhsa.gov/data/data-we-collect/n-sumhss-national-substance-use-and-mental-health-services-survey/datafiles](https://www.samhsa.gov/data/data-we-collect/n-sumhss-national-substance-use-and-mental-health-services-survey/datafiles)

获取最新及历史年度公开数据。

研究：

- Facility characteristics。
- Geographic distribution。
- Treatment settings。
- Available mental health services。
- Substance use treatment services。
- Facility capacity。
- Telehealth availability。
- Payment and insurance acceptance。
- Special population programs。
- Crisis services。
- Co-occurring treatment availability。
自动发现历史前身：

- National Mental Health Services Survey (N-MHSS)。
- National Survey of Substance Abuse Treatment Services (N-SSATS)。
建立变量映射和调查制度变更说明，不强行拼接不可比年份。

**F. Uniform Reporting System — URS**

[https://www.samhsa.gov/data/data-we-collect/urs-uniform-reporting-system](https://www.samhsa.gov/data/data-we-collect/urs-uniform-reporting-system)

获取：

- Virginia state tables。
- 全国各州可用表格。
- Mental health services utilization。
- State system performance。
- Community-based services。
- State hospital services。
- Consumer outcomes。
- Evidence-based practices。
- State reporting documentation。
**G. 扩展 SAMHSA 数据**

继续查找：

- Mental Health Block Grant public reports。
- Substance Use Prevention, Treatment, and Recovery Services reports。
- 988 crisis service statistics。
- Behavioral health workforce statistics。
- Public treatment facility directories。
- SMI/SED state estimates。
- Other relevant public statistical products。
仅在合法公开且研究口径明确的情况下纳入。

### 3.2 Virginia DBHDS
官方入口：

[https://dbhds.virginia.gov/](https://dbhds.virginia.gov/)

数据及报告目录：

[https://dbhds.virginia.gov/document-category/data-and-reports/](https://dbhds.virginia.gov/document-category/data-and-reports/)

[https://dbhds.virginia.gov/document-category/data-statistics/](https://dbhds.virginia.gov/document-category/data-statistics/)

[https://dbhds.virginia.gov/document-category/dbhds-reports/](https://dbhds.virginia.gov/document-category/dbhds-reports/)

[https://dbhds.virginia.gov/about-dbhds/legislative-resources/](https://dbhds.virginia.gov/about-dbhds/legislative-resources/)

Virginia 数据是本项目最重要的区域研究对象。

**A. State Hospital Census and Waitlist Dashboard**

[https://dbhds.virginia.gov/census-and-waitlist-dashboard/](https://dbhds.virginia.gov/census-and-waitlist-dashboard/)

检查公开页面及其官方允许的数据导出功能。

尽可能获取：

- State hospital census。
- Adult psychiatric bed occupancy。
- Child and adolescent bed occupancy。
- Available capacity。
- Waitlist statistics。
- Facility-level statistics。
- Observation dates。
- Historical trends。
仅使用真实存在的指标。

如果只提供当前快照，则保存带采集日期的快照，不得伪造历史数据。

如果底层数据不允许公开导出，则记录 Dashboard 来源、公开可见指标、访问日期和限制。

**B. Community Services Board Performance Dashboard**

[https://dbhds.virginia.gov/about-dbhds/csb-performance-dashboard/](https://dbhds.virginia.gov/about-dbhds/csb-performance-dashboard/)

获取或提取合法公开的：

- CSB performance indicators。
- Population served。
- Service utilization。
- Access to services。
- Community treatment。
- Crisis services。
- Performance targets。
- Regional variation。
- Outcome measures。
- Reporting periods。
建立 CSB 与地理服务区域的官方对应关系。

注意一个 CSB 可能覆盖多个 locality，不得简单按照一对一县级关系处理。

**C. Annual Reports and Legislative Reports**

发现并获取：

- 最新 DBHDS Annual Report。
- 历史 Annual Reports。
- State hospital reports。
- Behavioral health system reports。
- CSB reports。
- Crisis system reports。
- Workforce reports。
- Budget and expenditure reports。
- State facility utilization reports。
- Developmental disabilities services reports。
- Forensic services aggregate reports。
- Discharge and community placement reports。
- Relevant General Assembly reports。
**D. Virginia Behavioral Health System Reform**

寻找官方公开资料，包括：

- Right Help, Right Now。
- Crisis stabilization initiatives。
- 988 system reporting。
- Mobile crisis response。
- STEP-VA。
- Community services expansion。
- State hospital capacity planning。
- Workforce shortages。
- Discharge barriers。
针对真实存在的量化数据建立专题分析。

对纯政策文档，仅用于研究背景和政策时间线，不要虚构量化指标。

**E. PDF Table Extraction**

对具有明确研究价值但没有 CSV 的公开 PDF：

- 使用 pdfplumber、PyMuPDF 或适合的表格提取工具。
- 保留原始文档 URL。
- 记录 PDF 页码、表格名称及年份。
- 保存提取前后的校验记录。
- 抽样人工或程序核对原表。
- 对难以可靠提取的表格标记 NEEDS_REVIEW。
- 不将未经核验的 OCR 数字写入正式研究结果。

### 3.3 CMS
官方入口：

[https://data.cms.gov/](https://data.cms.gov/)

[https://data.cms.gov/provider-data/](https://data.cms.gov/provider-data/)

API documentation:

[https://data.cms.gov/api-docs](https://data.cms.gov/api-docs)

**A. Inpatient Psychiatric Facility Quality Reporting — IPFQR**

[https://data.cms.gov/provider-data/topics/hospitals/psychiatric-unit-services](https://data.cms.gov/provider-data/topics/hospitals/psychiatric-unit-services)

[https://www.cms.gov/medicare/quality/initiatives/hospital-quality-initiative/inpatient-psychiatric-facility-quality-reporting-ipfqr-program](https://www.cms.gov/medicare/quality/initiatives/hospital-quality-initiative/inpatient-psychiatric-facility-quality-reporting-ipfqr-program)

Facility-level:

[https://data.cms.gov/provider-data/dataset/q9vs-r7wp](https://data.cms.gov/provider-data/dataset/q9vs-r7wp)

State-level:

[https://data.cms.gov/provider-data/dataset/dc76-gh7x](https://data.cms.gov/provider-data/dataset/dc76-gh7x)

自动发现 National-level dataset、历史版本和 Data Dictionary。

分析实际存在的质量指标：

- Psychiatric readmissions。
- Follow-up after psychiatric hospitalization。
- Medication continuation。
- Metabolic disorder screening。
- Transition records。
- Alcohol use interventions。
- Substance use treatment at discharge。
- Tobacco cessation treatment。
- Restraint use。
- Seclusion use。
- Immunization。
- Other current IPFQR measures。
保留：

- Measure ID。
- Measure definition。
- Numerator。
- Denominator。
- Score。
- Footnote。
- Reporting period。
- Confidence interval，若存在。
- Comparison category。
- Source release version。
区分百分比、比率、事件数、文本评级等不同指标。

不可直接对不同量纲的指标求平均。

**B. Hospital General Information**

通过 CMS Provider Data Catalog 查找真实数据集。

获取：

- CMS Certification Number (CCN)。
- Hospital name。
- Facility type。
- Ownership。
- Location。
- Publicly available attributes。
使用经验证的 CCN 连接 CMS 数据。

**C. Inpatient Psychiatric Facility Provider Specific Files**

[https://www.cms.gov/medicare/payment/prospective-payment-systems/provider-specific-data-public-use-parquet-format](https://www.cms.gov/medicare/payment/prospective-payment-systems/provider-specific-data-public-use-parquet-format)

查找 IPF PSF 中实际公开的：

- Provider characteristics。
- Payment-related parameters。
- Reporting periods。
- Geographic adjustments。
- Other relevant provider attributes。
不得将支付参数误解释为医院真实收入或成本。

**D. Medicare Geographic Variation**

[https://data.cms.gov/summary-statistics-on-use-and-payments/medicare-geographic-comparisons/medicare-geographic-variation-by-national-state-county](https://data.cms.gov/summary-statistics-on-use-and-payments/medicare-geographic-comparisons/medicare-geographic-variation-by-national-state-county)

根据真实字段研究：

- Medicare utilization。
- Hospitalization。
- Healthcare spending。
- Demographics。
- Geographic variation。
- Relevant behavioral health and chronic condition indicators。
明确 Medicare FFS、Medicare Advantage 与一般人口之间的区别。

**E. Medicare Beneficiary Populations**

[https://data.cms.gov/beneficiary-populations](https://data.cms.gov/beneficiary-populations)

发现：

- Depression-related indicators。
- Mental health-related chronic conditions。
- Medicare beneficiary demographics。
- Health service utilization。
- Public health outcome measures。
**F. CMS Mapping Medicare Disparities**

[https://data.cms.gov/mmd-population/map.html](https://data.cms.gov/mmd-population/map.html)

获取允许下载的相关公开数据。

分析年龄、地理、性别及其他官方可用分层。

严格保留隐私抑制规则。

**G. 扩展 CMS 数据**

发现并评估：

- Medicare Provider Utilization and Payment public data。
- Medicare Physician and Other Practitioners data。
- Hospital Cost Report public data。
- Healthcare Cost Report Information System (HCRIS)。
- Medicare enrollment。
- Medicaid and CHIP public enrollment。
- Medicaid Adult and Child Core Set quality measures。
- Follow-up after hospitalization for mental illness。
- Follow-up after emergency department visits。
- Behavioral health integration measures。
- Publicly available Medicaid behavioral health utilization statistics。
仅使用公开数据，不访问受限 Medicare/Medicaid claims。

### 3.4 数据源覆盖要求
对每一个发现的数据集，在以下文件中建立记录：

`docs/DATA_SOURCE_INVENTORY.csv`

`docs/DATA_SOURCE_INVENTORY.md`

至少包括：

- Source ID。
- Agency。
- Dataset name。
- Official landing page。
- Actual download URL。
- Release date。
- Observation period。
- Available years。
- Retrieved years。
- File format。
- File size。
- Row count。
- Column count。
- Geographic coverage。
- Population coverage。
- Granularity。
- Access restrictions。
- Redistribution restrictions。
- SHA-256。
- Ingestion status。
- Analytical use。
- Exclusion reason。
状态必须区分：

- DISCOVERED
- DOWNLOADED
- VALIDATED
- INTEGRATED
- ANALYZED
- DOCUMENTATION_ONLY
- BLOCKED
- EXCLUDED
不能将仅找到链接的数据集计入已使用数据集。

所有符合研究范围且可合法获取的数据集应尽可能进入数据仓库或研究模块。

对未获取的数据给出实际原因。

## 4. 数据工程架构
实现以下分层：

Public Government Sources

→ Source Discovery and Registry

→ Immutable Raw Data

→ Validation and Schema Profiling

→ Standardized Staging

→ Analytical Warehouse

→ Research Data Marts

→ Power BI / Streamlit / Excel / Research Reports

使用：

- Python 3.x compatible with selected dependencies。
- Pandas / Polars。
- PyArrow。
- DuckDB。
- SQL。
- Snowflake Connector。
- Pydantic 或等效 schema validation。
- Plotly。
- Streamlit。
- Statsmodels / SciPy。
- Pytest。
- Docker。
- GitHub Actions。
尽量采用成熟、简单、可维护的架构。

不需要 Kubernetes、Kafka 或复杂的微服务。

### 4.1 ETL
实现：

- Dataset registry。
- Config-driven ingestion。
- 分块下载和读取。
- HTTP retry with bounded exponential backoff。
- API pagination。
- Download checksum verification。
- Data version tracking。
- Schema drift detection。
- Idempotent ingestion。
- Incremental refresh。
- Duplicate prevention。
- Atomic publication。
- Failed ingestion recovery。
- Data quality reports。
- Structured logs。
- Transformation lineage。
所有下载行为应遵守官方访问规则和合理限速。

不得因一个数据源失败而破坏已经验证的历史数据。

### 4.2 数据存储
完整数据研究优先使用 DuckDB 和 Parquet。

区分：

- Full research dataset。
- Aggregated analytical dataset。
- Lightweight public demo dataset。
- Synthetic unit-test fixtures。
原始大型数据不要提交 GitHub。

使用 `.gitignore`、版本清单、可复现下载脚本和可合法分发的聚合数据。

公开 Demo 默认读取经过验证的轻量级真实聚合数据，不要求每次启动重新下载大型文件。

## 5. Snowflake 数据仓库
必须提供真实可执行的 Snowflake SQL，不只是 README 中提及 Snowflake。

设计独立数据库及 Schema：

`BEHAVIORAL_HEALTH_ANALYTICS`

- RAW
- STAGING
- CORE
- MART
- AUDIT
建立以下逻辑实体，根据实际数据调整：

Dimensions:

- DIM_DATE
- DIM_GEOGRAPHY
- DIM_FACILITY
- DIM_CSB
- DIM_MEASURE
- DIM_SERVICE_TYPE
- DIM_DEMOGRAPHIC_GROUP
- DIM_DATA_SOURCE
- DIM_REPORTING_PERIOD
Fact tables:

- FACT_STATE_PREVALENCE
- FACT_MENTAL_HEALTH_CLIENTS
- FACT_TREATMENT_EPISODES
- FACT_FACILITY_SERVICES
- FACT_STATE_SYSTEM_PERFORMANCE
- FACT_HOSPITAL_CENSUS
- FACT_HOSPITAL_WAITLIST
- FACT_CSB_PERFORMANCE
- FACT_IPF_QUALITY
- FACT_MEDICARE_UTILIZATION
- FACT_DATA_QUALITY
每张 Fact Table 必须明确 grain、来源、主键、外键、观察期间及单位。

不同统计总体、时间区间和数据粒度不能强行合并。

实现：

- CREATE TABLE。
- COPY INTO。
- MERGE。
- Views。
- Window functions。
- CTEs。
- QUALIFY。
- Data reconciliation。
- Incremental load。
- Query optimization examples。
- Query profiling。
- Role-based access configuration。
- Least privilege。
- Credit usage safeguards。
- Auto-suspend。
如果已有授权可用的 Snowflake 环境，在不增加付费风险的情况下实际执行。

否则提供：

- 完整 Snowflake SQL。
- 可执行部署脚本。
- Warehouse validation checklist。
- DuckDB 对等 SQL 测试。
- SQL dialect compatibility documentation。
Snowflake 未真实连接验收时必须标记 SNOWFLAKE_RUNTIME_NOT_VERIFIED。

不得把 DuckDB 执行结果冒充 Snowflake 实测结果。

不要未经用户授权开通需要支付费用的账户或计算资源。

## 6. Power BI Desktop
Power BI 是本项目的核心交付物，不能只用 Streamlit 替代。

首先检测本机是否安装 Power BI Desktop、版本及可用开发能力。

优先构建实际可打开的 Power BI 项目。

支持：

- PBIP project。
- Semantic model。
- TMDL。
- PBIR report definition。
- Power Query M。
- DAX measures。
- Star schema。
- Date table。
- Relationships。
- Drill-through。
- Slicers。
- Tooltips。
- Conditional formatting。
- Accessible report theme。
在所安装版本支持的情况下生成或保存 `.pbix`。

设计至少以下报表页面：

1. Executive Overview。
2. Virginia State Hospital Operations。
3. Census, Capacity and Waitlist。
4. Community Services Board Performance。
5. Mental Health Prevalence and Treatment Needs。
6. Treatment Services and Facility Accessibility。
7. Psychiatric Hospital Quality and Outcomes。
8. Virginia vs National Benchmark。
9. Demographics and Health Disparities。
10. Data Quality and Source Lineage。
DAX measures 应覆盖真实可用的数据，例如：

- Occupancy Rate。
- Available Beds。
- Reported Waitlist Count。
- Year-over-Year Change。
- Treatment Utilization Rate。
- Follow-Up Rate。
- Readmission Rate。
- Virginia vs National Gap。
- Reporting Coverage。
- Data Completeness。
- Valid Facility Count。
- Weighted Quality Rate，在方法允许时。
为每个 DAX measure 记录：

- Business definition。
- Numerator。
- Denominator。
- Unit。
- Valid filter context。
- Source measure。
- Missing/suppressed value handling。
不要为不存在的数据编造 measure 值。

需要验证：

- Power BI Desktop 实际打开项目。
- 实际刷新数据。
- 数据模型关系正确。
- 至少若干代表性 KPI 与 SQL/Python 结果一致。
- 页面筛选和交互正常。
- 无 broken visual。
- 无未授权数据连接。
- 无密钥泄露。
如缺少 Power BI Desktop 或无法保存 PBIX，则输出尽可能完整的 PBIP/TMDL/PBIR 源文件、DAX/M 代码、CSV 数据及人工打开步骤，并明确标记实际阻塞。

不允许通过修改文件扩展名生成假的 PBIX。

不需要购买 Power BI Pro，不使用 Publish to Web 暴露原始微观数据。

## 7. 独立科研分析
不能只制作图表。

必须形成以下研究专题，并根据真实数据可用性调整。

### Study 1 — Behavioral Health Treatment Needs
研究：

- Virginia 与全国的精神健康治疗需求。
- Serious Mental Illness。
- Any Mental Illness。
- Substance Use Disorder。
- Treatment utilization。
- Unmet treatment needs。
- 年度趋势。
- 人口分层差异。
优先使用官方 NSDUH estimates 及相应统计方法。

### Study 2 — State Psychiatric Hospital Operational Capacity
研究：

- Virginia 州立医院床位占用。
- 成人与儿童服务差异。
- 医院间运营容量差异。
- Census。
- Waitlist。
- Capacity pressure。
- 历史变化，仅在具有真实历史数据时执行。
如当前只能获得单日快照，则进行横截面分析。

不要生成虚假时间序列。

### Study 3 — Psychiatric Hospital Quality Benchmarking
使用 CMS IPFQR。

研究：

- Virginia 与全国基准。
- Facility-level variation。
- Readmission。
- Follow-up。
- Medication continuity。
- Treatment quality。
- Screening and care transition。
不同指标必须根据其方向、单位和适用人群解释。

官方提供风险调整结果时优先使用。

不要未经验证地制作综合医院质量排名。

### Study 4 — Community Behavioral Health Service Accessibility
结合：

- Virginia CSB。
- SAMHSA N-SUMHSS。
- 可合法获取的公开地理与人口分母。
研究：

- Facility distribution。
- Community service availability。
- Service gaps。
- Regional variation。
- Mental health services。
- Substance use treatment。
- Telehealth。
- Rural vs urban differences。
不得仅凭机构数量认定真实服务可及性。

没有行程时间或交通数据时，不将地理距离解释为实际就医时间。

### Study 5 — Behavioral Health Treatment Episodes and Outcomes
结合 TEDS、MH-CLD 等真实数据。

研究：

- Treatment episode characteristics。
- Service settings。
- Referral patterns。
- Treatment completion。
- Discharge reasons。
- 人口分层及年度变化。
- Reporting coverage。
区分 episode counts、client counts 和 population estimates。

### Study 6 — Healthcare Utilization and System-Level Indicators
结合 CMS Medicare、Virginia 及 SAMHSA 的可比聚合指标。

研究：

- Geographic variation。
- Mental health-related utilization。
- Service demand。
- Healthcare spending，若有适用数据。
- Potential system-level associations。
仅在统计总体、年份、地理粒度和定义允许时做跨源比较。

不得将相关关系解释为因果关系。

### Study 7 — Healthcare Data Quality and Systems Governance
专门建立一个数据质量研究专题。

研究：

- Missingness。
- Suppression。
- Reporting lag。
- Duplicate records。
- Schema changes。
- State reporting coverage。
- Inconsistent measure definitions。
- Changes in reporting periods。
- Cross-source reconciliation。
该模块需要体现 Senior Data and Systems Analyst 的系统管理及数据治理能力。

## 8. 统计方法
根据不同研究设计，使用合适的方法：

- Descriptive statistics。
- Weighted estimates。
- Confidence intervals。
- Proportion comparisons。
- Trend analysis。
- Stratified analysis。
- Correlation analysis。
- Regression analysis，数据支持时。
- Sensitivity analysis。
- Multiple comparison adjustment，适用时。
- Missingness analysis。
- Data reconciliation。
复杂抽样调查必须遵守原始技术文档。

如果不能正确计算复杂抽样设计标准误，则使用官方发布估计和置信区间，不得假装普通 bootstrap 或简单随机抽样结果具有同等效力。

禁止：

- 将缺失值填成零。
- 将 suppressed values 还原为推测的个人数值。
- 跨年份比较不可比的调查定义。
- 将医院样本直接解释为全州人口。
- 将非代表性数据当作总体数据。
- 使用聚合数据进行个体临床预测。
- 伪造显著性或因果结论。
每个研究专题输出：

- Research question。
- Data sources。
- Cohort/population。
- Methodology。
- Results。
- Figures。
- Tables。
- Limitations。
- Reproducibility instructions。
- Policy/operational implications。

## 9. Streamlit 公网工作台
构建专业的英文交互式分析平台。

首页默认显示 Virginia 相关真实数据和国家基准。

导航：

- Executive Dashboard。
- Virginia State Hospitals。
- Community Services Boards。
- Mental Health Needs。
- Treatment Episodes。
- Facilities and Access。
- CMS Quality Benchmarking。
- Geographic Analysis。
- Demographic Analysis。
- Research Studies。
- Data Quality。
- Data Explorer。
- Source Catalog。
- Methodology。
功能：

- Year filters。
- State filters。
- Facility filters。
- CSB filters。
- Metric filters。
- Demographic filters。
- Interactive charts。
- Geospatial maps。
- Historical comparisons。
- Benchmark comparisons。
- Data freshness badges。
- CSV download。
- Excel download。
- Research result download。
- Official source links。
所有 Dashboard 指标必须来自经过验证的数据仓库或版本化聚合数据，而不是硬编码展示数字。

每张图表明确显示：

- Source agency。
- Observation period。
- Unit。
- Population。
- Missing/suppressed value policy。
如果指标没有数据，显示 Not Available 并解释原因。

视觉风格：

- Professional public-sector healthcare analytics。
- 清晰、克制、可信。
- Desktop 和 390px mobile responsive。
- Accessible colors。
- 不使用政府徽章造成官方身份误解。
公开 Demo 不提供患者级记录下载、不允许任意写入数据仓库。

## 10. Excel 分析工作簿
生成真实可用的：

`behavioral-health-analysis-workbook.xlsx`

至少包含：

- Executive Summary。
- KPI Definitions。
- Virginia Overview。
- State Hospital Capacity。
- CSB Performance。
- SAMHSA State Estimates。
- Treatment Episodes。
- Facility Services。
- CMS Quality Measures。
- National Benchmark。
- Data Quality。
- Data Sources。
- Methodology。
需要：

- Excel native formulas。
- Excel Tables。
- AutoFilters。
- Conditional formatting。
- Native charts。
- Clear units。
- Data source hyperlinks。
- Formula-driven selectors。
- Appropriate data validation。
支持情况下增加实际可用的 PivotTables 或 Power Pivot，不能仅声称存在。

Excel 关键 KPI 必须与 Python/SQL/Power BI 的口径一致。

## 11. 研究报告及管理层报告
生成以下英文 PDF：

### A. Management Executive Brief
文件：

`management-executive-brief.pdf`

一页。

包含：

- Objective。
- Key verified findings。
- Virginia system context。
- Operational implications。
- Data limitations。
- Recommended next steps。

### B. Full Public Health Research Report
文件：

`behavioral-health-research-report.pdf`

建议 15–25 页，根据真实分析结果调整。

包含：

- Abstract。
- Executive summary。
- Background。
- Data source inventory。
- Research methodology。
- Seven analytical studies。
- Virginia-specific findings。
- National benchmarks。
- Data quality。
- Limitations。
- Reproducibility。
- References。
不得为了达到页数而重复内容或填充无意义文字。

### C. Data and Systems Architecture Report
文件：

`data-systems-architecture-report.pdf`

包含：

- Architecture diagram。
- ETL design。
- Data modeling。
- Snowflake implementation。
- Power BI semantic model。
- Data governance。
- Quality checks。
- Deployment architecture。
- Security and privacy。
- Refresh and recovery strategy。

### D. Virginia Behavioral Health Operations Case Study
文件：

`virginia-behavioral-health-case-study.pdf`

重点研究 Virginia 州立医院及 CSB 运营问题。

所有报告结论必须由真实运行结果自动生成或经过核对。

保留可编辑报告源文件。

检查 PDF 页面排版、图表、分页和引用链接。

## 12. 项目目录结构
建议：

```
behavioral-health-analytics-lab/
  app/
  src/
    discovery/
    ingestion/
    validation/
    transformations/
    warehouse/
    analytics/
    reporting/
  config/
  data/
    manifests/
    fixtures/
    curated/
  sql/
    duckdb/
    snowflake/
    marts/
    quality/
  powerbi/
    project/
    dax/
    power_query/
    theme/
    validation/
  research/
    notebooks/
    studies/
    outputs/
  reports/
  tests/
    unit/
    integration/
    data_quality/
    statistical/
    e2e/
  docs/
  scripts/
  deploy/
  .github/workflows/
  README.md
  LICENSE
  DATA_LICENSES.md
  SECURITY.md
  CHANGELOG.md
  Dockerfile
  compose.yaml
  render.yaml
  pyproject.toml
  .env.example
  .gitignore
```
根据实际工程需要调整，但必须保持结构清晰。

## 13. 自动化测试
编写真正有意义的自动化测试。

覆盖：

- Source discovery。
- Download failures。
- Retry handling。
- Checksum verification。
- Schema validation。
- Schema drift。
- Duplicate detection。
- Idempotent ingestion。
- Null handling。
- Suppressed value handling。
- Data type conversion。
- Date normalization。
- Geographic crosswalk。
- Reporting period alignment。
- Dataset grain。
- SQL transformations。
- KPI calculations。
- Statistical methodology。
- Confidence interval handling。
- Data quality reconciliation。
- CSV export。
- Excel export。
- PDF generation。
- Public demo startup。
- Read-only public access。
- Sensitive information scanning。
- Desktop UI。
- 390px mobile UI。
分别建立：

- Fast CI tests。
- Real data integration tests。
- Optional Snowflake integration tests。
- Optional Power BI validation tests。
- Browser E2E tests。
CI 不依赖大型政府数据每次重新下载。

使用小型测试 fixtures 和合法可分发的版本化真实聚合样本。

真实数据验收必须与 synthetic fixtures 验收分开记录。

不得为了达到测试数量而增加无意义测试。

## 14. 部署
优先使用 Render Free。

公网服务：

`behavioral-health-analytics-lab`

要求：

- 不创建付费服务。
- 不修改已有 Render 服务。
- 不依赖本机电脑持续开机。
- 采用小型版本化分析数据。
- 避免在启动阶段下载大型原始数据。
- 控制内存和冷启动时间。
- 提供健康检查。
- 处理免费服务休眠。
- 不开放任意数据库写入。
- 不泄露环境变量。
完整研究数据和 Snowflake 集成可独立于公网 Demo。

若 Render Free 资源不足，优先优化聚合数据、Parquet 体积和加载方式。

不得直接升级付费。

CI 通过后才执行部署。

部署后进行实际公网 HTTP 检查和浏览器测试。

验证：

- HTTPS。
- 首页加载。
- Virginia Dashboard。
- SAMHSA 数据分析。
- CMS Quality Dashboard。
- Data Source Catalog。
- Filters。
- CSV/Excel downloads。
- Desktop layout。
- 390px mobile layout。
- Read-only security。
- Source provenance。
GitHub Release、Render 部署成功及公网可访问性分别核验。

不要只凭 HTTP 200 宣称所有业务功能通过。

## 15. GitHub 公开仓库及 Release
创建独立公开仓库：

`hwen020/behavioral-health-analytics-lab`

发布前检查：

- 所有代码。
- Git 历史。
- Commit metadata。
- GitHub Actions logs。
- Artifacts。
- Reports。
- Notebook outputs。
- Excel。
- Power BI files。
- Screenshots。
- Data files。
- Configuration files。
确保没有：

- 私人邮箱。
- 账户密码。
- Access Token。
- Snowflake credentials。
- 未授权数据。
- 患者信息。
- 真实企业客户信息。
- 私人文件路径。
- 不符合数据许可的重新分发内容。
README 必须包含：

- Project overview。
- Live Demo。
- Actual dashboard screenshots。
- Architecture。
- Data source inventory。
- Research highlights。
- Snowflake implementation。
- Power BI deliverables。
- SQL examples。
- Statistical methods。
- Data governance。
- Tests and CI。
- Local setup。
- Reproducibility。
- Data licenses。
- Known limitations。
- Independent research disclaimer。
完成后创建：

`v1.0.0`

Release assets 根据实际完成情况包含：

- Management Executive Brief。
- Full Research Report。
- Virginia Case Study。
- Systems Architecture Report。
- Excel Workbook。
- Power BI project/source archive。
- PBIX，仅真实生成并验收时。
- Data Source Inventory。
- Reproducibility Manifest。
- Validation Report。
若关键功能尚未完成，使用诚实的 preview 或 pre-release 版本，不要将未验收版本描述为完整正式发布。

## 16. Agent Engineering 开发记录
本项目同时纳入 Agent Engineering 研究。

必须从开始执行时记录真实开发过程。

建立：

`docs/agent-engineering/`

包括：

- ORIGINAL_REQUIREMENTS.md
- IMPLEMENTATION_PLAN.md
- EXECUTION_TIMELINE.jsonl
- TOOL_CALL_LOG.jsonl
- DATA_DISCOVERY_LOG.csv
- ERROR_AND_RETRY_LOG.csv
- HUMAN_INTERVENTIONS.csv
- TEST_EXECUTION_HISTORY.csv
- CI_HISTORY.csv
- DEPLOYMENT_HISTORY.csv
- REQUIREMENTS_TRACEABILITY_MATRIX.csv
- FINAL_ENGINEERING_RETROSPECTIVE.md
记录：

- 实际开始和结束时间。
- 开发阶段。
- 工具调用。
- 数据下载耗时。
- 数据清洗耗时。
- 构建耗时。
- 测试耗时。
- CI 运行次数。
- 失败次数。
- 重试次数。
- 人工登录次数。
- 数据源阻塞。
- Snowflake 验证情况。
- Power BI 验证情况。
- 部署耗时。
- 最耗时阶段。
- 最难解决的问题。
- 原因与解决方案。
如果环境支持合法导出 Copilot 原始会话，保存至本地私有审计目录。

原始会话、工具日志、可能包含账户信息的内容不得直接公开。

公开仓库仅包含经过脱敏的工程统计与复盘材料。

不得伪造无法获取的历史会话、时间戳或工具调用记录。

## 17. 分阶段执行
Phase 0 — Environment and Existing Project Inspection

Phase 1 — Official Data Source Discovery

Phase 2 — Real Data Download and Validation

Phase 3 — Data Warehouse and ETL

Phase 4 — Statistical Research Studies

Phase 5 — Snowflake Implementation

Phase 6 — Power BI Implementation

Phase 7 — Streamlit Dashboard

Phase 8 — Excel and PDF Reports

Phase 9 — Testing and Privacy Audit

Phase 10 — GitHub CI and Release

Phase 11 — Render Deployment and Public Verification

Phase 12 — Final Engineering Audit and Resume Materials

每完成一个 Phase 更新状态及证据。

可以并行处理互不依赖的数据源。

不要因为 Snowflake 或 Power BI 的人工授权阻塞而停止其他研究、报告和部署任务。

## 18. 最终交付验收表
最终必须输出真实结果，而不是预计结果。

表格包含：

- SAMHSA discovered datasets。
- SAMHSA downloaded datasets。
- SAMHSA analyzed datasets。
- DBHDS discovered datasets。
- DBHDS downloaded/extracted datasets。
- DBHDS analyzed datasets。
- CMS discovered datasets。
- CMS downloaded datasets。
- CMS analyzed datasets。
- Actual dataset years。
- Actual raw file count。
- Actual ingested rows by dataset。
- Warehouse tables。
- Research studies completed。
- Snowflake runtime verification。
- Power BI Desktop verification。
- PBIX availability。
- Power BI source project availability。
- DAX validation。
- Excel validation。
- PDF validation。
- Automated tests passed。
- Automated tests failed/skipped。
- GitHub Actions status。
- Latest commit SHA。
- Release version。
- Render deployment status。
- Live Demo verification。
- Desktop browser verification。
- 390px mobile verification。
- Privacy audit。
- Known limitations。
每项状态必须区分：

PASS / PARTIAL / BLOCKED / FAIL / NOT_APPLICABLE

每项附上可核验的证据链接、文件路径、测试日志或实际命令结果。

## 19. 简历与面试材料
根据最终真实完成的成果生成：

`docs/career/RESUME_BULLETS.md`

`docs/career/INTERVIEW_QUESTIONS_AND_ANSWERS.md`

`docs/career/TECHNICAL_PROJECT_WALKTHROUGH.md`

`docs/career/RESEARCH_FINDINGS.md`

职业材料目录默认保留在本地，不自动发布到公开仓库。

简历素材应包括：

- 2 条一页简历版本。
- 4–5 条扩展版。
- Data Analyst 版本。
- Systems Analyst 版本。
- Healthcare BI Analyst 版本。
- Research Data Analyst 版本。
- Data Engineer 版本。
必须使用真实可验证的量化结果。

不使用尚未完成的 Snowflake 或 Power BI 功能作为已掌握成果。

准备英文面试问题及答案，覆盖：

- How did you integrate datasets from multiple government agencies?
- How did you validate healthcare data quality?
- How did you handle missing and suppressed data?
- How did you design your data warehouse?
- How did you reconcile different reporting periods?
- How did you implement Snowflake SQL?
- How did you design Power BI semantic models and DAX measures?
- How would you monitor state psychiatric hospital capacity?
- How did you benchmark Virginia against national data?
- What methodological limitations did you encounter?
- How would you automate dashboard refreshes?
- How did you ensure privacy and reproducibility?
- What actionable findings emerged from the research?
答案必须基于本项目实际实现和实际发现。

## 20. 开始执行
现在开始执行整个项目。

首先检查：

1. 当前工作目录及磁盘空间。
2. 已安装开发环境。
3. 可复用项目。
4. GitHub 授权状态。
5. Render 授权状态。
6. Power BI Desktop 安装状态。
7. Snowflake 可用环境。
8. SAMHSA、Virginia DBHDS 和 CMS 官方数据源。
9. 数据源访问及许可条件。
10. Agent Engineering 日志目录。
建立实施计划后立即进入真实数据发现和下载，不要只返回计划。

在所有能够自主完成的阶段持续执行，直到获得真实可运行、可研究、可验证的交付物。

若遇到需要人工参与的操作，只报告具体阻塞、所需操作和已完成内容，不要无限循环重试。

未经许可不得产生费用，不得删除现有项目，不得清理其他项目 Docker 数据，不得覆盖现有数据库或云端服务。

最终提供实际 GitHub 链接、Release 链接、Live Demo 链接、全部报告、实际数据覆盖统计、测试证据、研究发现及未解决问题。

END OF TASK.