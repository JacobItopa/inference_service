from fastapi import FastAPI
import numpy as np

app = FastAPI()

@app.post("/predict", summary="predict purchase probability")
async def predict(data: dict):
    """
    Receive customer data and return purchase probability
    """
    prediction = np.random.choice([0, 1])
    return {"prediction": int(prediction)}
