import pandas as pd

from src.paths import CURATED


def test_curated_data_has_traceable_provenance():
    for filename in ("cms_state_quality.csv", "facility_services.csv", "ipf_quality.csv"):
        frame = pd.read_csv(CURATED / filename)
        assert len(frame) > 0
        assert frame["source_id"].notna().all()
        assert frame["observation_period"].notna().all()
        assert "source_agency" in frame.columns


def test_source_catalog_uses_official_government_domains():
    sources = pd.read_csv(CURATED / "source_catalog.csv")
    allowed = (".gov", ".mil")
    assert all(str(url).startswith("https://") and any(domain in str(url) for domain in allowed)
               for url in sources["official_page"])
