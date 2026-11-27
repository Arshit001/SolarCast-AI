
import streamlit as st
import pandas as pd
import numpy as np
import requests
import joblib
import plotly.express as px
import plotly.graph_objects as go

# =========================================
# PAGE CONFIGURATION
# =========================================

st.set_page_config(
    page_title="SolarCast AI | Energy Intelligence",
    page_icon="☀️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================
# CUSTOM UI DESIGN
# =========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #f5f8f6;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

section[data-testid="stSidebar"] {
    background-color: #102d24;
}

section[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

.hero {
    background: linear-gradient(115deg, #103b2e, #187653);
    padding: 32px;
    border-radius: 20px;
    color: white;
    margin-bottom: 28px;
}

.hero h1 {
    color: white;
    font-size: 38px;
    font-weight: 800;
    margin-bottom: 8px;
}

.hero p {
    color: #d9f3e7;
    font-size: 15px;
}

.section-heading {
    color: #163d30;
    font-size: 23px;
    font-weight: 750;
    margin-top: 25px;
    margin-bottom: 15px;
}

.metric-card {
    background: white;
    border: 1px solid #e3ece7;
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 3px 12px rgba(20, 65, 45, 0.04);
    min-height: 125px;
}

.metric-label {
    color: #718078;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    color: #153d2e;
    font-size: 27px;
    font-weight: 800;
    margin-top: 10px;
}

.metric-note {
    color: #198754;
    font-size: 12px;
    margin-top: 5px;
}

.info-card {
    background: #e8f5ee;
    border-left: 4px solid #16845a;
    padding: 17px;
    border-radius: 10px;
    color: #174c36;
}

.stButton > button {
    background: #16845a;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 11px 20px;
    font-weight: 700;
    width: 100%;
}

.stButton > button:hover {
    background: #106c48;
    color: white;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #e3ece7;
    border-radius: 12px;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# =========================================
# LOAD MODEL
# =========================================

@st.cache_resource
def load_model():
    return joblib.load("models/best_model.joblib")

model = load_model()

# =========================================
# CITY COORDINATES
# =========================================

locations = {
    "Delhi": (28.6139, 77.2090),
    "Mumbai": (19.0760, 72.8777),
    "Bengaluru": (12.9716, 77.5946),
    "Chennai": (13.0827, 80.2707),
    "Hyderabad": (17.3850, 78.4860),
    "Kolkata": (22.5726, 88.3639),
    "Jaipur": (26.9124, 75.7877),
    "Ahmedabad": (23.0225, 72.5714)
}

# =========================================
# SIDEBAR
# =========================================

st.sidebar.markdown("## ☀️ SolarCast AI")
st.sidebar.caption("ENERGY INTELLIGENCE PLATFORM")

st.sidebar.divider()

st.sidebar.markdown("### Facility Configuration")

city = st.sidebar.selectbox(
    "Facility Location",
    list(locations.keys())
)

capacity = st.sidebar.number_input(
    "Solar Capacity (kWp)",
    min_value=1.0,
    max_value=10000.0,
    value=100.0,
    step=10.0
)

st.sidebar.divider()

st.sidebar.markdown("### Energy Parameters")

flexible_load = st.sidebar.number_input(
    "Flexible Daily Load (kWh)",
    min_value=1.0,
    value=30.0
)

tariff = st.sidebar.number_input(
    "Electricity Tariff (₹/kWh)",
    min_value=0.1,
    value=8.0
)

emission_factor = st.sidebar.number_input(
    "Grid Emission Factor (kg CO₂/kWh)",
    min_value=0.0,
    value=0.716
)

st.sidebar.divider()

generate = st.sidebar.button(
    "☀️ Generate Solar Forecast",
    type="primary"
)

st.sidebar.caption(
    "Powered by Machine Learning and Open-Meteo Weather Data"
)

# =========================================
# HERO SECTION
# =========================================

st.markdown("""
<div class="hero">
    <h1>☀️ SolarCast AI</h1>
    <p>Intelligent Solar Forecasting & Energy Optimization</p>
    <p>
    Predict solar generation. Optimize industrial energy usage.
    Reduce operational costs and carbon emissions.
    </p>
</div>
""", unsafe_allow_html=True)

# =========================================
# FORECAST GENERATION
# =========================================

if generate:

    lat, lon = locations[city]

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": (
            "temperature_2m,"
            "wind_speed_10m,"
            "global_tilted_irradiance"
        ),
        "tilt": 20,
        "azimuth": 0,
        "wind_speed_unit": "ms",
        "timezone": "Asia/Kolkata",
        "forecast_days": 3
    }

    try:

        with st.spinner("Analyzing weather and predicting solar generation..."):

            response = requests.get(
                url,
                params=params,
                timeout=60
            )

            response.raise_for_status()

            weather = response.json()["hourly"]

            df = pd.DataFrame({
                "timestamp": pd.to_datetime(weather["time"]),
                "poa_wm2": weather["global_tilted_irradiance"],
                "temperature_c": weather["temperature_2m"],
                "wind_speed_ms": weather["wind_speed_10m"]
            })

            df["timestamp"] = df["timestamp"].dt.tz_localize(
                "Asia/Kolkata"
            )

            df["latitude"] = lat
            df["longitude"] = lon

            df["hour"] = df["timestamp"].dt.hour
            df["day_of_year"] = df["timestamp"].dt.dayofyear

            df["hour_sin"] = np.sin(
                2 * np.pi * df["hour"] / 24
            )

            df["hour_cos"] = np.cos(
                2 * np.pi * df["hour"] / 24
            )

            df["day_sin"] = np.sin(
                2 * np.pi * df["day_of_year"] / 365.25
            )

            df["day_cos"] = np.cos(
                2 * np.pi * df["day_of_year"] / 365.25
            )

            features = [
                "latitude", "longitude", "poa_wm2",
                "temperature_c", "wind_speed_ms",
                "hour_sin", "hour_cos", "day_sin", "day_cos"
            ]

            df["generation_per_kwp"] = np.maximum(
                model.predict(df[features]), 0
            )

            df["generation_kwh"] = (
                df["generation_per_kwp"] * capacity
            )

        # Store results in session state
        st.session_state["solar_df"] = df
        st.session_state["solar_city"] = city
        st.session_state["solar_capacity"] = capacity

        st.success("Solar forecast generated successfully!")

    except Exception as e:
        st.error(f"Unable to generate forecast: {e}")

# =========================================
# DISPLAY DASHBOARD
# =========================================

if "solar_df" in st.session_state:

    df = st.session_state["solar_df"]

    city = st.session_state["solar_city"]
    capacity = st.session_state["solar_capacity"]

    total_generation = df["generation_kwh"].sum()

    daily = (
        df.groupby(df["timestamp"].dt.date)["generation_kwh"]
        .sum()
        .reset_index()
    )

    daily.columns = ["Date", "Generation (kWh)"]

    # =====================================
    # KPI CARDS
    # =====================================

    st.markdown(
        '<div class="section-heading">Energy Overview</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    metrics = [
        ("TOTAL GENERATION", f"{total_generation:,.2f} kWh", "72-hour estimate"),
        ("SYSTEM CAPACITY", f"{capacity:,.1f} kWp", "Installed rooftop solar"),
        ("LOCATION", city, "Selected facility"),
        ("FORECAST PERIOD", "72 Hours", "Live weather forecast")
    ]

    for col, (label, value, note) in zip(
        [c1, c2, c3, c4], metrics
    ):

        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
                <div class="metric-note">{note}</div>
            </div>
            """, unsafe_allow_html=True)

    # =====================================
    # TABS
    # =====================================

    overview_tab, optimization_tab, data_tab = st.tabs([
        "📊 Generation Analytics",
        "⚡ Energy Optimization",
        "📋 Forecast Data"
    ])

    # =====================================
    # OVERVIEW TAB
    # =====================================

    with overview_tab:

        st.markdown(
            '<div class="section-heading">Hourly Solar Generation</div>',
            unsafe_allow_html=True
        )

        fig = px.area(
            df,
            x="timestamp",
            y="generation_kwh",
            markers=True,
            labels={
                "timestamp": "Date & Time (IST)",
                "generation_kwh": "Energy (kWh)"
            }
        )

        fig.update_traces(
            line=dict(color="#16845a", width=3),
            fillcolor="rgba(22,132,90,0.14)"
        )

        fig.update_layout(
            template="plotly_white",
            height=420,
            hovermode="x unified",
            margin=dict(l=15, r=15, t=20, b=15)
        )

        st.plotly_chart(fig, use_container_width=True)

        st.markdown(
            '<div class="section-heading">Daily Generation Forecast</div>',
            unsafe_allow_html=True
        )

        fig_daily = px.bar(
            daily,
            x="Date",
            y="Generation (kWh)",
            text_auto=".2f"
        )

        fig_daily.update_traces(
            marker_color="#16845a",
            textposition="outside"
        )

        fig_daily.update_layout(
            template="plotly_white",
            height=350,
            margin=dict(l=15, r=15, t=20, b=15)
        )

        st.plotly_chart(fig_daily, use_container_width=True)

        st.markdown(
            '<div class="info-card">'
            'Forecasts are estimates based on weather predictions '
            'and a model trained against PVGIS simulated generation.'
            '</div>',
            unsafe_allow_html=True
        )

    # =====================================
    # OPTIMIZATION TAB
    # =====================================

    with optimization_tab:

        st.markdown(
            '<div class="section-heading">Smart Energy Scheduling</div>',
            unsafe_allow_html=True
        )

        selected_date = st.selectbox(
            "Select Operating Date",
            daily["Date"].tolist(),
            key="operating_date"
        )

        day = df[
            df["timestamp"].dt.date == selected_date
        ].copy()

        day = day.sort_values(
            "generation_kwh",
            ascending=False
        )

        remaining = flexible_load
        scheduled = []

        for _, row in day.iterrows():

            if remaining <= 0:
                break

            if row["generation_kwh"] <= 0:
                continue

            allocation = min(
                row["generation_kwh"],
                remaining
            )

            scheduled.append({
                "Recommended Hour": row["timestamp"],
                "Solar Available (kWh)": row["generation_kwh"],
                "Flexible Load (kWh)": allocation
            })

            remaining -= allocation

        allocated = flexible_load - remaining

        savings = allocated * tariff
        co2 = allocated * emission_factor

        a, b, c = st.columns(3)

        a.metric(
            "Solar Energy Allocated",
            f"{allocated:.2f} kWh"
        )

        b.metric(
            "Estimated Cost Savings",
            f"₹{savings:,.2f}"
        )

        c.metric(
            "Estimated CO₂ Avoided",
            f"{co2:.2f} kg"
        )

        st.markdown("### Recommended Operating Hours")

        if scheduled:

            schedule_df = pd.DataFrame(scheduled)

            st.dataframe(
                schedule_df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.warning(
                "No suitable solar generation hours found."
            )

        if remaining > 0:

            st.warning(
                f"{remaining:.2f} kWh of flexible demand "
                "remains uncovered by forecast solar."
            )

        st.caption(
            "Savings assume scheduled solar energy directly "
            "displaces grid electricity. Actual savings depend "
            "on operational and grid conditions."
        )

    # =====================================
    # DATA TAB
    # =====================================

    with data_tab:

        st.markdown(
            '<div class="section-heading">Hourly Forecast Records</div>',
            unsafe_allow_html=True
        )

        st.dataframe(
            df[
                [
                    "timestamp",
                    "poa_wm2",
                    "temperature_c",
                    "wind_speed_ms",
                    "generation_kwh"
                ]
            ].round(3),
            use_container_width=True,
            hide_index=True
        )

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Forecast CSV",
            data=csv,
            file_name="solarcast_forecast.csv",
            mime="text/csv"
        )

else:

    st.info(
        "Configure your facility in the sidebar and click "
        "'Generate Solar Forecast' to begin."
    )

    st.markdown("""
    ### What SolarCast AI offers

    - ☀️ AI-powered solar generation forecasting
    - 📊 Hourly and daily energy analytics
    - ⚡ Intelligent energy scheduling
    - 💰 Electricity cost savings estimates
    - 🌱 Carbon emission reduction estimates
    """)

# =========================================
# FOOTER
# =========================================

st.divider()

st.markdown(
    "<center style='color:#718078;font-size:12px;'>"
    "SolarCast AI | Climate Technology & Clean Energy "
    "| AI-Powered Energy Intelligence"
    "</center>",
    unsafe_allow_html=True
)
