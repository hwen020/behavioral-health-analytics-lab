import pandas as pd
import plotly.express as px
import streamlit as st

from src.analytics.benchmarks import latest_by_measure, virginia_national_gap
from src.data_access import available_reports, load_curated
from src.reporting.exports import csv_bytes, excel_bytes

DISCLAIMER = (
    "Independent research project based on publicly available government data. "
    "Not affiliated with or endorsed by SAMHSA, Virginia DBHDS, or CMS."
)

st.set_page_config(page_title="Behavioral Health Data & Systems Analytics Lab", layout="wide")
st.markdown(
    """
    <style>
      .block-container {max-width: 1500px; padding-top: 1.5rem;}
      header[data-testid="stHeader"] {
        position: static;
        height: 2.5rem;
        background: transparent;
      }
      [data-testid="stAppViewContainer"] > .main {
        padding-top: 0;
      }
      h1, h2, h3 {color: #173854;}
      [data-testid="stMetric"] {background:#f3f6f7; padding:0.8rem; border-radius:0.4rem;}
      @media (max-width: 420px) {
        .block-container {padding: 1rem 0.7rem;}
        [data-testid="stMetric"] {margin-bottom: 0.5rem;}
      }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Behavioral Health Data & Systems Analytics Lab")
st.caption(DISCLAIMER)
pages = [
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
page = st.sidebar.radio("Workspace", pages)
st.sidebar.caption("Read-only public aggregate data; no patient-level records.")

prevalence = load_curated("state_prevalence")
quality = load_curated("ipf_quality")
facilities = load_curated("facility_services")
quality_checks = load_curated("data_quality")
sources = load_curated("source_catalog")
state_system = load_curated("state_system_performance")
tdo_admissions = load_curated("tdo_admissions")
dbhds_snapshots = load_curated("dbhds_operational_snapshots")


def export_table(frame: pd.DataFrame, stem: str) -> None:
    left, right = st.columns(2)
    left.download_button("Download CSV", csv_bytes(frame), f"{stem}.csv", "text/csv")
    right.download_button(
        "Download Excel",
        excel_bytes(frame),
        f"{stem}.xlsx",
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )


def source_caption(frame: pd.DataFrame) -> None:
    agencies = ", ".join(sorted(frame["source_agency"].dropna().astype(str).unique()))
    periods = ", ".join(sorted(frame["observation_period"].dropna().astype(str).unique()))
    st.caption(f"Source: {agencies or 'Not available'} · Observation period: {periods or 'Not available'}")


st.header(page)
if page == "Executive Dashboard":
    if prevalence.empty:
        st.info("Official NSDUH prevalence data are not yet available in this build.")
        st.subheader("Verified CMS IPFQR readiness")
        cms_state = load_curated("cms_state_quality")
        virginia = cms_state[cms_state["state"].eq("VA")]
        st.metric("Virginia quality measures", len(virginia))
        st.metric("CMS facilities", len(facilities))
        st.metric("Quality observations", len(quality))
        source_caption(cms_state.iloc[:1])
    else:
        virginia = prevalence[prevalence["state"].eq("Virginia")]
        latest = latest_by_measure(virginia)
        columns = st.columns(min(4, max(1, len(latest))))
        for column, row in zip(columns, latest.head(4).itertuples()):
            column.metric(row.measure_label, f"{row.estimate:,.2f} {row.unit}", row.year)
        benchmark = virginia_national_gap(virginia)
        if not benchmark.empty:
            figure = px.bar(
                latest_by_measure(benchmark),
                x="measure_label",
                y=["estimate", "national_estimate"],
                barmode="group",
                title="Virginia and national official estimates",
            )
            st.plotly_chart(figure, use_container_width=True)
        source_caption(prevalence)
    st.info(
        "Values are official aggregate estimates. Missing or suppressed values remain unavailable; "
        "they are never treated as zero."
    )
elif page == "Mental Health Needs":
    years = st.multiselect("Year", sorted(prevalence["year"].unique()), default=None)
    measures = st.multiselect(
        "Measure", sorted(prevalence["measure_label"].unique()), default=None
    )
    state_scope = st.selectbox(
        "State scope",
        ["Virginia and United States", "Virginia", "United States"],
    )
    states = {
        "Virginia and United States": ["Virginia", "United States"],
        "Virginia": ["Virginia"],
        "United States": ["United States"],
    }[state_scope]
    filtered = prevalence[prevalence["state"].isin(states)]
    if years:
        filtered = filtered[filtered["year"].isin(years)]
    if measures:
        filtered = filtered[filtered["measure_label"].isin(measures)]
    st.plotly_chart(
        px.line(filtered, x="year", y="estimate", color="state",
                facet_col="measure_label", markers=True,
                labels={"estimate": "Published estimate"}),
        use_container_width=True,
    )
    source_caption(filtered)
    export_table(filtered, "mental-health-needs")
elif page == "Facilities and Access":
    state = st.selectbox("State", sorted(facilities["state"].dropna().unique()))
    filtered = facilities[facilities["state"].eq(state)]
    service = st.selectbox("Service", ["All"] + sorted(filtered["service_type"].unique()))
    if service != "All":
        filtered = filtered[filtered["service_type"].eq(service)]
    st.dataframe(filtered, hide_index=True, use_container_width=True)
    source_caption(filtered)
    export_table(filtered, "facility-services")
    if state == "VA":
        survey = load_curated("virginia_nsumhss_2025")
        st.subheader("Virginia treatment facility survey, 2025")
        st.dataframe(survey, hide_index=True, use_container_width=True)
        st.caption(
            "SAMHSA N-SUMHSS. Clients are counted on March 31, 2025. "
            "Facility groups may overlap and reported services do not measure access."
        )
        export_table(survey, "virginia-nsumhss-2025")
elif page == "CMS Quality Benchmarking":
    va_only = st.checkbox("Virginia facilities only", value=True)
    filtered = quality[quality["state"].eq("VA")] if va_only else quality
    measure = st.selectbox("Measure", sorted(filtered["measure_label"].dropna().unique()))
    selected = filtered[filtered["measure_label"].eq(measure)]
    st.plotly_chart(
        px.box(selected, x="state", y="score_numeric",
               points="all", hover_data=["facility_name"],
               title=f"{measure} distribution"),
        use_container_width=True,
    )
    st.dataframe(selected, hide_index=True, use_container_width=True)
    source_caption(selected)
    export_table(selected, "cms-quality")
elif page == "Virginia State Hospitals":
    metric = st.selectbox(
        "Operational measure",
        sorted(tdo_admissions.columns.intersection({
            "average_daily_state_hospital_tdo_admissions",
            "total_state_hospital_tdo_admissions",
            "percent_tdo_admits_state_hospitals",
        })),
        format_func=lambda value: value.replace("_", " ").title(),
    )
    st.plotly_chart(
        px.line(
            tdo_admissions,
            x="fiscal_year",
            y=metric,
            markers=True,
            labels={"fiscal_year": "Fiscal year", metric: metric.replace("_", " ").title()},
            title=f"Virginia state-hospital TDO indicator: {metric.replace('_', ' ').title()}",
        ),
        use_container_width=True,
    )
    st.caption("Source: Virginia DBHDS, Bed Census 2026, page 1. Observation: FY2015–FY2024.")
    st.subheader("Verified capacity and forensic-status snapshots")
    st.dataframe(dbhds_snapshots, hide_index=True, use_container_width=True)
    st.caption(
        "Snapshots retain their exact dates and do not represent a fabricated daily or monthly series."
    )
    export_table(tdo_admissions, "virginia-tdo-admissions")
elif page == "Community Services Boards":
    csb = state_system[
        state_system["metric_id"].eq("dbhds_csb_unduplicated_people")
        | state_system["metric_id"].eq("dbhds_state_facility_people")
    ]
    st.plotly_chart(
        px.bar(
            csb,
            x="fiscal_year",
            y="value",
            color="metric_label",
            barmode="group",
            labels={"value": "Unduplicated people"},
            title="Public system service recipients: CSBs and state facilities",
        ),
        use_container_width=True,
    )
    st.caption(
        "Source: Virginia DBHDS FY2024 and FY2025 annual reports. "
        "The two client populations may overlap and are not added into unique people."
    )
    st.dataframe(state_system, hide_index=True, use_container_width=True)
    export_table(state_system, "virginia-state-system")
    csb_history = load_curated("virginia_csb_statewide_history")
    st.subheader("Historical statewide CSB service recipients")
    st.line_chart(csb_history, x="fiscal_year", y="individuals")
    st.caption(
        "DBHDS FY2023 CSB Overview, p. 23. Counts are deduplicated across boards. "
        "Statewide totals do not measure local access or wait times."
    )
    export_table(csb_history, "virginia-csb-statewide-history")
elif page == "Treatment Episodes":
    admissions = load_curated("virginia_teds_admissions")
    st.subheader("Virginia reported treatment admissions, ages 12 and older")
    st.line_chart(admissions, x="year", y="admissions")
    st.caption(
        "SAMHSA 2024 TEDS Detailed Tables, Table 5.1a. Counts represent reported "
        "admissions. Reporting coverage can change; these counts do not measure outcomes."
    )
    st.dataframe(admissions, hide_index=True, use_container_width=True)
    export_table(admissions, "virginia-teds-admissions")
elif page == "Geographic Analysis":
    geographic = facilities[facilities[["latitude", "longitude"]].notna().all(axis=1)]
    if geographic.empty:
        st.info("Verified public facility coordinates are not available in this build.")
    else:
        st.map(geographic, latitude="latitude", longitude="longitude")
        source_caption(geographic)
elif page == "Demographic Analysis":
    demographic = prevalence[prevalence["population_group"].notna()]
    if demographic.empty:
        st.info("No verified demographic estimates were ingested in this build.")
    else:
        st.plotly_chart(
            px.bar(demographic, x="population_group", y="estimate",
                   color="measure_label", barmode="group"),
            use_container_width=True,
        )
elif page == "Research Studies":
    studies = {
        "Study 1": "Behavioral Health Treatment Needs",
        "Study 2": "State Psychiatric Hospital Operational Capacity",
        "Study 3": "Psychiatric Hospital Quality Benchmarking",
        "Study 4": "Community Behavioral Health Service Accessibility",
        "Study 5": "Behavioral Health Treatment Episodes and Outcomes",
        "Study 6": "Healthcare Utilization and System-Level Indicators",
        "Study 7": "Healthcare Data Quality and Systems Governance",
    }
    for identifier, title in studies.items():
        with st.expander(f"{identifier} — {title}"):
            st.write(
                "Methods and conclusions are limited to verified observations in the current "
                "curated warehouse. Unavailable evidence is labeled rather than imputed."
            )
elif page == "Data Quality":
    st.dataframe(quality_checks, hide_index=True, use_container_width=True)
    passed = int((quality_checks["status"] == "PASS").sum())
    st.metric("Quality checks passed", passed, f"of {len(quality_checks)}")
    export_table(quality_checks, "data-quality")
elif page == "Data Explorer":
    dataset = st.selectbox(
        "Dataset",
        {
            "Prevalence": prevalence,
            "Facility services": facilities,
            "CMS quality": quality,
            "DBHDS system": state_system,
            "DBHDS TDO admissions": tdo_admissions,
        },
        format_func=lambda value: value,
    )
    selected = {
        "Prevalence": prevalence,
        "Facility services": facilities,
        "CMS quality": quality,
        "DBHDS system": state_system,
        "DBHDS TDO admissions": tdo_admissions,
    }[dataset]
    st.dataframe(selected, hide_index=True, use_container_width=True)
    export_table(selected, dataset.lower().replace(" ", "-"))
elif page == "Source Catalog":
    st.dataframe(sources, hide_index=True, use_container_width=True)
    for row in sources.itertuples():
        st.link_button(f"{row.agency} — {row.dataset}", row.official_page)
    export_table(sources, "source-catalog")
else:
    st.markdown(
        """
        ### Methodology
        - Official aggregate estimates retain agency definitions, periods, units, and confidence intervals.
        - Missing and suppressed values are retained as unavailable, never replaced with zero.
        - Facility, episode, client, and population counts are analyzed at distinct grains.
        - Cross-source comparisons are descriptive and causal language is prohibited.
        - Download hashes, source inventories, transformations, and quality checks support reproducibility.
        """
    )
    for name, path in available_reports():
        st.download_button(name, path.read_bytes(), file_name=name)
