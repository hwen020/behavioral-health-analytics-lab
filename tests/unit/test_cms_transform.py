import pandas as pd

from src.transformations.cms_ipfqr import facility_measure_frame, numeric


def test_numeric_parsing_preserves_unavailable_and_real_zero():
    parsed = numeric(pd.Series(["Not Available", "0", "78.5"]))
    assert pd.isna(parsed.iloc[0])
    assert parsed.iloc[1] == 0
    assert parsed.iloc[2] == 78.5


def test_facility_transform_is_idempotent():
    raw = pd.DataFrame([{
        "Facility ID": "999999",
        "Facility Name": "Test Facility",
        "Address": "1 Test Way",
        "City/Town": "Richmond",
        "State": "VA",
        "ZIP Code": "23219",
        "County/Parish": "RICHMOND CITY",
        "HBIPS-2 Overall Rate Per 1000": "0.10",
        "HBIPS-2 Overall Den": "1000",
    }])
    first = facility_measure_frame(raw).sort_values("record_id").reset_index(drop=True)
    second = facility_measure_frame(raw).sort_values("record_id").reset_index(drop=True)
    pd.testing.assert_frame_equal(first, second)
    assert first.record_id.is_unique
    assert len(first) == 1
