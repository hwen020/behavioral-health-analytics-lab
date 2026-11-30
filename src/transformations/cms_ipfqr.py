import pandas as pd

from src.paths import CURATED, RAW

SOURCE_ID = "cms-ipfqr-2026-11-12"
SOURCE_PAGE = "https://data.cms.gov/provider-data/topics/hospitals/inpatient-psychiatric-facility"
COMMON_PERIOD = "CY2024"
MEASURES = [
    ("HBIPS-2", "HBIPS-2 Overall Rate Per 1000", "rate per 1,000 patient-hours",
     "lower", "01/01/2024", "12/31/2024"),
    ("HBIPS-3", "HBIPS-3 Overall Rate Per 1000", "rate per 1,000 patient-hours",
     "lower", "01/01/2024", "12/31/2024"),
    ("SMD", "SMD %", "percent", "higher", "01/01/2024", "12/31/2024"),
    ("SUB-2", "SUB-2 %", "percent", "higher", "01/01/2024", "12/31/2024"),
    ("SUB-2a", "SUB-2a %", "percent", "higher", "01/01/2024", "12/31/2024"),
    ("SUB-3", "SUB-3 %", "percent", "higher", "01/01/2024", "12/31/2024"),
    ("SUB-3a", "SUB-3a %", "percent", "higher", "01/01/2024", "12/31/2024"),
    ("TOB-3", "TOB-3 %", "percent", "higher", "01/01/2024", "12/31/2024"),
    ("TOB-3a", "TOB-3a %", "percent", "higher", "01/01/2024", "12/31/2024"),
    ("TR-1", "TR-1 %", "percent", "higher", "01/01/2024", "12/31/2024"),
    ("FAPH-30", "FAPH-30 %", "percent", "higher", "07/01/2023", "06/30/2024"),
    ("FAPH-7", "FAPH-7 %", "percent", "higher", "07/01/2023", "06/30/2024"),
    ("MEDCONT", "MedCont %", "percent", "higher", "07/01/2022", "06/30/2024"),
    ("READM-30-IPF", "READM-30-IPF Rate", "percent", "lower",
     "07/01/2022", "06/30/2024"),
    ("IMM-2", "IMM-2 %", "percent", "higher", "10/01/2024", "03/31/2025"),
]
LABELS = {
    "HBIPS-2": "Hours of physical-restraint use",
    "HBIPS-3": "Hours of seclusion use",
    "SMD": "Screening for metabolic disorders",
    "SUB-2": "Alcohol brief intervention provided or offered",
    "SUB-2a": "Alcohol brief intervention alternative",
    "SUB-3": "Substance-use treatment provided or offered at discharge",
    "SUB-3a": "Substance-use treatment at discharge alternative",
    "TOB-3": "Tobacco treatment provided or offered at discharge",
    "TOB-3a": "Tobacco treatment at discharge alternative",
    "TR-1": "Transition record with specified elements",
    "FAPH-30": "Follow-up care within 30 days after discharge",
    "FAPH-7": "Follow-up care within 7 days after discharge",
    "MEDCONT": "Medication continuation after discharge",
    "READM-30-IPF": "30-day psychiatric facility readmission",
    "IMM-2": "Influenza immunization",
}
MISSING = {"", "Not Available", "N/A", "NA"}


def numeric(series: pd.Series) -> pd.Series:
    return pd.to_numeric(series.astype("string").replace(MISSING, pd.NA), errors="coerce")


def facility_measure_frame(raw: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for measure_id, score_column, unit, direction, start_date, end_date in MEASURES:
        if score_column not in raw:
            continue
        denominator_column = score_column.replace(" %", " Denominator")
        if measure_id == "READM-30-IPF":
            denominator_column = "READM-30-IPF Denominator"
        elif measure_id in {"HBIPS-2", "HBIPS-3"}:
            denominator_column = f"{measure_id} Overall Den"
        output = pd.DataFrame({
            "facility_id": raw["Facility ID"].astype(str),
            "facility_name": raw["Facility Name"],
            "address": raw["Address"],
            "city": raw["City/Town"],
            "state": raw["State"],
            "zip_code": raw["ZIP Code"].astype(str).str.zfill(5),
            "county": raw["County/Parish"],
            "measure_id": measure_id,
            "measure_label": LABELS[measure_id],
            "score": numeric(raw[score_column]),
            "score_text": raw[score_column].astype("string"),
            "denominator": numeric(raw[denominator_column])
            if denominator_column in raw else pd.NA,
            "unit": unit,
            "direction": direction,
            "start_date": pd.to_datetime(start_date, format="%m/%d/%Y"),
            "end_date": pd.to_datetime(end_date, format="%m/%d/%Y"),
        })
        output["observation_period"] = (
            output["start_date"].dt.strftime("%Y-%m-%d") + "/" +
            output["end_date"].dt.strftime("%Y-%m-%d")
        )
        output["source_agency"] = "CMS"
        output["source_id"] = SOURCE_ID
        output["source_page"] = SOURCE_PAGE
        output["record_id"] = (
            output["facility_id"] + "|" + output["measure_id"] + "|" + output["observation_period"]
        )
        rows.append(output)
    return pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()


def state_benchmark_frame(raw: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for measure_id, _, unit, direction, start_date, end_date in MEASURES:
        prefix = "N" if False else "S"
        if measure_id in {"HBIPS-2", "HBIPS-3"}:
            column = f"{prefix} {measure_id} Overall Rate Per 1000"
        elif measure_id == "MEDCONT":
            column = "S MedCont %"
        elif measure_id == "READM-30-IPF":
            column = "S READM-30-IPF # IPFs Same"
            continue
        else:
            column = f"{prefix} {measure_id} %"
        if column not in raw:
            continue
        rows.append(pd.DataFrame({
            "state": raw["State"],
            "measure_id": measure_id,
            "measure_label": LABELS[measure_id],
            "estimate": numeric(raw[column]),
            "unit": unit,
            "direction": direction,
            "observation_period": f"{start_date}/{end_date}",
            "source_agency": "CMS",
            "source_id": SOURCE_ID,
        }))
    return pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()


def national_benchmark_frame(raw: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for measure_id, _, unit, direction, start_date, end_date in MEASURES:
        if measure_id in {"HBIPS-2", "HBIPS-3"}:
            column = f"N {measure_id} Overall Rate Per 1000"
        elif measure_id == "MEDCONT":
            column = "MedCont %"
        elif measure_id == "READM-30-IPF":
            column = "READM-30-IPF National Rate"
        else:
            column = f"N {measure_id} %"
        if column not in raw:
            continue
        value = numeric(raw[column]).iloc[0]
        rows.append({
            "measure_id": measure_id,
            "national_estimate": value,
            "unit": unit,
            "direction": direction,
            "observation_period": f"{start_date}/{end_date}",
            "source_agency": "CMS",
            "source_id": SOURCE_ID,
        })
    return pd.DataFrame(rows)


def transform() -> dict[str, int]:
    raw_facility = pd.read_csv(RAW / "cms" / "cms_ipfqr.csv", dtype=str)
    raw_state = pd.read_csv(RAW / "cms" / "cms_ipfqr_state.csv", dtype=str)
    raw_national = pd.read_csv(RAW / "cms" / "cms_ipfqr_national.csv", dtype=str)
    facility = facility_measure_frame(raw_facility)
    state = state_benchmark_frame(raw_state)
    national = national_benchmark_frame(raw_national)
    quality = facility.rename(columns={"score": "score_numeric"})
    CURATED.mkdir(parents=True, exist_ok=True)
    quality.to_csv(CURATED / "ipf_quality.csv", index=False)
    state.merge(national[["measure_id", "national_estimate"]], on="measure_id", how="left").to_csv(
        CURATED / "cms_state_quality.csv", index=False
    )
    facility_directory = (
        raw_facility[["Facility ID", "Facility Name", "State", "City/Town", "ZIP Code",
                      "County/Parish"]]
        .rename(columns={
            "Facility ID": "facility_id", "Facility Name": "facility_name", "State": "state",
            "City/Town": "city", "ZIP Code": "zip_code", "County/Parish": "county",
        })
        .drop_duplicates()
    )
    facility_directory["zip_code"] = facility_directory["zip_code"].astype(str).str.zfill(5)
    facility_directory["service_type"] = "Inpatient psychiatric facility"
    facility_directory["available"] = 1
    facility_directory["capacity"] = pd.NA
    facility_directory["latitude"] = pd.NA
    facility_directory["longitude"] = pd.NA
    facility_directory["observation_period"] = "CMS release 2026-11-12"
    facility_directory["source_agency"] = "CMS"
    facility_directory["source_id"] = SOURCE_ID
    facility_directory.to_csv(CURATED / "facility_services.csv", index=False)
    return {
        "facility_quality_rows": len(quality),
        "state_quality_rows": len(state),
        "facilities": len(facility_directory),
        "measures": len(MEASURES),
    }
