import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

from src.paths import CURATED, MANIFESTS, RAW, ROOT

NSDUH_STATE_FILES = [
    "nsduh-any-mental-illness.csv",
    "nsduh-serious-mental-illness.csv",
    "nsduh-major-depressive-episode.csv",
]
NSDUH_NATIONAL_FILES = [
    "nsduh-any-mental-illness-national.csv",
    "nsduh-serious-mental-illness-national.csv",
]
MEASURE_IDS = {
    "Any Mental Illness in Past Year": "nsduh_ami_past_year_adult_18_plus",
    "Serious Mental Illness in Past Year": "nsduh_smi_past_year_adult_18_plus",
    "Major Depressive Episode in Past Year": "nsduh_mde_past_year_adult_18_plus",
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def end_year(value: str) -> int:
    first, second = str(value).split("-")
    century = (int(first) // 100) * 100
    end = int(second)
    return end if end > 99 else century + end


def transform_nsduh() -> tuple[pd.DataFrame, list[dict]]:
    state_parts = []
    manifests = []
    for name in NSDUH_STATE_FILES:
        path = RAW / "samhsa" / name
        frame = pd.read_csv(path)
        state_parts.append(frame.assign(geography_level="state"))
        manifests.append({
            "dataset_id": "samhsa_nsduh_state",
            "export": name,
            "official_page": "https://datatools.samhsa.gov/saes/state",
            "bytes": path.stat().st_size,
            "sha256": sha256(path),
            "status": "PASS",
            "method": "official interactive CSV export",
        })
    state = pd.concat(state_parts, ignore_index=True)
    national_parts = []
    for name in NSDUH_NATIONAL_FILES:
        path = RAW / "samhsa" / name
        frame = pd.read_csv(path)
        national_parts.append(frame)
        manifests.append({
            "dataset_id": "samhsa_nsduh_national",
            "export": name,
            "official_page": "https://datatools.samhsa.gov/saes/state",
            "bytes": path.stat().st_size,
            "sha256": sha256(path),
            "status": "PASS",
            "method": "official interactive CSV export",
        })
    national = pd.concat(national_parts, ignore_index=True)
    national_latest = (
        national.sort_values(["outcome", "year_pair"])
        .groupby("outcome", as_index=False)
        .tail(1)[["outcome", "estimate"]]
        .rename(columns={"estimate": "national_estimate"})
    )
    state = state.merge(national_latest, on="outcome", how="left")
    state_rows = pd.DataFrame({
        "year": state["year_pair"].map(end_year),
        "state": state["state"],
        "measure_id": state["outcome"].map(MEASURE_IDS),
        "estimate": state["estimate"] * 100,
        "lower_ci": state["ci_lower"] * 100,
        "upper_ci": state["ci_upper"] * 100,
        "national_estimate": state["national_estimate"] * 100,
        "measure_label": state["outcome"],
        "unit": "percent",
        "observation_period": state["year_pair"].str.replace("-", "–", regex=False),
        "population_group": "Adults aged 18 or older",
        "source_agency": "SAMHSA",
        "source_id": "samhsa-nsduh-sae-2023-2024",
    })
    national_rows = pd.DataFrame({
        "year": national["year_pair"].map(end_year),
        "state": "United States",
        "measure_id": national["outcome"].map(MEASURE_IDS),
        "estimate": national["estimate"] * 100,
        "lower_ci": national["ci_lower"] * 100,
        "upper_ci": national["ci_upper"] * 100,
        "national_estimate": national["estimate"] * 100,
        "measure_label": national["outcome"],
        "unit": "percent",
        "observation_period": national["year_pair"].str.replace("-", "–", regex=False),
        "population_group": "Adults aged 18 or older",
        "source_agency": "SAMHSA",
        "source_id": "samhsa-nsduh-sae-national-series",
    })
    output = pd.concat([state_rows, national_rows], ignore_index=True)
    return output, manifests


def transform_dbhds() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    extracts = ROOT / "data" / "source_extracts" / "dbhds"
    performance = pd.read_csv(extracts / "state_system_performance.csv")
    tdo = pd.read_csv(extracts / "tdo_admissions.csv")
    snapshots = pd.read_csv(extracts / "operational_snapshots.csv")
    performance["record_id"] = (
        performance["source_id"] + "|" + performance["fiscal_year"].astype(str)
        + "|" + performance["metric_id"]
    )
    tdo["record_id"] = tdo["source_id"] + "|" + tdo["fiscal_year"].astype(str)
    snapshots["record_id"] = (
        snapshots["source_id"] + "|" + snapshots["as_of_date"] + "|" + snapshots["metric_id"]
    )
    return performance, tdo, snapshots


def transform_all() -> dict:
    CURATED.mkdir(parents=True, exist_ok=True)
    prevalence, download_entries = transform_nsduh()
    performance, tdo, snapshots = transform_dbhds()
    prevalence.to_csv(CURATED / "state_prevalence.csv", index=False)
    performance.to_csv(CURATED / "state_system_performance.csv", index=False)
    tdo.to_csv(CURATED / "tdo_admissions.csv", index=False)
    snapshots.to_csv(CURATED / "dbhds_operational_snapshots.csv", index=False)
    manifest = MANIFESTS / "samhsa_interactive_exports.jsonl"
    manifest.parent.mkdir(parents=True, exist_ok=True)
    with manifest.open("w", encoding="utf-8") as handle:
        for entry in download_entries:
            entry["exported_at"] = datetime.now(timezone.utc).isoformat()
            handle.write(json.dumps(entry, sort_keys=True) + "\n")
    return {
        "state_prevalence_rows": len(prevalence),
        "nsduh_measures": int(prevalence["measure_id"].nunique()),
        "dbhs_system_rows": len(performance),
        "tdo_rows": len(tdo),
        "operational_snapshot_rows": len(snapshots),
    }
