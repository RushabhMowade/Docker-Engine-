import streamlit as st
import pickle
import pandas as pd

# Load model
model = pickle.load(open("model.pkl", "rb"))

st.title("Insurance Premium Category Predictor")

st.markdown("Enter your details below :")

age = st.number_input("Age", min_value=1, max_value=119, value=30)
weight = st.number_input("Weight (kg)", min_value=1.0, value=65.0)
height = st.number_input("Height (mtrs)", min_value=0.5, max_value=2.5, value=1.7)
income_lpa = st.number_input("Annual income (LPA)", min_value=0.1, value=10.0)

smoker = st.selectbox("Are you a smoker", options=[True, False])

city = st.text_input("City", value="Mumbai")
# BMI
bmi = weight / (height ** 2)

# Lifestyle Risk
if smoker and bmi > 30:
    lifestyle_risk = "high"
elif smoker or bmi > 27:
    lifestyle_risk = "medium"
else:
    lifestyle_risk = "low"

# Age Group
if age < 25:
    age_group = "young"
elif age < 45:
    age_group = "adult"
elif age < 60:
    age_group = "middle_aged"
else:
    age_group = "senior"

# City Tier
tier_1_cities = ["Mumbai", "Delhi", "Bangalore", "Chennai"]
tier_2_cities = ["Pune", "Nagpur", "Indore"]

if city in tier_1_cities:
    city_tier = 1
elif city in tier_2_cities:
    city_tier = 2
else:
    city_tier = 3

occupation = st.selectbox(
    "Occupation",
    options=[
        'retired',
        'freelancer',
        'student',
        'goverment_job',
        'bussiness_owner',
        'unemployed',
        'private_job'
    ]
)

if st.button("Predict Insurance Premium Category"):

    input_data = pd.DataFrame([{
    'age': age,
    'weight': weight,
    'height': height,
    'income_lpa': income_lpa,
    'smoker': smoker,
    'city': city,
    'occupation': occupation,
    'bmi': bmi,
    'lifestyle_risk': lifestyle_risk,
    'age_group': age_group,
    'city_tier': city_tier
}])

    prediction = model.predict(input_data)

    st.success(
        f"Predicted Insurance Premium Category : **{prediction[0]}**"
    )