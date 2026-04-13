import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open('fraud_model.pkl', 'rb'))

st.title("💳 Fraud Detection System")

# ================= INPUTS ================= #

step = st.number_input("Step (Time)", min_value=0)
amount = st.number_input("Amount", min_value=0.0)

oldbalanceOrg = st.number_input("Old Balance (Sender)", min_value=0.0)
newbalanceOrig = st.number_input("New Balance (Sender)", min_value=0.0)

oldbalanceDest = st.number_input("Old Balance (Receiver)", min_value=0.0)
newbalanceDest = st.number_input("New Balance (Receiver)", min_value=0.0)

st.subheader("Transaction Type")

type_cashin = st.selectbox("Cash-In?", [0, 1])
type_cashout = st.selectbox("Cash-Out?", [0, 1])
type_debit = st.selectbox("Debit?", [0, 1])
type_payment = st.selectbox("Payment?", [0, 1])
type_transfer = st.selectbox("Transfer?", [0, 1])

# ================= PREDICTION ================= #

if st.button("Predict"):

    features = np.array([[
        step,
        amount,
        oldbalanceOrg,
        newbalanceOrig,
        oldbalanceDest,
        newbalanceDest,
        type_cashin,
        type_cashout,
        type_debit,
        type_payment,
        type_transfer
    ]])

    prediction = model.predict(features)

    if prediction[0] == 1:
        st.error("🚨 Fraud Detected!")
    else:
        st.success("✅ Not Fraud")
