import streamlit as st
import numpy as np
import pickle

# ----------------------------
# LOAD MODEL
# ----------------------------
@st.cache_resource
def load_model():
    with open("maternal_health_model.pkl", "rb") as file:
        data = pickle.load(file)
    return data

data = load_model()
model = data["model"]

# ----------------------------
# RISK MAPPING
# ----------------------------
risk_map = {
    0: "Low Risk",
    1: "Mid Risk",
    2: "High Risk"
}

# ----------------------------
# UI PAGE
# ----------------------------
def show_predict_page():
    st.title("🤖 Maternal Health Risk Prediction")
    st.write("Enter patient details below to predict health risk outcome.")

    age = st.text_input("Age")

    systolic_bp = st.slider(
        "Systolic Blood Pressure (mmHg)",
        90, 180, 120
    )

    diastolic_bp = st.slider(
        "Diastolic Blood Pressure (mmHg)",
        60, 120, 80
    )

    blood_sugar = st.slider(
        "Blood Sugar (mmol/L)",
        3.0, 20.0, 5.5, 0.1
    )

    body_temp = st.slider(
        "Body Temperature (°C)",
        35.0, 42.0, 37.0, 0.01
    )

    heart_rate = st.slider(
        "Heart Rate (bpm)",
        30, 200, 70 
    )

    if st.button("Get Result"):
        try:
            X = np.array([[
                float(age),
                float(systolic_bp),
                float(diastolic_bp),
                float(blood_sugar),
                float(body_temp),
                float(heart_rate)
            ]])

            prediction = model.predict(X)[0]

            st.subheader("Result")
            st.success(f"Patient Risk Level: {risk_map.get(prediction, 'Unknown')}")

            st.write(
                "This prediction is based on the input values provided. "
                "It is for informational purposes only and should not replace professional medical advice."
            )

        except ValueError:
            st.error("Please enter a valid age.")

# ----------------------------
# RUN APP
# ----------------------------
if __name__ == "__main__":
    show_predict_page()