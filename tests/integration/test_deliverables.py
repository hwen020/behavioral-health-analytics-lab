import openpyxl
import pymupdf

from src.paths import DELIVERABLES, REPORTS
from src.reporting.reports import build_reports, build_workbook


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


def test_generated_workbook_preserves_benchmark_and_source_scope(tmp_path):
    path = tmp_path / "behavioral-health-analysis-workbook.xlsx"
    build_workbook(path)
    workbook = openpyxl.load_workbook(path)
    try:
        benchmark = workbook["National Benchmark"]
        assert benchmark["F4"].value == '=IF(COUNT(B4:C4)=2,B4-C4,"")'
        assert benchmark["D4"].value
        assert benchmark["E4"].value
        assert next(iter(benchmark.tables.values())).ref.startswith("A3:F")
        assert benchmark["H4"].value == benchmark["A4"].value
        assert benchmark["I4"].data_type == "f"
        assert "H4" in benchmark.data_validations.dataValidation[0]
        assert workbook["State Hospital Capacity"]._charts
        assert workbook["Data Sources"]["E4"].hyperlink.target.startswith("https://")
        assert "statewide" in workbook["CSB Performance"]["A2"].value
        assert workbook["Treatment Episodes"]["A2"].hyperlink.target.endswith("#page=764")
    finally:
        workbook.close()


def test_generated_reports_have_readable_pages_and_source_links(tmp_path):
    build_reports(tmp_path)
    reports = sorted(tmp_path.glob("*.pdf"))
    assert len(reports) == 4
    for path in reports:
        with pymupdf.open(path) as report:
            for page in report:
                assert page.get_text().strip()
                for word in page.get_text("words"):
                    assert page.rect.contains(pymupdf.Rect(word[:4])), (path.name, word)
            if path.name == "management-executive-brief.pdf":
                assert len(report) == 1
            if path.name == "behavioral-health-research-report.pdf":
                links = {link.get("uri") for page in report for link in page.get_links()}
                assert "https://datatools.samhsa.gov/saes/state" in links
