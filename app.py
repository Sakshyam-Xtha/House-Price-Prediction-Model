import streamlit as st
import pandas as pd
import joblib

st.title("House price prediction app.")
st.write("Enter your house details to predict the price.")

model = joblib.load("house_model.pkl")

area = st.number_input("Lot Area", min_value=1000, max_value=100000)
year_built = st.number_input("Year Built", min_value=1800, max_value=2025)
bedroom = st.number_input("Bedroom Count", min_value=1, max_value=10)
bathroom = st.number_input("Bathroom Count", min_value=1, max_value=10)
garage_cars = st.number_input("Garage Cars", min_value=0, max_value=5)

if st.button("Predict Price"):
    input_data = pd.DataFrame([[area, year_built, bedroom, bathroom, garage_cars]],columns=["LotArea", "YearBuilt", "BedroomAbvGr", "FullBath", "GarageCars"])
    prediction = model.predict(input_data)[0]
    st.success(f"Estimated House Price: ${prediction:,.2f}")