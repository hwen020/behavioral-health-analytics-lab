import openpyxl

from src.paths import DELIVERABLES, REPORTS


def test_workbook_has_verified_tabs():
    path = DELIVERABLES / "behavioral-health-analysis-workbook.xlsx"
    workbook = openpyxl.load_workbook(path, read_only=True)
    try:
        required = {"Executive Summary", "Virginia Overview", "Facility Services",
                    "CMS Quality", "Data Quality", "Data Sources", "KPI Definitions"}
        assert required <= set(workbook.sheetnames)
    finally:
        workbook.close()


def test_reports_are_nonempty_pdf():
    required = {
        "management-executive-brief.pdf",
        "behavioral-health-research-report.pdf",
        "data-systems-architecture-report.pdf",
        "virginia-behavioral-health-case-study.pdf",
    }
    for name in required:
        path = REPORTS / name
        assert path.read_bytes().startswith(b"%PDF-")
        assert path.stat().st_size > 1000
