from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class BMIInput(BaseModel):
    height_cm : float
    weight_kg: float
    
@app.post("/calculate_bmi/")
def calculate_bmi(data: BMIInput):
    height_m = data.height_cm / 100
    bmi = data.weight_kg / (height_m ** 2)
    
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal weight"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    return {"bmi": round(bmi, 2), "category": category}
 