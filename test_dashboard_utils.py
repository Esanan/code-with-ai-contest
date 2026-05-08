import pandas as pd
import pytest

from dashboard_utils import (
    FAIR_SIGNAL_COLOR,
    GOOD_SIGNAL_COLOR,
    POOR_SIGNAL_COLOR,
    build_column_map_data,
    filter_signal_data,
    load_signal_data,
    rsrp_to_color,
    summarize_band_counts,
    summarize_terminal_counts,
)


@pytest.fixture
def sample_data() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "Latitude": [31.2, 31.21, 31.22],
            "Longitude": [121.48, 121.49, 121.5],
            "CellID": [1001, 1001, 2002],
            "Band": ["n28", "n28", "n78"],
            "RSRP_dBm": [-85.0, -100.0, -115.0],
            "SINR_dB": [10.0, 5.0, 2.0],
            "TerminalType": ["Smartphone", "CPE", "CPE"],
            "Download_Mbps": [100.0, 200.0, 300.0],
        }
    )


def test_rsrp_to_color_uses_expected_thresholds() -> None:
    assert rsrp_to_color(-85.0) == GOOD_SIGNAL_COLOR
    assert rsrp_to_color(-100.0) == FAIR_SIGNAL_COLOR
    assert rsrp_to_color(-115.0) == POOR_SIGNAL_COLOR
    assert rsrp_to_color(-90.0) == FAIR_SIGNAL_COLOR
    assert rsrp_to_color(-110.0) == FAIR_SIGNAL_COLOR


def test_filter_signal_data_applies_band_and_rsrp_filters(sample_data: pd.DataFrame) -> None:
    filtered = filter_signal_data(sample_data, ["n28"], (-101.0, -80.0))

    assert filtered["Band"].tolist() == ["n28", "n28"]
    assert filtered["RSRP_dBm"].tolist() == [-85.0, -100.0]


def test_summarize_band_counts_uses_unique_cell_count(sample_data: pd.DataFrame) -> None:
    summary = summarize_band_counts(sample_data)

    assert summary.to_dict("records") == [
        {"Band": "n28", "BaseStationCount": 1},
        {"Band": "n78", "BaseStationCount": 1},
    ]


def test_summarize_terminal_counts_returns_value_counts(sample_data: pd.DataFrame) -> None:
    summary = summarize_terminal_counts(sample_data)

    assert summary.to_dict("records") == [
        {"TerminalType": "CPE", "Count": 2},
        {"TerminalType": "Smartphone", "Count": 1},
    ]


def test_build_column_map_data_adds_color_and_elevation(sample_data: pd.DataFrame) -> None:
    column_data = build_column_map_data(sample_data)

    assert column_data["color"].tolist() == [
        GOOD_SIGNAL_COLOR,
        FAIR_SIGNAL_COLOR,
        POOR_SIGNAL_COLOR,
    ]
    assert column_data["elevation"].tolist() == [1000.0, 2000.0, 3000.0]


def test_load_signal_data_raises_for_missing_columns(tmp_path) -> None:
    csv_path = tmp_path / "invalid.csv"
    pd.DataFrame({"Latitude": [31.2]}).to_csv(csv_path, index=False)

    with pytest.raises(ValueError, match="missing required columns"):
        load_signal_data(csv_path)
