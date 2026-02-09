import streamlit as st
import requests
import os

API_URL = os.getenv("API_URL", "http://localhost:8000/predict")

st.title('Customer churn prediction')
st.write('Enter customer details')

# inputs
age = st.number_input('Age', min_value=18, max_value=100)
gender = st.selectbox("Gender", ['Male', 'Female'])
tenure = st.number_input("Tenure (months)", min_value=0)
monthly = st.number_input('Monthly charges')
contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
payment = st.selectbox("Payment Method", ["Electronic check", "Mailed check", "Bank transfer", "Credit card"])
total = st.number_input("Total Charges")

if st.button('Predict churn'):
    data = {
        'Age': age,
        'Gender': gender,
        'Tenure': tenure,
        "MonthlyCharges": monthly,
        "Contract": contract,
        "PaymentMethod": payment,
        "TotalCharges": total
    }

    try:
        res = requests.post(API_URL, json=data)

        # ✅ Backend response check
        if res.status_code != 200:
            st.error(f"Backend error ({res.status_code}): {res.text}")
            st.stop()

        result = res.json()

        st.success("Prediction Done ✅")

        if result['prediction'] == 1:
            st.error("⚠ Customer Likely To Churn")
        else:
            st.success("✅ Customer Will Stay (No Churn)")

        st.write("Churn Probability:", round(result["probability"], 3))

    except Exception as e:
        st.error(f"Connection error: {e}")
