from pathlib import Path
from typing import Sequence

import pandas as pd

REQUIRED_COLUMNS = [
    "Latitude",
    "Longitude",
    "CellID",
    "Band",
    "RSRP_dBm",
    "SINR_dB",
    "TerminalType",
    "Download_Mbps",
]

GOOD_SIGNAL_COLOR = [34, 197, 94, 180]
FAIR_SIGNAL_COLOR = [245, 158, 11, 180]
POOR_SIGNAL_COLOR = [239, 68, 68, 180]


def load_signal_data(csv_path: str | Path) -> pd.DataFrame:
    """Load the contest CSV file and validate the required schema."""
    data = pd.read_csv(csv_path)
    missing_columns = [column for column in REQUIRED_COLUMNS if column not in data.columns]
    if missing_columns:
        missing = ", ".join(missing_columns)
        raise ValueError(f"CSV file is missing required columns: {missing}")
    return data


def rsrp_to_color(rsrp_dbm: float) -> list[int]:
    """Convert RSRP values into dashboard colors."""
    if rsrp_dbm > -90:
        return GOOD_SIGNAL_COLOR
    if rsrp_dbm < -110:
        return POOR_SIGNAL_COLOR
    return FAIR_SIGNAL_COLOR


def filter_signal_data(
    data: pd.DataFrame,
    bands: Sequence[str],
    rsrp_range: tuple[float, float],
) -> pd.DataFrame:
    """Apply sidebar filters to the signal dataset."""
    filtered = data[data["RSRP_dBm"].between(rsrp_range[0], rsrp_range[1])].copy()
    if bands:
        filtered = filtered[filtered["Band"].isin(bands)].copy()
    return filtered


def summarize_band_counts(data: pd.DataFrame) -> pd.DataFrame:
    """Count unique base stations for each band."""
    return (
        data.groupby("Band", dropna=False)["CellID"]
        .nunique()
        .reset_index(name="BaseStationCount")
        .sort_values(["BaseStationCount", "Band"], ascending=[False, True])
    )


def summarize_terminal_counts(data: pd.DataFrame) -> pd.DataFrame:
    """Count samples for each terminal type."""
    return (
        data["TerminalType"]
        .value_counts()
        .rename_axis("TerminalType")
        .reset_index(name="Count")
    )


def build_scatter_map_data(data: pd.DataFrame) -> pd.DataFrame:
    """Prepare colored point data for the 2D map."""
    scatter_data = data.copy()
    scatter_data["color"] = scatter_data["RSRP_dBm"].apply(rsrp_to_color)
    return scatter_data


def build_column_map_data(data: pd.DataFrame) -> pd.DataFrame:
    """Prepare extruded column data for the 3D map."""
    column_data = build_scatter_map_data(data)
    column_data["elevation"] = column_data["Download_Mbps"].round(2) * 10
    return column_data
