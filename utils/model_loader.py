import joblib
import streamlit as st

@st.cache_resource
def load_model():

    model = joblib.load("house_price_model.pkl")

    encoding = joblib.load("encoding.pkl")

    features = joblib.load("features.pkl")

    return model, encoding, features