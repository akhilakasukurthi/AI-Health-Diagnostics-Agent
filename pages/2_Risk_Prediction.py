import streamlit as st
import pandas as pd
import joblib

model = joblib.load("model/health_model.pkl")

st.title("🩺 Health Risk Prediction")

age = st.number_input("Age", 1, 100, 25)

fever = st.selectbox("Fever", [0, 1])

cough = st.selectbox("Cough", [0, 1])

headache = st.selectbox("Headache", [0, 1])

fatigue = st.selectbox("Fatigue", [0, 1])

if st.button("Predict"):

    data = pd.DataFrame(
        [[age, fever, cough, headache, fatigue]],
        columns=[
            "Age",
            "Fever",
            "Cough",
            "Headache",
            "Fatigue"
        ]
    )

    prediction = model.predict(data)[0]

    st.success(
        f"Predicted Risk Level: {prediction}"
    )