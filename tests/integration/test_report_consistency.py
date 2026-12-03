import json
from pathlib import Path

import openpyxl
import pandas as pd
import pymupdf

from src.paths import CURATED, DELIVERABLES, REPORTS


def _workbook_rows(workbook: openpyxl.Workbook, sheet: str, expected_columns: int) -> int:
    worksheet = workbook[sheet]
    first_data_row = 4
    last_row = worksheet.max_row
    assert all(worksheet.cell(3, column).value for column in range(1, expected_columns + 1))
    return max(0, last_row - first_data_row + 1)


def test_workbook_matches_curated_row_counts():
    workbook = openpyxl.load_workbook(
        DELIVERABLES / "behavioral-health-analysis-workbook.xlsx",
        read_only=True,
        data_only=False,
    )
    try:
        expected = {
            "Virginia Overview": len(pd.read_csv(CURATED / "state_prevalence.csv")),
            "State Hospital Capacity": len(pd.read_csv(CURATED / "tdo_admissions.csv")),
            "CSB Performance": len(pd.read_csv(CURATED / "state_system_performance.csv")),
            "DBHDS Snapshots": len(
                pd.read_csv(CURATED / "dbhds_operational_snapshots.csv")
            ),
            "Facility Services": len(pd.read_csv(CURATED / "facility_services.csv")),
            "CMS Quality": len(pd.read_csv(CURATED / "ipf_quality.csv")),
            "Data Quality": len(pd.read_csv(CURATED / "data_quality.csv")),
            "Data Sources": len(pd.read_csv(CURATED / "source_catalog.csv")),
            "KPI Definitions": len(pd.read_csv(CURATED / "dim_measure.csv")),
            "Geography": len(pd.read_csv(CURATED / "dim_geography.csv")),
        }
        for sheet, row_count in expected.items():
            columns = workbook[sheet].max_column
            assert _workbook_rows(workbook, sheet, columns) == row_count
    finally:
        workbook.close()


def test_reports_match_current_verified_findings():
    findings = json.loads(
        Path("research/studies/cms_research_results.json").read_text(encoding="utf-8")
    )
    quality = pd.read_csv(CURATED / "ipf_quality.csv")
    with pymupdf.open(REPORTS / "management-executive-brief.pdf") as document:
        text = "\n".join(page.get_text() for page in document)
    assert f"{len(quality):,}" in text
    assert str(findings["virginia_facility_count"]) in text
    assert "Independent research project" in text


def test_research_report_contains_measure_periods_and_limitations():
    with pymupdf.open(REPORTS / "behavioral-health-research-report.pdf") as document:
        text = "\n".join(page.get_text() for page in document)
    assert "2023-2024" in text or "2023–2024" in text
    assert "FY2024" in text or "FY2015" in text
    assert "unsupported composite hospital" in text.lower()
    assert "ranking." in text.lower()
    assert "caus" in text.lower()
