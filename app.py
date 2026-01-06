import streamlit as st
import pandas as pd
import joblib  # <-- use joblib instead of pickle

# Load trained model
model = joblib.load("car_price_model.joblib")  # <-- updated filename and loading method

st.title("🚗 Car Price Prediction App")

st.write("Enter car details to predict price")

# User Inputs
fueltype = st.selectbox("Fuel Type", ["gas", "diesel"])
aspiration = st.selectbox("Aspiration", ["std", "turbo"])
doornumber = st.selectbox("Door Number", ["two", "four"])
carbody = st.selectbox("Car Body", ["sedan", "hatchback", "wagon", "convertible", "hardtop"])
drivewheel = st.selectbox("Drive Wheel", ["fwd", "rwd", "4wd"])
enginelocation = st.selectbox("Engine Location", ["front", "rear"])
enginetype = st.selectbox("Engine Type", ["ohc", "ohcf", "ohcv", "dohc", "l", "rotor"])
cylindernumber = st.selectbox("Cylinder Number", ["two","three","four","five","six","eight","twelve"])
fuelsystem = st.selectbox("Fuel System", ["mpfi","2bbl","1bbl","spfi","idi","mfi"])

wheelbase = st.number_input("Wheelbase", 80.0, 120.0)
carlength = st.number_input("Car Length", 140.0, 210.0)
carwidth = st.number_input("Car Width", 60.0, 75.0)
carheight = st.number_input("Car Height", 45.0, 60.0)
curbweight = st.number_input("Curb Weight", 1500, 4000)
enginesize = st.number_input("Engine Size", 60, 400)
boreratio = st.number_input("Bore Ratio", 2.0, 4.0)
stroke = st.number_input("Stroke", 2.0, 4.0)
compressionratio = st.number_input("Compression Ratio", 7.0, 23.0)
horsepower = st.number_input("Horsepower", 40, 300)
peakrpm = st.number_input("Peak RPM", 4000, 7000)
citympg = st.number_input("City MPG", 10, 60)
highwaympg = st.number_input("Highway MPG", 10, 60)

# Create input dataframe
input_data = pd.DataFrame([{
    'fueltype': fueltype,
    'aspiration': aspiration,
    'doornumber': doornumber,
    'carbody': carbody,
    'drivewheel': drivewheel,
    'enginelocation': enginelocation,
    'enginetype': enginetype,
    'cylindernumber': cylindernumber,
    'fuelsystem': fuelsystem,
    'wheelbase': wheelbase,
    'carlength': carlength,
    'carwidth': carwidth,
    'carheight': carheight,
    'curbweight': curbweight,
    'enginesize': enginesize,
    'boreratio': boreratio,
    'stroke': stroke,
    'compressionratio': compressionratio,
    'horsepower': horsepower,
    'peakrpm': peakrpm,
    'citympg': citympg,
    'highwaympg': highwaympg
}])

# Predict
if st.button("Predict Price"):
    prediction = model.predict(input_data)[0]
    st.success(f"💰 Predicted Car Price: {prediction:,.2f}")
