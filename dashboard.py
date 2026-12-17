"""ORBIT mission control: visualize locally recorded simulated telemetry."""
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="ORBIT Mission Control",
    page_icon="🛰️",
    layout="wide",
)

st.title("🛰️ ORBIT — Mission Control")
st.caption("Space Station Environmental Monitoring | Simulation")

DATA_FILE = Path(__file__).parent / "telemetry.csv"


@st.fragment(run_every="2s")
def dashboard():
    if not DATA_FILE.exists():
        st.warning("Waiting for telemetry data. Start the monitoring backend.")
        return

    try:
        data = pd.read_csv(DATA_FILE).fillna("")
    except (pd.errors.EmptyDataError, pd.errors.ParserError, OSError):
        st.warning("Waiting for readable telemetry data...")
        return

    if data.empty:
        st.warning("No measurements recorded yet.")
        return

    latest = data.iloc[-1]

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("CO₂", f"{latest['co2']} ppm")
    c2.metric("Temperature", f"{latest['temperature']} °C")
    c3.metric("Humidity", f"{latest['humidity']} %")
    c4.metric("Pressure", f"{latest['pressure']} hPa")

    if latest["faults"]:
        st.error(f"SENSOR FAULT: {latest['faults']}")
    if latest["alerts"]:
        st.warning(f"WARNING: {latest['alerts']}")
    if not latest["faults"] and not latest["alerts"]:
        st.success("Last recorded sample within simulated limits")

    st.caption(f"Last recorded sample: {latest['timestamp']}")
    st.divider()

    st.subheader("CO₂ concentration")
    fig = px.line(
        data.tail(100),
        x="timestamp",
        y="co2",
        labels={"co2": "CO₂ (ppm)", "timestamp": "Time"},
    )
    fig.add_hline(
        y=1000,
        line_dash="dash",
        line_color="red",
        annotation_text="Simulated alert threshold",
    )
    st.plotly_chart(fig)

    left, right = st.columns(2)
    with left:
        st.subheader("Temperature (°C)")
        st.line_chart(data.set_index("timestamp")["temperature"].tail(100))
    with right:
        st.subheader("Humidity (%)")
        st.line_chart(data.set_index("timestamp")["humidity"].tail(100))

    st.subheader("Cabin pressure (hPa)")
    st.line_chart(data.set_index("timestamp")["pressure"].tail(100))

    st.subheader("Telemetry history")
    st.dataframe(data.tail(20))


dashboard()
