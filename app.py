import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open('fraud_model.pkl', 'rb'))

st.title("💳 Fraud Detection System")

# Inputs
amount = st.number_input("Enter Amount")
step = st.number_input("Enter Step (Time)")

# Example: adjust based on your features
type_transfer = st.selectbox("Is Transfer?", [0, 1])
type_cashout = st.selectbox("Is Cash-Out?", [0, 1])

if st.button("Predict"):
    missing_features = [0]*7
    features = np.array([[step, amount, type_transfer, type_cashout] + missing_features])
    prediction = model.predict(features)

    if prediction[0] == 1:
        st.error("🚨 Fraud Detected!")
    else:
        st.success("✅ Not Fraud")