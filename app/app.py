
import streamlit as st
import pandas as pd
import joblib
import json

from pathlib import Path

# Project paths
ROOT = Path(__file__).resolve().parent.parent

MODEL_PATH = ROOT / "models" / "salary_model.pkl"
OPTIONS_PATH = ROOT / "app" / "options.json"

st.set_page_config(
    page_title="SalaryScope",
    page_icon="💼",
    layout="centered"
)

# Load model
@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

# Load categories
@st.cache_data
def load_options():
    with open(OPTIONS_PATH, "r", encoding="utf-8") as file:
        return json.load(file)

model = load_model()
options = load_options()

# Application heading
st.title("💼 SalaryScope")
st.subheader("Smart Salary Prediction System")

st.write(
    "Estimate salary based on education, "
    "professional experience and job title."
)

st.divider()

# User inputs
st.header("Enter Employee Details")

with st.form("salary_form"):

    age = st.number_input(
        "Age",
        min_value=21,
        max_value=62,
        value=28
    )

    experience = st.number_input(
        "Years of Experience",
        min_value=0.0,
        max_value=34.0,
        value=2.0,
        step=0.5
    )

    education = st.selectbox(
        "Education Level",
        options["education_levels"]
    )

    job_title = st.selectbox(
        "Job Title",
        options["job_titles"]
    )

    submitted = st.form_submit_button(
        "Predict Salary",
        use_container_width=True
    )

# Prediction
if submitted:

    input_data = pd.DataFrame([{
        "Age": age,
        "Years of Experience": experience,
        "Education Level": education,
        "Job Title": job_title
    }])

    prediction = model.predict(input_data)[0]

    st.success("Salary prediction generated!")

    st.metric(
        "Estimated Salary (dataset units)",
        f"{prediction:,.0f}"
    )

    st.info(
        "This is an estimate based on historical dataset "
        "patterns, not a guaranteed salary or current "
        "market compensation."
    )

st.divider()

st.caption(
    "SalaryScope | Built with Python, Pandas and Scikit-learn"
)
