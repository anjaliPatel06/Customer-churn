from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import pickle
import os

app = FastAPI()

# load the ml model

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "model", "pipeline.pkl")

pipeline = pickle.load(open(model_path, "rb"))

class Customer(BaseModel):
    Age: int
    Gender: str
    Tenure: int
    MonthlyCharges: float
    Contract: str
    PaymentMethod: str
    TotalCharges: float

@app.get('/')
def home():
    return {'message':'churn prediction api is running'}

@app.post('/predict')
def predict(data:Customer):
    #convert the input data to a dataframe
    input_data = pd.DataFrame([data.dict()])

    # make prediction
    prediction = pipeline.predict(input_data)[0]
    prob = pipeline.predict_proba(input_data)[0][1]

    return {
        "prediction": int(prediction),
        "probability": float(prob)
    }

