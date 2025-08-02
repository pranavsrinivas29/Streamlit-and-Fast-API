import streamlit as st
import requests

st.title("BMI Calculator")

height = st.number_input("Enter height (cm):", min_value=50.0, max_value=250.0)
weight = st.number_input("Enter weight (kg): ", min_value=10.0, max_value=100.0)

if st.button("Calculate BMI"):
    url = "http://localhost:8000/calculate_bmi/"
    data = {"height_cm": height, "weight_kg": weight}
    response = requests.post(url, json=data)

    if response.status_code == 200:
        result = response.json()
        st.success(f"BMI: {result['bmi']} ({result['category']})")
    else:
        st.error("Failed to calculate BMI. Is FastAPI running?")