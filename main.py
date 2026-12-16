
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
import joblib

app = FastAPI()

# Load PKL Model
model = joblib.load("linear_model.pkl")


class Exercise(BaseModel):
    hours: float


@app.get("/")
def home():
    return {"message": "Linear Regression API Running"}


# GET Method
@app.get("/predict")
def predict_get(hours: float):

    prediction = model.predict([[hours]])

    return {
        "hours": hours,
        "predicted_glucose": round(float(prediction[0]), 2)
    }


# POST Method
@app.post("/predict")
def predict_post(data: Exercise):

    prediction = model.predict([[data.hours]])

    return {
        "hours": data.hours,
        "predicted_glucose": round(float(prediction[0]), 2)
    }


