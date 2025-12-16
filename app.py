from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import JSONResponse
import pandas as pd
import joblib

app = FastAPI(title="Insurance Cost Predictor")

# load pipeline
pipeline = joblib.load("models/pipeline.pkl")

# categorical mappings
SEX_MAP = {"male": 1, "female": 0}
SMOKER_MAP = {"yes": 1, "no": 0}
REGION_COLS = ['region_northwest','region_southeast','region_southwest']

class InsuranceInput(BaseModel):
    age: int
    sex: str
    bmi: float
    children: int
    smoker: str
    region: str

def input_to_features(data: InsuranceInput) -> pd.DataFrame:
    """
    Convert structured JSON to model features
    """
    feature_dict = {
        'age': data.age,
        'bmi': data.bmi,
        'children': data.children,
        'sex_male': SEX_MAP.get(data.sex.lower(), 0),
        'smoker_yes': SMOKER_MAP.get(data.smoker.lower(), 0),
        'region_northwest': 1 if data.region.lower() == 'northwest' else 0,
        'region_southeast': 1 if data.region.lower() == 'southeast' else 0,
        'region_southwest': 1 if data.region.lower() == 'southwest' else 0
    }
    return pd.DataFrame([feature_dict])

@app.post("/predict")
def predict(data: InsuranceInput):
    X_input = input_to_features(data)
    pred = pipeline.predict(X_input)[0]
    return JSONResponse(content={"predicted_charges": round(float(pred), 2)})

