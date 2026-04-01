import streamlit as st
import requests

def main():
    st.title('Churn Prediction')

    Age = st.number_input('Age', min_value=0.0, max_value=100.0, value=30.0)
    Gender = st.selectbox('Gender', ['Male', 'Female'])
    Tenure = st.number_input('Tenure (months)', min_value=0.0, max_value=100.0, value=12.0)
    UsageFrequency = st.number_input('Usage Frequency', min_value=0.0, max_value=100.0, value=10.0)
    SupportCalls = st.number_input('Support Calls', min_value=0.0, max_value=50.0, value=1.0)
    PaymentDelay = st.number_input('Payment Delay (days)', min_value=0.0, max_value=100.0, value=0.0)
    SubscriptionType = st.selectbox('Subscription Type', ['Basic', 'Standard', 'Premium'])
    ContractLength = st.selectbox('Contract Length', ['Monthly', 'Quarterly', 'Annual'])
    TotalSpend = st.number_input('Total Spend', min_value=0.0, max_value=10000.0, value=500.0)
    LastInteraction = st.number_input('Last Interaction (days ago)', min_value=0.0, max_value=100.0, value=10.0)

    if st.button('Predict Churn'):
        features = {
            "Age": Age, "Gender": Gender, "Tenure": Tenure,
            "UsageFrequency": UsageFrequency, "SupportCalls": SupportCalls,
            "PaymentDelay": PaymentDelay, "SubscriptionType": SubscriptionType,
            "ContractLength": ContractLength, "TotalSpend": TotalSpend,
            "LastInteraction": LastInteraction
        }
        result = make_prediction(features)
        st.success(f'Prediction: {result}')

def make_prediction(features):
    response = requests.post("http://127.0.0.1:8000/predict", json=features)
    data = response.json()
    return data["label"]

if __name__ == '__main__':
    main()
