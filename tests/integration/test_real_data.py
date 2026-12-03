import pandas as pd
import json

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


def test_nsduh_state_estimates_preserve_official_uncertainty():
    estimates = pd.read_csv(CURATED / "state_prevalence.csv")
    state = estimates[estimates["state"].eq("Virginia")]
    assert state.measure_id.nunique() == 3
    assert state.lower_ci.lt(state.estimate).all()
    assert state.upper_ci.gt(state.estimate).all()
    assert state.source_agency.eq("SAMHSA").all()


def test_dbhds_extracts_have_page_provenance():
    for filename in ("state_system_performance.csv", "dbhds_operational_snapshots.csv"):
        frame = pd.read_csv(CURATED / filename)
        assert frame.report_page.notna().all()
        assert frame.source_url.str.startswith("https://").all()
    tdo = pd.read_csv(CURATED / "tdo_admissions.csv")
    assert tdo.fiscal_year.min() == 2015
    assert tdo.fiscal_year.max() == 2024
    assert tdo.fiscal_year.is_unique


def test_official_export_manifests_have_checksums():
    dbhds = json.loads(
        (CURATED.parent / "manifests" / "dbhds_report_manifest.json").read_text(
            encoding="utf-8"
        )
    )
    assert len(dbhds["reports"]) == 3
    assert all(len(item["sha256"]) == 64 for item in dbhds["reports"])
    nsduh = [
        json.loads(line)
        for line in (
            CURATED.parent / "manifests" / "samhsa_interactive_exports.jsonl"
        ).read_text(encoding="utf-8").splitlines()
    ]
    assert len(nsduh) == 5
    assert all(item["status"] == "PASS" and len(item["sha256"]) == 64 for item in nsduh)
