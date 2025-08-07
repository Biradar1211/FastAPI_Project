from fastapi import FastAPI
from pydantic import BaseModel
from model import model
import uvicorn

app = FastAPI()
class InputData(BaseModel):
    feature1: float

@app.get("/")
def index():
    return {"message": "hello world"}

@app.post("/predict")
def predict(data: InputData):
    input_feature = [[data.feature1]]
    prediction = model.predict(input_feature)
    return {"prediction": prediction[0]}

