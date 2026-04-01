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

