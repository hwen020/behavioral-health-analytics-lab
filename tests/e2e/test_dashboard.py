from streamlit.testing.v1 import AppTest

from src.paths import ROOT


PAGES = [
    "Executive Dashboard",
    "Virginia State Hospitals",
    "Community Services Boards",
    "Mental Health Needs",
    "Treatment Episodes",
    "Facilities and Access",
    "CMS Quality Benchmarking",
    "Geographic Analysis",
    "Demographic Analysis",
    "Research Studies",
    "Data Quality",
    "Data Explorer",
    "Source Catalog",
    "Methodology",
]


def test_all_dashboard_pages_are_read_only_and_render():
    app = AppTest.from_file(str(ROOT / "app" / "streamlit_app.py")).run(timeout=60)
    for page in PAGES:
        app.sidebar.radio[0].set_value(page).run(timeout=60)
        assert not app.exception, f"{page}: {app.exception}"
        assert app.header[0].value == page
    assert not app.text_input
    assert not app.text_area
