import json
from datetime import datetime, timezone

import pandas as pd

from src.discovery.registry import load_registry
from src.paths import CURATED, MANIFESTS, ROOT
from src.transformations.cms_ipfqr import LABELS, MEASURES, SOURCE_ID

STATE_NAMES = {
    "AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas",
    "CA": "California", "CO": "Colorado", "CT": "Connecticut", "DE": "Delaware",
    "DC": "District of Columbia", "FL": "Florida", "GA": "Georgia", "HI": "Hawaii",
    "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "IA": "Iowa",
    "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana", "ME": "Maine",
    "MD": "Maryland", "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota",
    "MS": "Mississippi", "MO": "Missouri", "MT": "Montana", "NE": "Nebraska",
    "NV": "Nevada", "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico",
    "NY": "New York", "NC": "North Carolina", "ND": "North Dakota", "OH": "Ohio",
    "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island",
    "SC": "South Carolina", "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas",
    "UT": "Utah", "VT": "Vermont", "VA": "Virginia", "WA": "Washington",
    "WV": "West Virginia", "WI": "Wisconsin", "WY": "Wyoming", "PR": "Puerto Rico",
}


def main() -> None:
    CURATED.mkdir(parents=True, exist_ok=True)
    specs = load_registry(ROOT / "config" / "datasets.yml")
    source_catalog = pd.DataFrame([{
        "source_id": item.id,
        "agency": item.agency,
        "dataset": item.dataset,
        "kind": item.kind,
        "official_page": str(item.official_page),
        "artifact_url": str(item.artifact_url) if item.artifact_url else "",
        "format": item.format,
        "observation_period": item.observations,
        "access_note": item.access,
        "enabled": item.enabled,
        "notes": item.notes,
    } for item in specs])
    source_catalog.to_csv(CURATED / "source_catalog.csv", index=False)
    pd.DataFrame([
        {
            "geography_id": code,
            "geography_code": code,
            "geography_name": name,
            "geography_type": "state",
            "state": code,
        }
        for code, name in STATE_NAMES.items()
    ]).to_csv(CURATED / "dim_geography.csv", index=False)
    pd.DataFrame([{
        "measure_id": measure_id,
        "measure_label": LABELS[measure_id],
        "unit": unit,
        "direction": direction,
        "definition": LABELS[measure_id],
        "source_agency": "CMS",
        "source_id": SOURCE_ID,
    } for measure_id, _, unit, direction, _, _ in MEASURES]).to_csv(
        CURATED / "dim_measure.csv", index=False
    )
    quality = pd.read_csv(CURATED / "ipf_quality.csv")
    facility = pd.read_csv(CURATED / "facility_services.csv")
    cms_state = pd.read_csv(CURATED / "cms_state_quality.csv")
    checks = [
        ("cms_ipfqr", "nonempty_facility_rows", "PASS" if len(quality) else "FAIL",
         f"{len(quality)} long-form quality rows"),
        ("cms_ipfqr", "unique_facility_measure_period",
         "PASS" if quality["record_id"].is_unique else "FAIL",
         f"{quality.record_id.duplicated().sum()} duplicate keys"),
        ("cms_ipfqr", "source_id_complete",
         "PASS" if quality["source_id"].notna().all() else "FAIL",
         f"{quality.source_id.isna().sum()} missing source IDs"),
        ("cms_ipfqr", "suppressed_scores_preserved",
         "PASS" if quality["score_numeric"].isna().any() else "WARN",
         f"{quality.score_numeric.isna().sum()} unavailable numeric scores retained as missing"),
        ("cms_ipfqr_state", "state_benchmark_rows",
         "PASS" if len(cms_state) else "FAIL", f"{len(cms_state)} state-measure rows"),
        ("cms_ipfqr", "virginia_facilities_present",
         "PASS" if facility["state"].eq("VA").any() else "FAIL",
         f"{facility.state.eq('VA').sum()} Virginia facilities"),
    ]
    checked_at = datetime.now(timezone.utc).isoformat()
    pd.DataFrame([{
        "check_id": f"{source}-{name}",
        "dataset_id": source,
        "check_name": name,
        "status": status,
        "detail": detail,
        "checked_at": checked_at,
    } for source, name, status, detail in checks]).to_csv(
        CURATED / "data_quality.csv", index=False
    )
    pd.DataFrame(columns=[
        "year", "state", "measure_id", "estimate", "lower_ci", "upper_ci",
        "national_estimate", "measure_label", "unit", "observation_period",
        "population_group", "source_agency", "source_id",
    ]).to_csv(CURATED / "state_prevalence.csv", index=False)
    result = {
        "sources": len(source_catalog),
        "geographies": len(STATE_NAMES),
        "measures": len(MEASURES),
        "quality_checks": len(checks),
    }
    MANIFESTS.mkdir(parents=True, exist_ok=True)
    (MANIFESTS / "metadata_results.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
