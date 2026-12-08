import json
from pathlib import Path

import pandas as pd

from src.paths import CURATED, ROOT


def summarize() -> tuple[pd.DataFrame, dict]:
    state = pd.read_csv(CURATED / "cms_state_quality.csv")
    facility = pd.read_csv(CURATED / "ipf_quality.csv")
    virginia_state = state[state["state"].eq("VA")].copy()
    virginia_state["gap"] = (
        virginia_state["estimate"] - virginia_state["national_estimate"]
    )
    virginia_facilities = facility[facility["state"].eq("VA")].copy()
    distributions = (
        virginia_facilities.groupby(["measure_id", "measure_label", "unit"], dropna=False)
        .agg(
            facilities=("facility_id", "nunique"),
            observed=("score_numeric", "count"),
            median=("score_numeric", "median"),
            minimum=("score_numeric", "min"),
            maximum=("score_numeric", "max"),
            unavailable=("score_numeric", lambda values: int(values.isna().sum())),
        )
        .reset_index()
    )
    findings = {
        "state_measure_count": int(len(virginia_state)),
        "virginia_facility_count": int(virginia_facilities["facility_id"].nunique()),
        "facility_measure_rows": int(len(virginia_facilities)),
        "national_benchmarked_measures": int(
            virginia_state["national_estimate"].notna().sum()
        ),
        "gaps": virginia_state[
            ["measure_id", "measure_label", "estimate", "national_estimate",
             "gap", "unit", "observation_period", "direction"]
        ].where(pd.notna(virginia_state), None).to_dict(orient="records"),
        "facility_distributions": distributions.where(
            pd.notna(distributions), None
        ).to_dict(orient="records"),
    }
    return virginia_state, findings


def write_outputs() -> Path:
    virginia, findings = summarize()
    facility = pd.read_csv(CURATED / "ipf_quality.csv")
    groups = {
        "All reporting geographies": facility,
        "Virginia": facility.loc[facility["state"].eq("VA")],
        "Outside Virginia": facility.loc[facility["state"].ne("VA")],
    }
    coverage = [
        f"| {label} | {len(rows):,} | {rows['score_numeric'].isna().sum():,} |"
        for label, rows in groups.items()
    ]
    virginia_coverage = [
        f"| {row.measure_id} | {row.observed} | {row.unavailable} |"
        for row in pd.DataFrame(findings["facility_distributions"]).itertuples()
    ]
    duplicate_ids = facility["record_id"].duplicated().sum()
    windows = facility[["start_date", "end_date"]].drop_duplicates().shape[0]
    output = ROOT / "research" / "studies"
    output.mkdir(parents=True, exist_ok=True)
    (output / "cms_research_results.json").write_text(
        json.dumps(findings, indent=2), encoding="utf-8"
    )
    lines = [
        "# CMS IPFQR Research Findings",
        "",
        "## Study 3: Psychiatric Hospital Quality Benchmarking",
        "",
        (
            f"CMS's latest public release contains {findings['virginia_facility_count']} "
            f"Virginia facilities and {findings['facility_measure_rows']} "
            "facility-measure observations. Fourteen state-level measures are available, "
            "with their direction and reporting period retained."
        ),
        "",
        "### Verified Virginia-to-national gaps",
        "",
        "| Measure | Virginia | National | Gap | Unit | Reporting period |",
        "|---|---:|---:|---:|---|---|",
    ]
    for row in virginia.itertuples():
        if pd.isna(row.national_estimate) or pd.isna(row.gap):
            continue
        lines.append(
            f"| {row.measure_label} | {row.estimate:g} | {row.national_estimate:g} | "
            f"{row.gap:g} | {row.unit} | {row.observation_period} |"
        )
    lines.extend([
        "",
        "These descriptive gaps are not a composite hospital ranking. Risk-adjusted CMS categories "
        "and measure-specific direction are preserved.",
        "",
        "## Study 7: Data Quality and Systems Governance",
        "",
        (
            "Facility measures retain unavailable values as missing, include CMS footnotes in the "
            "source file, and separate facility, state, and national grains. Different reporting "
            "windows are explicit and are not treated as one common period."
        ),
        "",
        f"The curated facility release has {duplicate_ids:,} duplicate record IDs and "
        f"{windows} distinct measure windows.",
        "",
        "| Geography | Facility-measure rows | Unavailable numeric scores |",
        "|---|---:|---:|",
        *coverage,
        "",
        "| Virginia measure | Numeric scores | Unavailable numeric scores |",
        "|---|---:|---:|",
        *virginia_coverage,
        "",
        "An unavailable numeric score can reflect suppression or another CMS reporting reason. "
        "Counts describe coverage within this release. Evaluating changes in coverage requires "
        "comparable historical releases.",
        "",
        "## Limitations",
        "",
        "- The IPFQR release includes public quality measures, not all Virginia hospital operations.",
        "- The reporting periods differ by measure.",
        "- Cross-sectional gaps do not establish causality or service sufficiency.",
        "- Population prevalence, treatment episodes, hospital capacity, and waitlist are separate datasets.",
    ])
    report = output / "cms_ipfqr_study.md"
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return report
