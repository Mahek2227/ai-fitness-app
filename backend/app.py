import os
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Predefined simple workouts and meal plans
workouts = {
    "weight loss": ["30 min jogging", "20 push-ups", "15 squats", "10 burpees"],
    "muscle gain": ["Bench press 3x10", "Squats 3x12", "Pull-ups 3x8", "Plank 3 min"],
    "fitness": ["20 min cardio", "15 push-ups", "15 sit-ups", "10 lunges"]
}

meals = {
    "vegetarian": [
        "Breakfast: Oatmeal with fruits",
        "Lunch: Rice with dal and vegetables",
        "Snack: Nuts and fruits",
        "Dinner: Vegetable soup with bread"
    ],
    "non-vegetarian": [
        "Breakfast: Eggs and toast",
        "Lunch: Chicken with rice and salad",
        "Snack: Yogurt and fruits",
        "Dinner: Grilled fish with vegetables"
    ]
}

@app.route("/generate", methods=["POST"])
def generate():
    data = request.json
    goal = data.get("goal", "fitness").lower()
    diet = data.get("diet", "vegetarian").lower()

    # Select workout plan
    workout_plan = workouts.get(goal, workouts["fitness"])
    # Select meal plan
    meal_plan = meals.get(diet, meals["vegetarian"])

    plan_text = "Workout Plan:\n"
    for i, w in enumerate(workout_plan, 1):
        plan_text += f"{i}. {w}\n"

    plan_text += "\nMeal Plan:\n"
    for m in meal_plan:
        plan_text += f"{m}\n"

    return jsonify({"plan": plan_text})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
   
