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


def test_virginia_aggregate_pages_expose_published_counts():
    app = AppTest.from_file(str(ROOT / "app" / "streamlit_app.py")).run(timeout=60)
    app.sidebar.radio[0].set_value("Treatment Episodes").run(timeout=60)
    assert not app.exception
    admissions = app.dataframe[0].value
    assert admissions["year"].tolist() == list(range(2014, 2025))
    assert admissions.iloc[-1]["admissions"] == 17602
    app.sidebar.radio[0].set_value("Community Services Boards").run(timeout=60)
    assert not app.exception
    assert any("deduplicated across boards" in caption.value for caption in app.caption)


def test_virginia_facility_survey_matches_published_counts():
    app = AppTest.from_file(str(ROOT / "app" / "streamlit_app.py")).run(timeout=60)
    app.sidebar.radio[0].set_value("Facilities and Access").run(timeout=60)
    app.selectbox[0].set_value("VA").run(timeout=60)
    assert not app.exception
    survey = app.dataframe[1].value
    assert survey["facilities"].tolist() == [383, 309]
    assert survey["telehealth_facilities"].tolist() == [308, 253]
    assert (100 * survey["telehealth_facilities"] / survey["facilities"]).round(1).equals(
        survey["telehealth_pct"]
    )


def test_all_dashboard_pages_are_read_only_and_render():
    for page in PAGES:
        # Start at the dashboard each time so AppTest need not serialize another
        # page's formatted widget choices during navigation.
        app = AppTest.from_file(str(ROOT / "app" / "streamlit_app.py")).run(timeout=60)
        app.sidebar.radio[0].set_value(page).run(timeout=60)
        assert not app.exception, f"{page}: {app.exception}"
        assert app.header[0].value == page
        assert not app.text_input, page
        assert not app.text_area, page


def test_mental_health_filters_and_exports_match_visible_scope():
    app = AppTest.from_file(str(ROOT / "app" / "streamlit_app.py")).run(timeout=60)
    app.sidebar.radio[0].set_value("Mental Health Needs").run(timeout=60)
    assert not app.exception
    app.multiselect[0].set_value([2024]).run(timeout=60)
    app.selectbox[0].set_value("Virginia").run(timeout=60)
    assert app.selectbox[0].value == "Virginia"
    assert any("2023–24" in caption.value for caption in app.caption)
