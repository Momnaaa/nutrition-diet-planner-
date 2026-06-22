from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# -------------------------
# CORS (Frontend connect ke liye)
# -------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------
# Fake Database
# -------------------------
users_db = []
history = []

# -------------------------
# HOME ROUTE
# -------------------------
@app.get("/")
def home():
    return {"message": "Nutrition Diet Planner API is running 🚀"}

# -------------------------
# BMI MODEL
# -------------------------
class BMIRequest(BaseModel):
    weight: float
    height: float

# -------------------------
# BMI CALCULATOR
# -------------------------
@app.post("/bmi")
def calculate_bmi(data: BMIRequest):

    bmi = data.weight / (data.height * data.height)

    if bmi < 18.5:
        status = "Underweight"
    elif bmi < 24.9:
        status = "Normal"
    else:
        status = "Overweight"

    # SAVE HISTORY
    history.append({
        "weight": data.weight,
        "height": data.height,
        "bmi": round(bmi, 2),
        "status": status
    })

    return {
        "bmi": round(bmi, 2),
        "status": status
    }

# -------------------------
# USER MODEL
# -------------------------
class User(BaseModel):
    username: str
    password: str

# -------------------------
# REGISTER API
# -------------------------
@app.post("/register")
def register(user: User):

    for u in users_db:
        if u["username"] == user.username:
            return {"message": "User already exists"}

    users_db.append(user.dict())
    return {"message": "User registered successfully"}

# -------------------------
# LOGIN API
# -------------------------
@app.post("/login")
def login(user: User):

    for u in users_db:
        if u["username"] == user.username and u["password"] == user.password:
            return {"message": "Login successful"}

    return {"message": "Invalid credentials"}

# -------------------------
# DIET MODEL
# -------------------------
class DietRequest(BaseModel):
    bmi: float

# -------------------------
# DIET PLAN API
# -------------------------
@app.post("/diet-plan")
def diet_plan(data: DietRequest):

    if data.bmi < 18.5:
        category = "Weight Gain Diet"
        plan = [
            "Breakfast: Eggs + Milk + Bread",
            "Lunch: Rice + Chicken + Vegetables",
            "Dinner: Pasta + Yogurt",
            "Snack: Nuts + Banana"
        ]

    elif data.bmi < 24.9:
        category = "Balanced Diet"
        plan = [
            "Breakfast: Oats + Fruit",
            "Lunch: Rice + Chicken + Salad",
            "Dinner: Soup + Vegetables",
            "Snack: Fruits"
        ]

    else:
        category = "Weight Loss Diet"
        plan = [
            "Breakfast: Green Tea + Eggs",
            "Lunch: Salad + Grilled Chicken",
            "Dinner: Soup + Vegetables",
            "Snack: Apple / Green Tea"
        ]

    return {
        "category": category,
        "diet_plan": plan
    }

# -------------------------
# HISTORY API (NEW FOR CHART)
# -------------------------
@app.get("/history")
def get_history():
    return history