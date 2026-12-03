from pathlib import Path

import pandas as pd
from openpyxl.formatting.rule import ColorScaleRule
from openpyxl.styles import Font, PatternFill
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from src.paths import CURATED, DELIVERABLES, REPORTS

NAVY = "173854"
TEAL = "177E89"


def _read(name: str) -> pd.DataFrame:
    return pd.read_csv(CURATED / name)


def build_workbook(path: Path = DELIVERABLES / "behavioral-health-analysis-workbook.xlsx") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    sources = {
        "Executive Summary": _read("state_prevalence.csv"),
        "Virginia Overview": _read("state_prevalence.csv"),
        "State Hospital Capacity": _read("tdo_admissions.csv"),
        "CSB Performance": _read("state_system_performance.csv"),
        "DBHDS Snapshots": _read("dbhds_operational_snapshots.csv"),
        "Facility Services": _read("facility_services.csv"),
        "CMS Quality": _read("ipf_quality.csv"),
        "Data Quality": _read("data_quality.csv"),
        "Data Sources": _read("source_catalog.csv"),
        "KPI Definitions": _read("dim_measure.csv"),
        "Geography": _read("dim_geography.csv"),
    }
    with pd.ExcelWriter(path, engine="openpyxl") as writer:
        for sheet, frame in sources.items():
            frame.to_excel(writer, sheet_name=sheet, index=False, startrow=2)
            worksheet = writer.sheets[sheet]
            worksheet["A1"] = f"Behavioral Health Analytics — {sheet}"
            worksheet["A1"].font = Font(bold=True, size=15, color=NAVY)
            worksheet.freeze_panes = "A4"
            worksheet.auto_filter.ref = worksheet.dimensions
            if frame.shape[1]:
                worksheet.row_dimensions[3].height = 24
                for cell in worksheet[3]:
                    cell.font = Font(bold=True, color="FFFFFF")
                    cell.fill = PatternFill("solid", fgColor=TEAL)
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


def _pdf(path: Path, pages: list[tuple[str, list[str], list[list[str]]]]) -> None:
    styles = getSampleStyleSheet()
    styles["BodyText"].fontSize = 9.5
    styles["BodyText"].leading = 13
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
            table = Table(rows, repeatRows=1, hAlign="LEFT")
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


def build_reports() -> None:
    prevalence = _read("state_prevalence.csv")
    quality = _read("ipf_quality.csv")
    state_quality = _read("cms_state_quality.csv")
    sources = _read("source_catalog.csv")
    disclaimer = (
        "Independent research project based on publicly available government data. "
        "Not affiliated with or endorsed by SAMHSA, Virginia DBHDS, or CMS."
    )
    provenance_rows = [["Agency", "Dataset", "Year / period"]]
    provenance_rows.extend(sources[["agency", "dataset", "observation_period"]]
                           .fillna("Not available").astype(str).values.tolist())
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
        .astype(str).values.tolist()
    )
    _pdf(REPORTS / "management-executive-brief.pdf", [
        ("Management Executive Brief", summary, provenance_rows),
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
        prevalence[["year", "state", "measure_id", "estimate"]].astype(str).values.tolist()),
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
            "No patient-level matching, diagnosis, or causal inference is performed.",
            "Snowflake and Power BI runtime validation are separate from DuckDB and source-archive validation.",
        ], []),
    ]
    _pdf(REPORTS / "behavioral-health-research-report.pdf", research_pages)
    _pdf(REPORTS / "data-systems-architecture-report.pdf", [
        ("Data and Systems Architecture", [
            "Official discovery feeds immutable raw artifacts, schema profiling, staging, analytical tables, and governed exports.",
            "DuckDB is the reproducible local warehouse; Snowflake DDL mirrors the logical model for optional deployment.",
            "The public demo consumes only verified aggregate CSV data and exposes read-only downloads.",
        ], []),
        ("Quality, Privacy, and Recovery", [
            "Downloads use bounded retries, content-length checks, SHA-256 checksums, idempotent manifesting, and atomic warehouse publication.",
            "Public content excludes PHI, credentials, and raw restricted files. Failed ingestion does not replace previously validated outputs.",
        ], []),
    ])
    _pdf(REPORTS / "virginia-behavioral-health-case-study.pdf", [
        ("Virginia Behavioral Health Operations Case Study", [
            "FY2015–FY2024 DBHDS state-hospital TDO admissions rose from 2,192 to 2,378 overall after peaking at 6,649 in FY2019; the FY2024 count was 64.2% below the peak.",
            "The FY2024 share of TDO admissions entering state hospitals was 11.5%, compared with 23.9% in FY2019; this is a service-flow measure, not prevalence.",
            "As of December 23, 2024, 60.2% of Virginia state hospital beds were occupied by patients with a forensic legal status.",
            "Census, licensed capacity, and waitlist are separate operational measures and are not population prevalence.",
            "No inferential trend model is applied to ten annual aggregate observations.",
        ], []),
    ])


def build_all() -> None:
    build_workbook()
    build_reports()
