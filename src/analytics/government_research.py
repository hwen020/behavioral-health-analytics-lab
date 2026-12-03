import json

import pandas as pd

from src.paths import CURATED, ROOT


def nsduh_study() -> tuple[pd.DataFrame, dict]:
    prevalence = pd.read_csv(CURATED / "state_prevalence.csv")
    latest = (
        prevalence.sort_values(["state", "measure_id", "year"])
        .groupby(["state", "measure_id"], as_index=False)
        .tail(1)
    )
    virginia = latest[latest["state"].eq("Virginia")].copy()
    virginia["absolute_gap_pp"] = virginia["estimate"] - virginia["national_estimate"]
    national_series = prevalence[prevalence["state"].eq("United States")]
    return virginia, {
        "population": "Adults aged 18 or older",
        "latest_period": "2023-2024",
        "virginia_measures": int(virginia["measure_id"].nunique()),
        "state_rows": int(len(prevalence[prevalence["state"].ne("United States")])),
        "national_series_rows": int(len(national_series)),
        "results": virginia[
            ["measure_id", "measure_label", "estimate", "lower_ci", "upper_ci",
             "national_estimate", "absolute_gap_pp", "observation_period"]
        ].where(pd.notna(virginia), None).to_dict(orient="records"),
    }


def dbhds_study() -> dict:
    tdo = pd.read_csv(CURATED / "tdo_admissions.csv")
    snapshots = pd.read_csv(CURATED / "dbhds_operational_snapshots.csv")
    peak = tdo.loc[tdo["total_state_hospital_tdo_admissions"].idxmax()]
    latest = tdo.loc[tdo["fiscal_year"].idxmax()]
    return {
        "period": "FY2015-FY2024",
        "rows": int(len(tdo)),
        "latest_fiscal_year": int(latest["fiscal_year"]),
        "latest_tdo_admissions": int(latest["total_state_hospital_tdo_admissions"]),
        "latest_state_hospital_share_pct": float(
            latest["percent_tdo_admits_state_hospitals"]
        ),
        "peak_fiscal_year": int(peak["fiscal_year"]),
        "peak_tdo_admissions": int(peak["total_state_hospital_tdo_admissions"]),
        "decline_from_peak_pct": float(
            (
                peak["total_state_hospital_tdo_admissions"]
                - latest["total_state_hospital_tdo_admissions"]
            )
            / peak["total_state_hospital_tdo_admissions"] * 100
        ),
        "snapshot_rows": int(len(snapshots)),
    }


def write_studies() -> None:
    virginia, nsduh = nsduh_study()
    dbhds = dbhds_study()
    output = ROOT / "research" / "studies"
    output.mkdir(parents=True, exist_ok=True)
    (output / "government_research_results.json").write_text(
        json.dumps({"nsduh": nsduh, "dbhds": dbhds}, indent=2),
        encoding="utf-8",
    )
    lines = [
        "# Behavioral Health Needs and Virginia System Operations",
        "",
        "## Study 1 — Behavioral Health Treatment Needs",
        "",
        (
            "SAMHSA's official 2023–2024 state small-area estimates were exported from the "
            "agency's public Data Tools interface. Estimates retain 95% confidence intervals "
            "and are not recomputed from public-use microdata."
        ),
        "",
        "| Virginia measure | Estimate | 95% CI | National | Gap |",
        "|---|---:|---|---:|---:|",
    ]
    for row in virginia.itertuples():
        national = "Not available" if pd.isna(row.national_estimate) else f"{row.national_estimate:.1f}%"
        gap = "Not available" if pd.isna(row.absolute_gap_pp) else f"{row.absolute_gap_pp:+.2f} pp"
        lines.append(
            f"| {row.measure_label} | {row.estimate:.1f}% | "
            f"{row.lower_ci:.1f}%–{row.upper_ci:.1f}% | {national} | {gap} |"
        )
    lines.extend([
        "",
        "The combined 2023–2024 estimates are cross-sectional. Historical national rows are "
        "official comparison-series values and do not provide a Virginia time trend for the same "
        "public state export.",
        "",
        "## Study 2 — State Psychiatric Hospital Operational Capacity",
        "",
        (
            f"DBHDS reported {dbhds['latest_tdo_admissions']:,} state-hospital TDO admissions in "
            f"FY{dbhds['latest_fiscal_year']}, down {dbhds['decline_from_peak_pct']:.1f}% from "
            f"the FY{dbhds['peak_fiscal_year']} peak of {dbhds['peak_tdo_admissions']:,}. "
            f"The FY2024 share of TDO admissions entering state hospitals was "
            f"{dbhds['latest_state_hospital_share_pct']:.1f}%."
        ),
        "",
        "The December 23, 2024 snapshot reports 60.2% of Virginia state-hospital beds occupied "
        "by forensic-status patients: 91.5% at Eastern State Hospital and 82.4% at Central State "
        "Hospital. The source is a dated one-pager and is not represented as a daily time series.",
        "",
        "## Method limitations",
        "",
        "- NSDUH state estimates are model-based official estimates, not direct patient counts.",
        "- TDO admissions and evaluations are operational events, not prevalence.",
        "- DBHDS system-client counts are unduplicated within official definitions but may overlap "
        "across programs, so component counts are not added.",
        "- Cross-source findings are descriptive and do not establish causality.",
    ])
    (output / "samhsa_dbhds_studies.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
