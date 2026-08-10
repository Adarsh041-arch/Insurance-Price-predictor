from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input import UserInput
import pandas as pd
from model.predict import model,predict_output,MODEL_VERSION


app=FastAPI()

@app.get("/")
def home():
    return {"message":"Welcome to the insurance premium predictor app"}

@app.get("/health")
def health_check():
    return {
        "status": "ok sir",
        "version":MODEL_VERSION
    }
      
@app.post("/predict")
def predict(data:UserInput):

    final_input={
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
    }
    try:
        prediction=predict_output(final_input)
        return JSONResponse(status_code=200, content={'predicted_category': prediction})
    except Exception as e:
        JSONResponse(status_code=500,content=str(e))