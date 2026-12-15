import json
from pathlib import Path

import openpyxl
import pandas as pd
import pymupdf
from openpyxl.utils.cell import range_boundaries

from src.paths import CURATED, DELIVERABLES, REPORTS


def test_workbook_matches_curated_row_counts():
    workbook = openpyxl.load_workbook(
        DELIVERABLES / "behavioral-health-analysis-workbook.xlsx",
        data_only=False,
    )
    try:
        expected = {
            "Virginia Overview": "state_prevalence.csv",
            "State Hospital Capacity": "tdo_admissions.csv",
            "State System Performance": "state_system_performance.csv",
            "CSB Performance": "virginia_csb_statewide_history.csv",
            "Treatment Episodes": "virginia_teds_discharge_reasons_2024.csv",
            "DBHDS Snapshots": "dbhds_operational_snapshots.csv",
            "Facility Services": "facility_services.csv",
            "CMS Quality": "ipf_quality.csv",
            "Data Quality": "data_quality.csv",
            "Data Sources": "source_catalog.csv",
            "KPI Definitions": "dim_measure.csv",
            "Geography": "dim_geography.csv",
        }
        for sheet, filename in expected.items():
            frame = pd.read_csv(CURATED / filename)
            worksheet = workbook[sheet]
            table, = worksheet.tables.values()
            first_column, first_row, last_column, last_row = range_boundaries(table.ref)
            assert (first_column, first_row, last_column, last_row) == (
                1, 3, len(frame.columns), len(frame) + 3
            ), sheet
            assert [cell.value for cell in worksheet[3][:last_column]] == list(frame.columns), sheet
        assert "Board-level performance remains unavailable" in workbook["CSB Performance"]["A2"].value
        discharges = workbook["Treatment Episodes"]
        assert sum(discharges.cell(row, 4).value for row in range(4, 11)) == 14_774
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
