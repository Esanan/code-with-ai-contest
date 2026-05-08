from pathlib import Path

import pandas as pd
import pydeck as pdk
import streamlit as st

from dashboard_utils import (
    FAIR_SIGNAL_COLOR,
    GOOD_SIGNAL_COLOR,
    POOR_SIGNAL_COLOR,
    build_column_map_data,
    build_scatter_map_data,
    filter_signal_data,
    load_signal_data,
    summarize_band_counts,
    summarize_terminal_counts,
)

DATA_PATH = Path(__file__).parent / "data" / "signal_samples.csv"

st.set_page_config(page_title="5G 信号可视化看板", layout="wide")


@st.cache_data
def get_signal_data() -> pd.DataFrame:
    return load_signal_data(DATA_PATH)


def render_signal_legend() -> None:
    st.markdown(
        f"""
        <div style="display:flex; gap:16px; flex-wrap:wrap; margin:0.5rem 0 1rem 0;">
            <div style="display:flex; align-items:center; gap:8px;">
                <span style="width:14px; height:14px; border-radius:50%; background:rgba({GOOD_SIGNAL_COLOR[0]}, {GOOD_SIGNAL_COLOR[1]}, {GOOD_SIGNAL_COLOR[2]}, 0.9); display:inline-block;"></span>
                <span>强信号: RSRP &gt; -90 dBm</span>
            </div>
            <div style="display:flex; align-items:center; gap:8px;">
                <span style="width:14px; height:14px; border-radius:50%; background:rgba({FAIR_SIGNAL_COLOR[0]}, {FAIR_SIGNAL_COLOR[1]}, {FAIR_SIGNAL_COLOR[2]}, 0.9); display:inline-block;"></span>
                <span>中等信号: -110 ~ -90 dBm</span>
            </div>
            <div style="display:flex; align-items:center; gap:8px;">
                <span style="width:14px; height:14px; border-radius:50%; background:rgba({POOR_SIGNAL_COLOR[0]}, {POOR_SIGNAL_COLOR[1]}, {POOR_SIGNAL_COLOR[2]}, 0.9); display:inline-block;"></span>
                <span>弱信号: RSRP &lt; -110 dBm</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_scatter_map(data: pd.DataFrame) -> None:
    st.subheader("信号热力/散点地图")
    render_signal_legend()
    if data.empty:
        st.warning("当前筛选条件下没有可展示的数据点。")
        return

    scatter_data = build_scatter_map_data(data)
    view_state = pdk.ViewState(
        latitude=float(scatter_data["Latitude"].mean()),
        longitude=float(scatter_data["Longitude"].mean()),
        zoom=11.5,
        pitch=0,
    )
    layer = pdk.Layer(
        "ScatterplotLayer",
        data=scatter_data,
        get_position="[Longitude, Latitude]",
        get_fill_color="color",
        get_radius=80,
        pickable=True,
        radius_min_pixels=4,
        radius_max_pixels=12,
    )
    tooltip = {
        "html": "<b>CellID:</b> {CellID}<br/><b>Band:</b> {Band}<br/><b>RSRP:</b> {RSRP_dBm} dBm<br/><b>SINR:</b> {SINR_dB} dB<br/><b>Download:</b> {Download_Mbps} Mbps",
        "style": {"backgroundColor": "#111827", "color": "white"},
    }
    st.pydeck_chart(pdk.Deck(map_style=pdk.map_styles.DARK, initial_view_state=view_state, layers=[layer], tooltip=tooltip))


def render_column_map(data: pd.DataFrame) -> None:
    st.subheader("3D 信号地图")
    st.caption("柱体高度随下载速率变化。")
    if data.empty:
        st.warning("当前筛选条件下没有可展示的 3D 数据。")
        return

    column_data = build_column_map_data(data)
    view_state = pdk.ViewState(
        latitude=float(column_data["Latitude"].mean()),
        longitude=float(column_data["Longitude"].mean()),
        zoom=11.5,
        pitch=48,
        bearing=15,
    )
    layer = pdk.Layer(
        "ColumnLayer",
        data=column_data,
        get_position="[Longitude, Latitude]",
        get_fill_color="color",
        get_elevation="elevation",
        elevation_scale=1,
        radius=60,
        pickable=True,
        extruded=True,
        auto_highlight=True,
    )
    tooltip = {
        "html": "<b>CellID:</b> {CellID}<br/><b>Band:</b> {Band}<br/><b>RSRP:</b> {RSRP_dBm} dBm<br/><b>Download:</b> {Download_Mbps} Mbps",
        "style": {"backgroundColor": "#111827", "color": "white"},
    }
    st.pydeck_chart(pdk.Deck(map_style=pdk.map_styles.DARK, initial_view_state=view_state, layers=[layer], tooltip=tooltip))


def render_overview_charts(data: pd.DataFrame) -> None:
    st.subheader("数据概览图表")
    band_summary = summarize_band_counts(data)
    terminal_summary = summarize_terminal_counts(data)

    left, right = st.columns(2)
    with left:
        st.markdown("**各频段基站数量**")
        if band_summary.empty:
            st.info("没有可展示的频段统计数据。")
        else:
            st.bar_chart(band_summary.set_index("Band"))

    with right:
        st.markdown("**终端类型占比**")
        if terminal_summary.empty:
            st.info("没有可展示的终端统计数据。")
        else:
            st.dataframe(terminal_summary, use_container_width=True, hide_index=True)
            st.bar_chart(terminal_summary.set_index("TerminalType"))


def render_metrics(data: pd.DataFrame) -> None:
    sample_count = len(data)
    base_station_count = int(data["CellID"].nunique()) if not data.empty else 0
    average_rsrp = float(data["RSRP_dBm"].mean()) if not data.empty else 0.0
    average_download = float(data["Download_Mbps"].mean()) if not data.empty else 0.0

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("采样点数", f"{sample_count}")
    col2.metric("基站数量", f"{base_station_count}")
    col3.metric("平均 RSRP", f"{average_rsrp:.2f} dBm")
    col4.metric("平均下载速率", f"{average_download:.2f} Mbps")


def main() -> None:
    st.title("5G 信号可视化看板")
    st.caption("基于 Streamlit、Pandas 与 PyDeck 构建的交互式路测分析应用。")

    data = get_signal_data()

    st.sidebar.header("筛选器")
    band_options = sorted(data["Band"].dropna().unique().tolist())
    selected_bands = st.sidebar.multiselect("选择频段", band_options, default=band_options)

    rsrp_min = int(data["RSRP_dBm"].min())
    rsrp_max = int(data["RSRP_dBm"].max())
    selected_rsrp_range = st.sidebar.slider(
        "选择 RSRP 范围 (dBm)",
        min_value=rsrp_min,
        max_value=rsrp_max,
        value=(rsrp_min, rsrp_max),
    )

    filtered_data = filter_signal_data(data, selected_bands, selected_rsrp_range)

    render_metrics(filtered_data)
    render_scatter_map(filtered_data)
    render_overview_charts(filtered_data)
    render_column_map(filtered_data)

    with st.expander("查看筛选后的原始数据"):
        st.dataframe(filtered_data, use_container_width=True, hide_index=True)


if __name__ == "__main__":
    main()
