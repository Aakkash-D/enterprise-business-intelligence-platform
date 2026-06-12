import streamlit as st
import joblib
import pandas as pd

st.set_page_config(page_title="Churn Prediction", page_icon="🤖")

st.title("🤖 Customer Churn Prediction")

# Load model
model = joblib.load("api/customer_churn_model.joblib")

# -----------------------
# User Inputs
# -----------------------

tenure_months = st.number_input(
    "Tenure (Months)",
    min_value=0,
    max_value=120,
    value=12
)

monthly_charges = st.number_input(
    "Monthly Charges",
    min_value=0.0,
    value=50.0
)

support_calls = st.number_input(
    "Support Calls",
    min_value=0,
    max_value=20,
    value=1
)

contract = st.selectbox(
    "Contract",
    ["Month-to-month", "One year", "Two year"]
)

payment_method = st.selectbox(
    "Payment Method",
    [
        "Electronic check",
        "Mailed check",
        "Bank transfer",
        "Credit card"
    ]
)

internet_service = st.selectbox(
    "Internet Service",
    [
        "Fiber optic",
        "DSL",
        "No"
    ]
)

senior_citizen = st.selectbox(
    "Senior Citizen",
    [0, 1]
)

# -----------------------
# Prediction
# -----------------------

if st.button("Predict Churn"):

    input_df = pd.DataFrame({
        "support_calls": [support_calls],
        "monthly_charges": [monthly_charges],
        "contract": [contract],
        "tenure_months": [tenure_months],
        "payment_method": [payment_method],
        "internet_service": [internet_service],
        "senior_citizen": [senior_citizen]
    })

    prediction = model.predict(input_df)[0]

    probability = model.predict_proba(input_df)[0][1]

    if prediction == 1:
        st.error("⚠️ Customer is likely to churn.")
    else:
        st.success("✅ Customer is likely to stay.")

    st.metric(
        "Churn Probability",
        f"{probability*100:.2f}%"
    )