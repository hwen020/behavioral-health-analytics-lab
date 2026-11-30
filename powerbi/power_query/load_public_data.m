let
    Root = Environment["BHA_ROOT"],
    Curated = Root & "\data\curated\",
    LoadCsv = (file as text) =>
        Table.PromoteHeaders(
            Csv.Document(File.Contents(Curated & file), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
            [PromoteAllScalars=true]
        ),
    StatePrevalence = LoadCsv("state_prevalence.csv"),
    FacilityServices = LoadCsv("facility_services.csv"),
    IpfQuality = LoadCsv("ipf_quality.csv"),
    DataQuality = LoadCsv("data_quality.csv")
in
    [StatePrevalence=StatePrevalence, FacilityServices=FacilityServices, IpfQuality=IpfQuality, DataQuality=DataQuality]
