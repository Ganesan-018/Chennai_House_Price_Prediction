import streamlit as st
import pandas as pd



from utils.style_loader import load_css

st.set_page_config(
    page_title="Analytics",
    page_icon="📊",
    layout="wide"
)

load_css()

from utils.sidebar import show_sidebar

show_sidebar()

st.set_page_config(
    page_title="Dataset Information",
    page_icon="📋",
    layout="wide"
)

st.title("📋 Chennai House Price Dataset")

st.markdown("""
This page provides information about the dataset used to train the
Machine Learning model for predicting house prices in Chennai.
""")

st.markdown("---")

# =====================================================
# Dataset Overview
# =====================================================

col1, col2, col3 = st.columns(3)

col1.metric("Dataset", "Chennai House Price")
col2.metric("Target Variable", "SALES_PRICE")
col3.metric("ML Algorithm", "XGBoost Regressor")

st.markdown("---")

# =====================================================
# Features Used
# =====================================================

st.header("📊 Features Used in the Model")

feature_df = pd.DataFrame({

    "Feature":[
        "AREA",
        "INT_SQFT",
        "N_BEDROOM",
        "N_BATHROOM",
        "N_ROOM",
        "PARK_FACIL",
        "STREET",
        "MZZONE",
        "QS_BEDROOM",
        "AGE",
        "BUILDTYPE_House",
        "BUILDTYPE_Others"
    ],

    "Description":[
        "Residential Area",
        "Built-up Area (Sq.ft)",
        "Number of Bedrooms",
        "Number of Bathrooms",
        "Total Rooms",
        "Parking Facility",
        "Street Type",
        "Municipal Zone",
        "Bedroom Quality Score",
        "Building Age",
        "House Indicator",
        "Others Indicator"
    ]

})

st.dataframe(feature_df, use_container_width=True)

st.markdown("---")

# =====================================================
# Target Variable
# =====================================================

st.header("🎯 Target Variable")

st.success("""
The target variable used for training the model is:

### SALES_PRICE

This represents the selling price of a residential property in Chennai.
""")

st.markdown("---")

# =====================================================
# Data Preprocessing
# =====================================================

st.header("🧹 Data Preprocessing")

st.info("""
The following preprocessing steps were carried out before training:

✅ Missing Value Treatment

✅ Duplicate Removal

✅ Feature Engineering

✅ Created AGE feature

✅ Label Encoding

✅ One-Hot Encoding

✅ Outlier Treatment

✅ Feature Selection

✅ Train-Test Split
""")

st.markdown("---")

# =====================================================
# ML Pipeline
# =====================================================

st.header("🤖 Machine Learning Pipeline")

st.code("""

Raw Dataset
      │
      ▼
Data Cleaning
      │
      ▼
Feature Engineering
      │
      ▼
Encoding
      │
      ▼
Train-Test Split
      │
      ▼
Model Training
      │
      ▼
XGBoost Regressor
      │
      ▼
House Price Prediction

""")

st.markdown("---")

# =====================================================
# Technologies Used
# =====================================================

st.header("🛠 Technologies Used")

tech = pd.DataFrame({

    "Technology":[
        "Python",
        "Pandas",
        "NumPy",
        "Scikit-Learn",
        "XGBoost",
        "Streamlit",
        "Plotly"
    ],

    "Purpose":[
        "Programming",
        "Data Analysis",
        "Numerical Computing",
        "Machine Learning",
        "Regression Model",
        "Web Application",
        "Visualization"
    ]

})

st.table(tech)

st.markdown("---")

st.success("""
This application predicts Chennai house prices using a trained
XGBoost Regression model after comprehensive preprocessing
and feature engineering.
""")