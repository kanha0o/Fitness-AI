import os
import streamlit as st
from groq import Groq

import os
# 🔑 Add your Groq API Key here
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# Function to generate full health plan (ONLY ONE API CALL)
def get_full_health_plan(name, age, weight, height, activity_level, dietary_preference, fitness_goal):
    
    prompt = f"""
    Create a complete personalized health and fitness plan.

    Name: {name}
    Age: {age}
    Weight: {weight} kg
    Height: {height} cm
    Activity Level: {activity_level}
    Diet Preference: {dietary_preference}
    Goal: {fitness_goal}

    Include:
    1. Meal Plan (Breakfast, Lunch, Dinner, Snacks)
    2. Workout Plan (Warm-up, Exercises, Cool-down)
    3. Nutrition Breakdown (Calories, Protein, Carbs, Fats)
    4. Hydration Tips
    5. Weekly Schedule
    6. Tips for consistency and progress tracking

    Format nicely using headings and tables.
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content


# Streamlit UI Setup
st.set_page_config(page_title="AI Health & Fitness Plan", page_icon="🏋️‍♂️", layout="wide")

# Custom Styling
st.markdown("""
    <style>
        .title {
            text-align: center;
            font-size: 48px;
            font-weight: bold;
            color: #FF6347;
        }
        .subtitle {
            text-align: center;
            font-size: 24px;
            color: #4CAF50;
        }
        .goal-card {
            padding: 20px;
            margin: 10px;
            background-color: #FFF;
            border-radius: 10px;
            box-shadow: 2px 2px 10px rgba(0, 0, 0, 0.1);
        }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown('<h1 class="title">🏋️‍♂️ AI Health & Fitness Plan Generator</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Personalized fitness and nutrition plans to help you achieve your goals!</p>', unsafe_allow_html=True)

# Sidebar Inputs
st.sidebar.header("⚙️ Enter Your Details")

age = st.sidebar.number_input("Age", 10, 100, 25)
weight = st.sidebar.number_input("Weight (kg)", 30, 200, 70)
height = st.sidebar.number_input("Height (cm)", 100, 250, 170)
activity_level = st.sidebar.selectbox("Activity Level", ["Low", "Moderate", "High"])
dietary_preference = st.sidebar.selectbox("Diet Type", ["Keto", "Vegetarian", "Low Carb", "Balanced"])
fitness_goal = st.sidebar.selectbox("Goal", ["Weight Loss", "Muscle Gain", "Endurance", "Flexibility"])

name = st.text_input("Enter your name", "John Doe")

st.markdown("---")

# Generate Button
if st.sidebar.button("🚀 Generate Plan"):
    with st.spinner("Generating your AI health plan..."):
        result = get_full_health_plan(name, age, weight, height, activity_level, dietary_preference, fitness_goal)

        st.subheader("📋 Your Personalized Plan")
        st.markdown(result)

        st.info("This plan includes diet, workout, and lifestyle tips tailored for you.")

# Motivation Card
st.markdown("""
    <div class="goal-card">
        <h4>🏆 Stay Focused, Stay Fit!</h4>
        <p>Consistency is the key. Small daily improvements lead to big results.</p>
    </div>
""", unsafe_allow_html=True)