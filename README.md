# SalaryScope 💼

A machine learning project that predicts employee salaries based on age, education, job title and years of experience.

## Features
- Salary prediction using Linear Regression
- Data cleaning and exploratory data analysis
- One-Hot Encoding for categorical features
- Model evaluation using MAE, RMSE and R²
- Interactive web app built with Streamlit

## Tech Stack
Python · Pandas · NumPy · Matplotlib · Seaborn · Scikit-learn · Streamlit

## Dataset
[Salary Data – Kaggle](https://www.kaggle.com/datasets/mohithsairamreddy/salary-data)

## Run Locally

```bash
git clone https://github.com/AyushiGH6126/salary-predictor.git
cd salary-predictor
pip install -r requirements.txt
python -m streamlit run app/app.py
```

## Model Results

- MAE: ~15,360
- RMSE: ~21,360
- R² Score: 0.84

*Results are from an initial random train-test split and may be optimistic due to repeated records in the dataset.*

## Live Demo
Coming soon!

---
Built by Ayushi using Python and Scikit-learn.
