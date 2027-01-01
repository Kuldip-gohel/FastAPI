from fastapi import FastAPI
from fastapi.responses import JSONResponse
import pickle
from schema.pridiction_response import PredictionResponse
import pandas as pd
from schema.user_input import Userinput
from model.predict import predect_output, MODEL_VERSION

app = FastAPI()


# for human readable
@app.get("/")
def home():
    return {"message": "Welcome to the Insurance Premium Prediction API. Use the /predict endpoint to get predictions."}

# for machine readable
@app.get("/health")
def health_check():
    return {"status": "OK",
            "model_version": MODEL_VERSION,
            "model_loaded": True
            }

@app.post("/predict", response_model=PredictionResponse)
def predict_premium(data: Userinput):

    user_input = {
        "income_lpa": data.income_lpa,
        "city_tier": data.city_tier,
        "occupation": data.occupation,
        "bmi": data.bmi,
        "lifestyle_risk": data.lifestyle_risk,
        "age_group": data.age_group
    }


    try:
        prediction = predect_output(user_input)

        return JSONResponse(status_code=200, content={"response": prediction})
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})