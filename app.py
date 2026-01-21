import streamlit as st
import pandas as pd
import joblib

# 1. Load the saved model
@st.cache_resource # This keeps the model in memory so it's fast
def load_model():
    return joblib.load('greenhouse_model.pkl')

model = load_model()

# 2. App Title and Description
st.title("🌿 Smart Greenhouse Control Center")
st.markdown("Adjust the sensor values below to see the recommended control action.")

# 3. Sidebar Inputs
st.sidebar.header("Real-time Sensor Data")

region = st.sidebar.selectbox("Region", ["North", "South", "East", "West", "Central"])
out_temp = st.sidebar.slider("Outside Temp (°C)", -10.0, 50.0, 22.0)
out_hum = st.sidebar.slider("Outside Humidity (%)", 0, 100, 50)
in_temp = st.sidebar.slider("Inside Temp (°C)", 0.0, 50.0, 25.0)
in_hum = st.sidebar.slider("Inside Humidity (%)", 0, 100, 60)
solar = st.sidebar.number_input("Solar Radiation (W/m2)", 0, 1200, 400)
co2 = st.sidebar.number_input("CO2 Levels (ppm)", 300, 2000, 400)
soil = st.sidebar.slider("Soil Moisture (%)", 0, 100, 40)
set_temp = st.sidebar.number_input("Setpoint Temp (°C)", 15.0, 30.0, 24.0)
set_hum = st.sidebar.number_input("Setpoint Humidity (%)", 30, 80, 50)

# 4. Create Input DataFrame
input_data = pd.DataFrame([{
    'region': region,
    'outside_temp_C': out_temp,
    'outside_humidity_pct': out_hum,
    'inside_temp_C': in_temp,
    'inside_humidity_pct': in_hum,
    'solar_Radiation_Wm2': solar,
    'co2_ppm': co2,
    'soil_moisture_pct': soil,
    'setpoint_temp_C': set_temp,
    'setpoint_humidity_pct': set_hum
}])

# 5. Prediction Logic
if st.button("Predict Control Action"):
    prediction = model.predict(input_data)[0]
    
    # Visual feedback based on action
    st.subheader("Result:")
    st.success(f"The recommended action is: **{prediction}**")
    
    # Optional: Logic-based alerts
    if "Fan" in str(prediction):
        st.info("💡 High temperature or humidity detected. Activating ventilation.")
    elif "Irrigation" in str(prediction):
        st.info("💧 Low soil moisture detected. Starting water cycle.")

# 6. Show Input Data for transparency
with st.expander("View Raw Input Data"):
    st.write(input_data)