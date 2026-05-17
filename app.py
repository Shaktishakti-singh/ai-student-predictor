import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("student_ai_model.pkl")

# Title
st.title("AI Student GPA Predictor")

st.write("Enter Student Details")

# Inputs

major = st.selectbox("Major Category", ["Engineering", "Science", "Commerce"])

year = st.slider("Year of Study", 1, 4, 1)

gpa = st.slider("Pre Semester GPA", 0.0, 10.0, 7.0)

genai_hours = st.slider("Weekly GenAI Hours", 0, 50, 10)

use_case = st.selectbox("Primary Use Case", ["Assignments", "Research", "Coding"])

prompt_skill = st.slider("Prompt Engineering Skill", 1, 10, 5)

tool_diversity = st.slider("Tool Diversity", 1, 10, 5)

paid = st.selectbox("Paid Subscription", ["Yes", "No"])

study_hours = st.slider("Traditional Study Hours", 0, 15, 5)

dependency = st.slider("Perceived AI Dependency", 1, 10, 5)

policy = st.selectbox("Institutional Policy", ["Allowed", "Restricted"])

anxiety = st.slider("Anxiety Level During Exams", 1, 10, 5)

skill_score = st.slider("Skill Retention Score", 1, 10, 5)

burnout = st.selectbox("Burnout Risk Level", ["Low", "Medium", "High"])

# Convert categorical data manually

major_map = {
    "Engineering": 0,
    "Science": 1,
    "Commerce": 2
}

use_case_map = {
    "Assignments": 0,
    "Research": 1,
    "Coding": 2
}

paid_map = {
    "No": 0,
    "Yes": 1
}

policy_map = {
    "Allowed": 0,
    "Restricted": 1
}

burnout_map = {
    "Low": 0,
    "Medium": 1,
    "High": 2
}

# Create dataframe

input_data = pd.DataFrame({
    'Major_Category': [major_map[major]],
    'Year_of_Study': [year],
    'Pre_Semester_GPA': [gpa],
    'Weekly_GenAI_Hours': [genai_hours],
    'Primary_Use_Case': [use_case_map[use_case]],
    'Prompt_Engineering_Skill': [prompt_skill],
    'Tool_Diversity': [tool_diversity],
    'Paid_Subscription': [paid_map[paid]],
    'Traditional_Study_Hours': [study_hours],
    'Perceived_AI_Dependency': [dependency],
    'Institutional_Policy': [policy_map[policy]],
    'Anxiety_Level_During_Exams': [anxiety],
    'Skill_Retention_Score': [skill_score],
    'Burnout_Risk_Level': [burnout_map[burnout]]
})

# Prediction

if st.button("Predict GPA"):

    prediction = model.predict(input_data)

    st.success(f"Predicted GPA: {prediction[0]:.2f}")