import joblib
import streamlit as st

ourAi = joblib.load("./models/house_Price_Ai.pkl")

st.title("House Price Prediction")

sqft_living = st.number_input("Enter the sqft_living")
sqft_lot = st.number_input("Enter the sqft_lot")
condition = st.number_input("Enter the condition")

data = [[sqft_living,sqft_lot,condition]]

if st.button("Predict"):
    result = ourAi.Predict(data)
    st.success(result[0])