from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

import pandas as pd
from openpyxl.chart import LineChart, Reference
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.table import Table as ExcelTable

from src.paths import CURATED, DELIVERABLES, REPORTS

NAVY = "173854"
TEAL = "177E89"
TEDS_DETAIL = (
    "https://www.samhsa.gov/data/sites/default/files/reports/rpt57364/"
    "2024-teds-annual-detailed-tables.pdf"
)
DBHDS_CSB_DIRECTORY = "https://dbhds.virginia.gov/developmental-services/training-centers/"
DBHDS_BED_CENSUS = "https://dbhds.virginia.gov/wp-content/uploads/2026/01/Bed-Census-2026.pdf"
URS_VIRGINIA = "https://www.samhsa.gov/data/sites/default/files/reports/rpt57241/Virginia.pdf"
CMS_GEOGRAPHIC = (
    "https://data.cms.gov/summary-statistics-on-use-and-payments/"
    "medicare-geographic-comparisons/medicare-geographic-variation-by-national-state-county"
)


def _read(name: str) -> pd.DataFrame:
    return pd.read_csv(CURATED / name)


def build_workbook(path: Path = DELIVERABLES / "behavioral-health-analysis-workbook.xlsx") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    benchmarks = _read("cms_state_quality.csv")
    virginia_benchmarks = benchmarks.loc[
        benchmarks["state"].eq("VA") & benchmarks["national_estimate"].notna(),
        ["measure_label", "estimate", "national_estimate", "unit", "observation_period"],
    ].copy()
    virginia_benchmarks["Virginia minus national"] = [
        f'=IF(COUNT(B{row}:C{row})=2,B{row}-C{row},"")'
        for row in range(4, 4 + len(virginia_benchmarks))
    ]
    sources = {
        "Executive Summary": _read("state_prevalence.csv"),
        "Virginia Overview": _read("state_prevalence.csv"),
        "State Hospital Capacity": _read("tdo_admissions.csv"),
        "State System Performance": _read("state_system_performance.csv"),
        "CSB Performance": _read("virginia_csb_statewide_history.csv"),
        "Treatment Episodes": _read("virginia_teds_discharge_reasons_2024.csv"),
        "DBHDS Snapshots": _read("dbhds_operational_snapshots.csv"),
        "Facility Services": _read("facility_services.csv"),
        "CMS Quality": _read("ipf_quality.csv"),
        "National Benchmark": virginia_benchmarks,
        "SAMHSA State Estimates": _read("state_prevalence.csv"),
        "Data Quality": _read("data_quality.csv"),
        "Data Sources": _read("source_catalog.csv"),
        "KPI Definitions": _read("dim_measure.csv"),
        "Geography": _read("dim_geography.csv"),
        "Methodology": pd.DataFrame({
            "Comparison rule": [
                "CMS benchmarks use the published measure, unit and reporting window.",
                "NSDUH confidence intervals are the published survey intervals.",
                "TDO admissions count events. DBHDS forensic snapshots apply to the stated date.",
            ],
        }),
    }
    with pd.ExcelWriter(path, engine="openpyxl") as writer:
        for index, (sheet, frame) in enumerate(sources.items(), start=1):
            frame.to_excel(writer, sheet_name=sheet, index=False, startrow=2)
            worksheet = writer.sheets[sheet]
            worksheet["A1"] = f"Behavioral Health Analytics — {sheet}"
            worksheet["A1"].font = Font(bold=True, size=15, color=NAVY)
            worksheet.freeze_panes = "A4"
            if not frame.empty:
                table_range = f"A3:{worksheet.cell(3 + len(frame), len(frame.columns)).coordinate}"
                worksheet.add_table(
                    ExcelTable(displayName=f"BehavioralHealth{index}", ref=table_range)
                )
            if frame.shape[1]:
                worksheet.row_dimensions[3].height = 36
                for cell in worksheet[3]:
                    cell.font = Font(bold=True, color="FFFFFF")
                    cell.fill = PatternFill("solid", fgColor=TEAL)
                    cell.alignment = Alignment(wrap_text=True, vertical="center")
            for column in worksheet.columns:
                values = [len(str(cell.value or "")) for cell in column]
                worksheet.column_dimensions[column[0].column_letter].width = min(
                    max(max(values) + 2, 12), 45
                )
            if sheet == "Virginia Overview" and len(frame):
                value_col = list(frame.columns).index("estimate") + 1
                start = 4
                end = 3 + len(frame)
                worksheet.conditional_formatting.add(
                    f"{worksheet.cell(start, value_col).column_letter}{start}:"
                    f"{worksheet.cell(end, value_col).column_letter}{end}",
                    ColorScaleRule(start_type="min", start_color="F7FBFF",
                                   end_type="max", end_color="177E89"),
                )
            if sheet == "Data Sources":
                for name in ("official_page", "artifact_url"):
                    column = frame.columns.get_loc(name) + 1
                    for (cell,) in worksheet.iter_rows(min_row=4, min_col=column, max_col=column):
                        if isinstance(cell.value, str) and cell.value.startswith("https://"):
                            cell.hyperlink = cell.value
                            cell.style = "Hyperlink"
            if sheet == "CSB Performance":
                worksheet["A2"] = "Historical statewide counts. Board-level performance remains unavailable."
                worksheet["A2"].hyperlink = DBHDS_CSB_DIRECTORY
                worksheet["A2"].style = "Hyperlink"
            if sheet == "Treatment Episodes":
                worksheet["A2"] = "Reported 2024 Virginia discharges, age 12+. Tables 19.3a and 19.3b."
                worksheet["A2"].hyperlink = f"{TEDS_DETAIL}#page=764"
                worksheet["A2"].style = "Hyperlink"
            if sheet == "National Benchmark" and len(frame):
                last_row = 3 + len(frame)
                worksheet["H3"] = "Select a CMS measure"
                worksheet["H4"] = frame["measure_label"].iat[0]
                worksheet["I3"] = "Virginia minus national"
                worksheet["J3"] = "Source unit"
                worksheet["I4"] = (
                    f'=IFERROR(INDEX(F4:F{last_row},MATCH(H4,A4:A{last_row},0)),"")'
                )
                worksheet["J4"] = (
                    f'=IFERROR(INDEX(D4:D{last_row},MATCH(H4,A4:A{last_row},0)),"")'
                )
                worksheet.column_dimensions["H"].width = 45
                worksheet.column_dimensions["I"].width = 25
                worksheet.column_dimensions["J"].width = 32
                for cell, in worksheet.iter_rows(min_row=4, max_row=last_row, max_col=1):
                    cell.alignment = Alignment(wrap_text=True, vertical="center")
                    worksheet.row_dimensions[cell.row].height = 30
                selector = DataValidation(type="list", formula1=f"$A$4:$A${last_row}")
                selector.showErrorMessage = True
                worksheet.add_data_validation(selector)
                selector.add("H4")
            if sheet == "State Hospital Capacity" and len(frame):
                year = frame.columns.get_loc("fiscal_year") + 1
                admissions = frame.columns.get_loc("total_state_hospital_tdo_admissions") + 1
                chart = LineChart()
                chart.title = "Virginia state hospital TDO admissions by fiscal year"
                chart.add_data(Reference(worksheet, min_col=admissions, min_row=3,
                                         max_row=3 + len(frame)), titles_from_data=True)
                chart.set_categories(Reference(worksheet, min_col=year, min_row=4,
                                               max_row=3 + len(frame)))
                chart.legend = None
                chart.varyColors = False
                chart.series[0].smooth = False
                chart.series[0].graphicalProperties.line.solidFill = TEAL
                chart.y_axis.scaling.min = 0
                chart.x_axis.delete = False
                chart.y_axis.delete = False
                chart.x_axis.tickLblPos = "low"
                chart.y_axis.tickLblPos = "nextTo"
                anchor = f"A{len(frame) + 6}"
                worksheet.add_chart(chart, anchor)


def _pdf(path: Path, pages: list[tuple[str, list[str], list[list[str]]]]) -> None:
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

    styles = getSampleStyleSheet()
    styles["BodyText"].fontSize = 9.5
    styles["BodyText"].leading = 13
    cell_style = ParagraphStyle("TableCell", parent=styles["BodyText"], fontSize=8, leading=10)
    story = []
    for index, (title, paragraphs, rows) in enumerate(pages):
        if index:
            story.append(PageBreak())
        story.extend([Paragraph("BEHAVIORAL HEALTH DATA & SYSTEMS ANALYTICS LAB", styles["Normal"]),
                      Paragraph(title, styles["Title"]), Spacer(1, 10)])
        for paragraph in paragraphs:
            story.append(Paragraph(paragraph, styles["BodyText"]))
            story.append(Spacer(1, 6))
        if rows:
            cells = [[Paragraph(cell, cell_style) for cell in row] for row in rows]
            column_count = len(rows[0])
            first_column = 200
            table = Table(
                cells, repeatRows=1, hAlign="LEFT",
                colWidths=[first_column] + [(456 - first_column) / (column_count - 1)]
                * (column_count - 1),
            )
            table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#D4E8EE")),
                ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#8AA6AE")),
                ("FONTSIZE", (0, 0), (-1, -1), 8),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F3F6F7")]),
            ]))
            story.append(table)
    path.parent.mkdir(parents=True, exist_ok=True)
    SimpleDocTemplate(str(path), pagesize=letter, title=pages[0][0]).build(story)


def build_reports(output_dir: Path = REPORTS) -> None:
    prevalence = _read("state_prevalence.csv")
    quality = _read("ipf_quality.csv")
    state_quality = _read("cms_state_quality.csv")
    sources = _read("source_catalog.csv")
    discharges = _read("virginia_teds_discharge_reasons_2024.csv")
    directory = _read("virginia_csb_official_directory_20261215.csv")
    readmissions = _read("virginia_urs_civil_readmissions_fy2025.csv")
    medicare = _read("original_medicare_inpatient_2024_comparison.csv")
    disclaimer = (
        "Independent research project based on publicly available government data. "
        "Not affiliated with or endorsed by SAMHSA, Virginia DBHDS, or CMS."
    )
    provenance_rows = [["Agency", "Dataset", "Year / period"]]
    for row in sources.itertuples():
        label = escape(row.dataset)
        if isinstance(row.official_page, str) and row.official_page.startswith("https://"):
            label = f'<link href={quoteattr(row.official_page)} color="#177E89">{label}</link>'
        provenance_rows.append([escape(row.agency), label, escape(row.observation_period)])
    provenance_rows.extend([
        ["SAMHSA", f'<link href="{TEDS_DETAIL}#page=764">Virginia discharge reasons</link>', "CY2024"],
        ["SAMHSA", f'<link href="{URS_VIRGINIA}#page=29">Virginia URS civil readmissions</link>', "FY2025"],
        ["DBHDS", f'<link href="{DBHDS_CSB_DIRECTORY}">CSB/BHA locations served</link>', "Checked December 2026"],
        ["CMS", f'<link href="{CMS_GEOGRAPHIC}">Original Medicare geographic variation</link>', "CY2024"],
    ])
    summary = [
        (
            f"This build analyzes {len(quality):,} verified CMS facility-measure observations "
            f"from {quality['facility_id'].nunique():,} facilities, including "
            f"{quality[quality['state'].eq('VA')]['facility_id'].nunique()} Virginia facilities."
        ),
        "Missing or suppressed values are not converted to zero. Cross-source results are descriptive and do not establish causality.",
        (
            "SAMHSA NSDUH 2023–2024 official state estimates are now included for any mental "
            "illness, serious mental illness, and major depressive episode among adults."
        ),
        (
            "Virginia DBHDS FY2024/FY2025 annual-report counts and FY2015–FY2024 TDO admissions "
            "are included with report page citations."
        ),
        disclaimer,
    ]
    virginia_quality = state_quality[state_quality["state"].eq("VA")]
    benchmark_rows = [["Virginia Measure", "Virginia", "National", "Gap", "Unit"]]
    benchmark_rows.extend(
        virginia_quality[
            ["measure_label", "estimate", "national_estimate", "unit"]
        ].dropna(subset=["national_estimate"]).assign(
            gap=lambda frame: frame["estimate"] - frame["national_estimate"]
        )[["measure_label", "estimate", "national_estimate", "gap", "unit"]]
        .assign(gap=lambda frame: frame["gap"].map(lambda value: f"{value:.2f}"))
        .astype(str).values.tolist()
    )
    _pdf(output_dir / "management-executive-brief.pdf", [
        ("Management Executive Brief", [
            "Objective. Summarize Virginia behavioral health needs, inpatient quality and "
            "state hospital operations using official aggregate releases.",
            *summary,
            "Use the DBHDS admissions series alongside dated capacity snapshots when planning "
            "hospital operations. Compare CMS measures within their own reporting windows.",
            f'<link href="{DBHDS_BED_CENSUS}">Source: DBHDS Bed Census 2026.</link>',
            "Next steps. Obtain a verified DBHDS community services export to assess access "
            "and use comparable historical releases to measure changes in reporting coverage.",
        ], []),
    ])
    research_pages = [
        ("Abstract and Scope", summary, []),
        ("Data Sources and Methodology", [
            "Official source pages, artifact checksums, observation periods, and transformations are versioned.",
            "Complex-survey point estimates and confidence intervals use official published estimates where available.",
            "Client records, treatment episodes, facilities, and state population estimates are retained at their distinct grains.",
        ], provenance_rows),
        ("Behavioral Health Treatment Needs", [
            "The curated prevalence table preserves each official estimate, unit, confidence interval, and source identifier.",
            "Virginia-to-national gaps are calculated only when the geographic and reporting-period definitions align.",
        ], [["Year", "State", "Measure", "Estimate"]] +
        prevalence[["year", "state", "measure_id", "estimate"]].assign(
            estimate=lambda frame: frame["estimate"].map(lambda value: f"{value:.2f}")
        ).astype(str).values.tolist()),
        ("Facility and Quality Evidence", [
            "Facility service and CMS quality results are displayed without creating an unsupported composite hospital ranking.",
        ], benchmark_rows),
        ("Virginia Facility Detail Sample", [
            "Rows below are an extract from the validated Virginia facility-level CMS source, not a ranking.",
        ], [["Virginia Facility", "Measure", "Score"]] +
        quality[quality["state"].eq("VA")][
            ["facility_name", "measure_id", "score_text"]
        ].head(30).astype(str).values.tolist()),
        ("Virginia State Hospital and System Operations", [
            "The DBHDS Bed Census 2026 report supports an FY2015–FY2024 TDO/admission series and dated operational snapshots.",
            "FY2024 and FY2025 annual reports preserve unduplicated client/service counts at their official program definitions.",
        ], [
            ["Fiscal year", "State hospital TDO admissions", "Share of TDO admissions to state hospitals"]
        ] + _read("tdo_admissions.csv")[
            ["fiscal_year", "total_state_hospital_tdo_admissions",
             "percent_tdo_admits_state_hospitals"]
        ].astype(str).values.tolist()),
        ("Data Quality and Limitations", [
            "Reporting coverage, missingness, suppression, measure-direction changes, and period alignment are explicit.",
            f"Of {len(quality):,} CMS facility-measure rows, "
            f"{quality['score_numeric'].isna().sum():,} have an unavailable numeric score.",
            "No patient-level matching, diagnosis, or causal inference is performed.",
            "Snowflake and Power BI runtime validation are separate from DuckDB and source-archive validation.",
        ], []),
        ("Community Access, Treatment Episodes and Utilization", [
            f'<link href="{DBHDS_CSB_DIRECTORY}">DBHDS lists {len(directory)} CSBs/BHAs and '
            "their service locations</link>. The directory supports geographic context. Board-level "
            "service use, waiting times and catchment population denominators remain unavailable.",
            f'<link href="{TEDS_DETAIL}#page=764">TEDS Tables 19.3a/b</link> report '
            f"{discharges['discharges'].sum():,} Virginia discharge episodes aged 12 or older in 2024. "
            "Admissions and discharges are separate event counts. The published percentages use the "
            "reported discharge total as denominator.",
            f'<link href="{URS_VIRGINIA}#page=29">Virginia FY2025 URS</link> reports civil '
            f"state-hospital readmissions of {readmissions.iloc[0].published_percent}% within 30 days "
            f"and {readmissions.iloc[1].published_percent}% within 180 days. These are separate "
            "from TEDS discharge dispositions. Virginia reports missing community admissions "
            "from some providers in May and June during a system transition.",
            f'<link href="{CMS_GEOGRAPHIC}">CMS Original Medicare</link> reports all-cause inpatient '
            "covered stays per 1,000 beneficiaries. The comparison below matches year and age band. "
            "Psychiatric-specific utilization and matched NSDUH/DBHDS denominators remain unavailable.",
        ], [["Geography", "Age", "Original Medicare beneficiaries", "Covered stays per 1,000"]] +
        medicare[["geography", "age_band", "original_medicare_beneficiaries",
                  "covered_inpatient_stays_per_1000"]].assign(
            age_band=lambda frame: frame["age_band"].map(escape),
            covered_inpatient_stays_per_1000=lambda frame:
                frame["covered_inpatient_stays_per_1000"].map(lambda value: f"{value:.2f}"),
        ).astype(str).values.tolist()),
    ]
    _pdf(output_dir / "behavioral-health-research-report.pdf", research_pages)
    _pdf(output_dir / "data-systems-architecture-report.pdf", [
        ("Data and Systems Architecture", [
            "Official discovery feeds immutable raw artifacts, schema profiling, staging, analytical tables, and governed exports.",
            "DuckDB is the reproducible local warehouse; Snowflake DDL mirrors the logical model for optional deployment.",
            "The isolated Snowflake acceptance exercised real migration and scheduled quality checks. "
            "Power BI Desktop refreshed its published aggregate model. The public dashboard reads "
            "its verified curated files independently.",
            "The public demo consumes only verified aggregate CSV data and exposes read-only downloads.",
        ], [
            ["Pipeline stage", "Input or output"],
            ["Discovery and acquisition", "Official agency catalogs → checksummed source artifacts"],
            ["Transformation", "Validated source artifacts → curated aggregate CSV tables"],
            ["Warehouse and quality", "Curated tables → DuckDB facts, dimensions and reconciliation"],
            ["Delivery", "Curated data and reconciled results → dashboard, workbook and PDF reports"],
        ]),
        ("Quality, Privacy, and Recovery", [
            "Downloads use bounded retries, content-length checks, SHA-256 checksums, idempotent manifesting, and atomic warehouse publication.",
            "Public content excludes PHI, credentials, and raw restricted files. Failed ingestion does not replace previously validated outputs.",
        ], []),
    ])
    _pdf(output_dir / "virginia-behavioral-health-case-study.pdf", [
        ("Virginia Behavioral Health Operations Case Study", [
            "FY2015–FY2024 DBHDS state-hospital TDO admissions rose from 2,192 to 2,378 overall after peaking at 6,649 in FY2019; the FY2024 count was 64.2% below the peak.",
            "The FY2024 share of TDO admissions entering state hospitals was 11.5%, compared with 23.9% in FY2019; this is a service-flow measure, not prevalence.",
            "As of December 23, 2024, 60.2% of Virginia state hospital beds were occupied by patients with a forensic legal status.",
            "Census, licensed capacity, and waitlist are separate operational measures and are not population prevalence.",
            "No inferential trend model is applied to ten annual aggregate observations.",
            f'<link href="{DBHDS_BED_CENSUS}">Source: DBHDS Bed Census 2026.</link>',
        ], []),
    ])


def build_all() -> None:
    build_workbook()
    build_reports()
