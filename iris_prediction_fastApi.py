from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

app = FastAPI()

model = joblib.load('model.pkl')

class ChurnFeatures(BaseModel):
    Age: float
    Gender: str          # 'Male' or 'Female'
    Tenure: float
    UsageFrequency: float
    SupportCalls: float
    PaymentDelay: float
    SubscriptionType: str  # 'Basic', 'Standard', 'Premium'
    ContractLength: str    # 'Monthly', 'Quarterly', 'Annual'
    TotalSpend: float
    LastInteraction: float

@app.get("/")
def read_root():
    return {"message": "Welcome to the Churn Prediction API"}

@app.post('/predict')
def predict(data: ChurnFeatures):
    df = pd.DataFrame([{
        "Age": data.Age,
        "Gender": data.Gender,
        "Tenure": data.Tenure,
        "UsageFrequency": data.UsageFrequency,
        "SupportCalls": data.SupportCalls,
        "PaymentDelay": data.PaymentDelay,
        "SubscriptionType": data.SubscriptionType,
        "ContractLength": data.ContractLength,
        "TotalSpend": data.TotalSpend,
        "LastInteraction": data.LastInteraction
    }])
    prediction = model.predict(df)
    result = "Churn" if prediction[0] == 1 else "Not Churn"
    return {'prediction': int(prediction[0]), 'label': result}
