from fastapi import FastAPI
from pydantic import BaseModel
import joblib

app = FastAPI()
model = joblib.load("./models/house_Price_Ai.pkl")

class Data(BaseModel):
    sqft_living:int  
    sqft_lot:int     
    condition:int 


@app.post("/api/ai/predict")
def root(input:Data):
    print(input)
    result = model.predict([[input.sqft_living,input.sqft_lot,input.condition]])
    return {"result":result[0]}