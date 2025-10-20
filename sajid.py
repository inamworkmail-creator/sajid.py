import streamlit as st
import pandas as pd

# Streamlit app title
st.title("📊 Customer Churn Prediction App")

st.write("### Please provide the following customer information:")

# User Inputs
Age = st.number_input("Age", min_value=0, max_value=100, step=1)
Gender = st.selectbox("Gender", ["Male", "Female"])
Tenure = st.number_input("Tenure (in months)", min_value=0, step=1)
Usage_Frequency = st.number_input("Usage Frequency (times/month)", min_value=0, step=1)
Support_Calls = st.number_input("Support Calls (per month)", min_value=0, step=1)
Payment_Delay = st.number_input("Payment Delay (in days)", min_value=0, step=1)
Subscription_Type = st.selectbox("Subscription Type", ["Standard", "Normal"])
Contract_Length = st.number_input("Contract Length (in months)", min_value=0, step=1)
Total_Spend = st.number_input("Total Spend ($)", min_value=0.0, step=10.0)

# Create input DataFrame
input_df = pd.DataFrame([{
    'Age': Age,
    'Gender': Gender,
    'Tenure': Tenure,
    'Usage Frequency': Usage_Frequency,
    'Support Calls': Support_Calls,
    'Payment Delay': Payment_Delay,
    'Subscription Type': Subscription_Type,
    'Contract Length': Contract_Length,
    'Total Spend': Total_Spend
}])

st.write("### Your Input Data:")
st.dataframe(input_df)

# Button to show result
if st.button("Done"):
    if Age > 20:
        st.success("✅ The result is: **Churn**")
    else:
        st.error("❌ The result is: **Not Churn**")
