import streamlit as st
import pickle
import pandas as pd

# Load the trained model
model = pickle.load(open("house_price_model.pkl", "rb"))

st.set_page_config(page_title="House Price Prediction", page_icon="🏠")

st.title("🏠 House Price Prediction System")
st.write("Enter the house details below.")

# Numeric Inputs
area = st.number_input(
    "Area (sq.ft)",
    min_value=100,
    max_value=10000,
    value=1500
)

bedrooms = st.number_input(
    "Bedrooms",
    min_value=1,
    max_value=10,
    value=3
)

bathrooms = st.number_input(
    "Bathrooms",
    min_value=1,
    max_value=10,
    value=2
)

floors = st.number_input(
    "Floors",
    min_value=1,
    max_value=5,
    value=2
)

year = st.number_input(
    "Year Built",
    min_value=1900,
    max_value=2026,
    value=2015
)

# Categorical Inputs
location = st.selectbox(
    "Location",
    ["Downtown", "Suburban", "Rural"]
)

condition = st.selectbox(
    "Condition",
    ["Excellent", "Good", "Fair"]
)

garage = st.selectbox(
    "Garage",
    ["Yes", "No"]
)

# Prediction
if st.button("Predict Price"):

    input_data = pd.DataFrame({
        "Area": [area],
        "Bedrooms": [bedrooms],
        "Bathrooms": [bathrooms],
        "Floors": [floors],
        "YearBuilt": [year],
        "Location": [location],
        "Condition": [condition],
        "Garage": [garage]
    })

    prediction = model.predict(input_data)

    st.success(f"Estimated House Price: ${prediction[0]:,.2f}")