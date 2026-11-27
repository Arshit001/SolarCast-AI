# ☀️ SolarCast AI
### AI-Powered Solar Generation Forecasting & Intelligent Energy Optimization

**Forecast. Optimize. Save. Decarbonize.**

SolarCast AI is an AI-powered solar energy forecasting and optimization platform designed for commercial and industrial buildings in India.

It combines weather forecasting, machine learning, and energy optimization to estimate solar photovoltaic (PV) generation and recommend when flexible electricity-consuming operations can be scheduled to make better use of available solar energy.

---

## 🚀 Project Overview

Solar energy production depends on weather conditions, solar irradiance, temperature, wind speed, and geographical location.

SolarCast AI uses historical solar-generation and weather data to train machine learning models. It then retrieves live weather forecasts and predicts upcoming solar generation for a selected location and installed PV capacity.

The platform also provides an initial energy scheduling recommendation to help facilities shift flexible electricity demand towards periods of higher solar availability.

### Core workflow

**Weather Forecast → ML Prediction → Solar Generation Forecast → Energy Optimization → Estimated Savings**

---

## ✨ Key Features

- **Solar Generation Forecasting:** Predicts hourly solar energy generation using a trained machine learning model.
- **Multi-City Support:** Supports eight Indian cities: Delhi, Mumbai, Bengaluru, Chennai, Hyderabad, Kolkata, Jaipur, and Ahmedabad.
- **Live Weather Integration:** Retrieves forecast weather variables through the Open-Meteo Forecast API.
- **Machine Learning:** Compares Random Forest and XGBoost regression models.
- **Energy Optimization:** Identifies high-solar-generation hours for flexible electricity demand.
- **Financial Impact Estimation:** Estimates potential electricity cost savings using a configurable tariff.
- **Carbon Impact Estimation:** Calculates indicative avoided grid emissions using a configurable emission factor.
- **Interactive Dashboard:** Built using Streamlit and Plotly.
- **Forecast Data Export:** Allows users to download forecast results as CSV.

---

## 🧠 Machine Learning Approach

### Data sources

| Source | Purpose |
|---|---|
| PVGIS | Historical solar radiation and PV generation data |
| Open-Meteo Historical Forecast API | Historical weather variables |
| Open-Meteo Forecast API | Live weather forecast inputs |

### Geographic coverage

The historical dataset covers eight Indian cities:

Delhi, Mumbai, Bengaluru, Chennai, Hyderabad, Kolkata, Jaipur, and Ahmedabad.

### Input features

The model uses nine features:

| Feature | Description |
|---|---|
| Latitude | Geographic latitude |
| Longitude | Geographic longitude |
| POA Irradiance | Plane-of-array solar irradiance |
| Temperature | Air temperature in °C |
| Wind Speed | Wind speed in m/s |
| Hour Sin | Cyclical hour encoding |
| Hour Cos | Cyclical hour encoding |
| Day Sin | Cyclical day-of-year encoding |
| Day Cos | Cyclical day-of-year encoding |

### Prediction target

`solar_energy_kwh_per_kwp`

The target represents hourly solar energy generation per installed kilowatt-peak (kWp), based on the PVGIS reference data.

### Models evaluated

1. Random Forest Regressor
2. XGBoost Regressor

The models were evaluated using a chronological train-test split on the 2022 dataset, with January–September used for training and October–December used for testing.

---

## 📊 Model Performance

The following results were obtained during the model evaluation:

| Metric | Random Forest | XGBoost |
|---|---:|---:|
| MAE | 0.03296 | 0.03303 |
| RMSE | 0.06311 | 0.06310 |
| R² Score | 0.93335 | 0.93337 |
| Training Time | 28.01 sec | 2.30 sec |

### Model selection

XGBoost was selected as the operational model because it achieved a marginally lower RMSE and R² score improvement, while requiring substantially less training time.

The difference in predictive performance between the two models is very small.

**Important evaluation note:** These metrics measure agreement with PVGIS simulated solar-generation output on a held-out period from the same year and the same eight cities. They do not establish equivalent accuracy against actual rooftop-meter measurements or performance in unseen cities and years.

---

## ⚙️ Energy Optimization

The current optimization module uses forecast solar generation to identify suitable high-generation hours for flexible electricity demand.

It estimates:

- Solar energy allocated to flexible loads.
- Potential grid electricity avoided.
- Estimated electricity cost savings.
- Indicative CO₂ emissions avoided.

### Calculation assumptions

The dashboard uses configurable assumptions, including:

- Flexible electricity demand (kWh).
- Electricity tariff (₹/kWh).
- Grid emission factor (kg CO₂/kWh).

Illustrative avoided-emissions calculations use:

`Avoided CO₂ = Grid electricity avoided × Emission factor`

These are estimates, not verified financial or environmental savings.

The current scheduling approach is a prototype heuristic. It does not yet enforce equipment-specific power limits, operating windows, or detailed operational constraints.

---

## 🖥️ Dashboard

The application is developed using Streamlit, with Plotly visualizations.

Dashboard capabilities include:

- Location and installed-capacity selection.
- Live solar generation forecast.
- Hourly generation visualization.
- Daily forecast summaries.
- Flexible-load optimization.
- Estimated financial and environmental impact.
- Downloadable forecast data.

### Dashboard Preview

Add your dashboard screenshots to the `screenshots/` directory and display them here.

Example:

```markdown
![SolarCast AI Dashboard](screenshots/dashboard.png)
```
