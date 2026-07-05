# ==========================================================
# Chennai House Price Prediction
# Home Page
# Developed by Ganesan M
# ==========================================================

import streamlit as st
import os

# ----------------------------------------------------------
# Page Configuration
# ----------------------------------------------------------

st.set_page_config(
    page_title="Chennai House Price Prediction",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------------------------------------
# Load Custom CSS
# ----------------------------------------------------------

def load_css():
    if os.path.exists("style.css"):
        with open("style.css") as f:
            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True
            )

load_css()

# ----------------------------------------------------------
# Sidebar
# ----------------------------------------------------------

if os.path.exists("assets/logo.png"):
    st.sidebar.image("assets/logo.png", width=130)

st.sidebar.title("🏠 Chennai House Price Prediction")

st.sidebar.markdown("---")

st.sidebar.success("✅ Machine Learning Project")

st.sidebar.markdown("### 📌 Project Details")

st.sidebar.write("""
**Project Name**

Chennai House Price Prediction

**Machine Learning Model**

XGBoost Regressor

**Prediction Type**

House Selling Price

**Deployment**

Streamlit
""")

st.sidebar.markdown("---")

st.sidebar.markdown("### 🛠 Tech Stack")

st.sidebar.write("""
- Python
- Pandas
- NumPy
- Scikit-Learn
- XGBoost
- Streamlit
- Plotly
""")

st.sidebar.markdown("---")

st.sidebar.info(
"""
👈 Use the navigation menu above to explore:

🏠 Home

🔮 Predict

📊 Analytics

📈 Feature Importance

🤖 Model Performance

📂 Dataset

ℹ️ About
"""
)

st.sidebar.markdown("---")

st.sidebar.caption("Developed by Ganesan M")

# ----------------------------------------------------------
# Banner
# ----------------------------------------------------------

if os.path.exists("assets/banner.jpg"):
    st.image(
        "assets/banner.jpg",
        use_container_width=True
    )
else:
    st.warning(
        "Banner image not found.\n\n"
        "Place banner.jpg inside the assets folder."
    )


# ==========================================================
# Hero Section
# ==========================================================

st.markdown("""
<div style="background: linear-gradient(90deg,#1565C0,#42A5F5);
padding:40px;
border-radius:18px;
color:white;
text-align:center;
">

<h1 style="font-size:46px;">
🏠 Chennai House Price Prediction
</h1>

<h4>
Machine Learning Powered Real Estate Price Estimation
</h4>

<p style="font-size:18px;">

Predict the estimated selling price of residential properties
in Chennai using a Machine Learning model trained on real-world
housing data.

</p>

</div>
""", unsafe_allow_html=True)

st.write("")
st.write("")

# ==========================================================
# About Project
# ==========================================================

left, right = st.columns([2,1])

with left:

    st.markdown("""
### 📖 About the Project

Buying or selling a house involves many factors such as
location, built-up area, property age, number of bedrooms,
parking availability, and neighborhood characteristics.

This project applies **Machine Learning** to estimate the
selling price of residential houses in Chennai based on
important property features.

The application provides users with an easy-to-use interface
to enter property details and instantly receive a predicted
market price using a trained **XGBoost Regression Model**.
""")

with right:

    st.metric(
        "Machine Learning Model",
        "XGBoost"
    )

    st.metric(
        "Prediction Type",
        "Regression"
    )

    st.metric(
        "Target Variable",
        "SALES_PRICE"
    )

st.write("")
st.write("")

# ==========================================================
# Why this Project?
# ==========================================================

st.subheader("🎯 Why This Project?")

c1, c2, c3 = st.columns(3)

with c1:

    st.info("""
### 🏡 Home Buyers

Estimate the market value of a property before purchasing
and compare different residential options.
""")

with c2:

    st.info("""
### 💼 Real Estate Agents

Provide clients with quick and data-driven property
price estimations.
""")

with c3:

    st.info("""
### 📊 Data Enthusiasts

Explore how Machine Learning can solve
real-world price prediction problems.
""")

st.write("")
st.write("")




# ==========================================================
# Project Features
# ==========================================================

st.markdown("---")
st.header("✨ Key Features")

feature1, feature2, feature3 = st.columns(3)

with feature1:

    st.success("""
### 🤖 Machine Learning

✔ XGBoost Regression

✔ Feature Engineering

✔ High Prediction Accuracy

✔ Fast Predictions
""")

with feature2:

    st.success("""
### 📊 Data Analytics

✔ Data Cleaning

✔ Exploratory Data Analysis

✔ Feature Importance

✔ Interactive Visualizations
""")

with feature3:

    st.success("""
### 🌐 Web Application

✔ Streamlit Deployment

✔ Responsive UI

✔ Real-time Prediction

✔ Professional Dashboard
""")

st.write("")
st.write("")

# ==========================================================
# Machine Learning Workflow
# ==========================================================

st.markdown("---")
st.header("🔄 Machine Learning Workflow")

st.markdown("""

```text
Raw Dataset
      │
      ▼
Data Cleaning
      │
      ▼
Exploratory Data Analysis
      │
      ▼
Feature Engineering
      │
      ▼
Encoding
(Label Encoding + One-Hot Encoding)
      │
      ▼
Model Training
(XGBoost Regression)
      │
      ▼
Model Evaluation
      │
      ▼
Model Serialization (.pkl)
      │
      ▼
Streamlit Deployment
            
""")

st.write("")
st.write("")

st.markdown("---")
st.header("📊 Project Statistics")

metric1, metric2, metric3, metric4 = st.columns(4)

metric1.metric(
"ML Algorithm",
"XGBoost"
)

metric2.metric(
"Prediction Type",
"Regression"
)

metric3.metric(
"Input Features",
"12"
)

metric4.metric(
"Target",
"SALES_PRICE"
)

st.write("")
st.write("")



st.markdown("---")
st.header("🛠 Technology Stack")

tech1, tech2, tech3, tech4 = st.columns(4)

with tech1:
    st.info("""

    🐍 Python

    Core Programming Language
    """)

with tech2:
    st.info("""

    📊 Pandas

    Data Cleaning & Analysis
    """)

with tech3:
    st.info("""

    🤖 XGBoost

    Regression Model
    """)

with tech4:
    st.info("""

    🌐 Streamlit

    Web Deployment
    """)

st.write("")
st.write("")


# ==========================================================
# Dataset Information
# ==========================================================

st.markdown("---")
st.header("📂 Dataset Overview")

left, right = st.columns([2,1])

with left:

    st.markdown("""

### Chennai House Price Dataset

This project uses the **Chennai House Price Dataset**
to estimate the selling price of residential properties.

The dataset contains information about:

- 📍 Area
- 📐 Built-up Area
- 🛏 Number of Bedrooms
- 🚿 Number of Bathrooms
- 🏠 Number of Rooms
- 🚗 Parking Facility
- 🛣 Street Type
- 🏙 Municipal Zone
- ⭐ Bedroom Quality Score
- 🏗 Building Age
- 🏡 Build Type

The target variable is:

### 💰 SALES_PRICE

The dataset was carefully cleaned and transformed before
training the Machine Learning model.

""")

with right:

    st.metric(
        "Prediction Target",
        "SALES_PRICE"
    )

    st.metric(
        "Input Features",
        "12"
    )

    st.metric(
        "Output",
        "House Price"
    )

st.write("")
st.write("")

# ==========================================================
# Model Highlights
# ==========================================================

st.markdown("---")
st.header("🤖 Model Highlights")

c1, c2, c3 = st.columns(3)

with c1:

    st.success("""
### ⚡ Fast Prediction

The trained XGBoost model predicts
house prices within a fraction of
a second.
""")

with c2:

    st.success("""
### 🎯 High Performance

Feature engineering and proper
data preprocessing helped improve
prediction quality.
""")

with c3:

    st.success("""
### 📈 Real-world Application

Suitable for educational,
portfolio and real-estate
analytics demonstrations.
""")

st.write("")
st.write("")

# ==========================================================
# Why XGBoost?
# ==========================================================

st.markdown("---")
st.header("🚀 Why XGBoost?")

st.info("""

XGBoost is one of the most powerful Machine Learning
algorithms for regression problems.

### Advantages

✅ Handles non-linear relationships

✅ High prediction accuracy

✅ Fast training

✅ Prevents overfitting

✅ Excellent performance on tabular datasets

✅ Widely used in industry and Kaggle competitions

""")

st.write("")
st.write("")

# ==========================================================
# Navigation Guide
# ==========================================================

st.markdown("---")
st.header("🧭 Explore the Application")

col1, col2 = st.columns(2)

with col1:

    st.info("""
### 🔮 Predict

Estimate house prices by entering
property details.
""")

    st.info("""
### 📊 Analytics

Explore charts and insights from
the cleaned dataset.
""")

    st.info("""
### 📈 Feature Importance

Understand which features have the
greatest influence on predictions.
""")

with col2:

    st.info("""
### 🤖 Model Performance

View evaluation metrics and
overall model performance.
""")

    st.info("""
### 📂 Dataset

Explore dataset information and
feature descriptions.
""")

    st.info("""
### ℹ About

Learn more about the project,
developer and technologies used.
""")

st.write("")
st.write("")

# ==========================================================
# Call To Action
# ==========================================================

st.markdown("---")

st.markdown("""
<div style="background:linear-gradient(90deg,#1565C0,#42A5F5);
padding:30px;
border-radius:15px;
color:white;
text-align:center;">

<h2>🚀 Ready to Predict a House Price?</h2>

<p style="font-size:18px;">

Navigate to the <b>🔮 Predict</b> page using the sidebar
and estimate the selling price of a residential property
in Chennai in just a few seconds.

</p>

</div>
""", unsafe_allow_html=True)

st.write("")
st.write("")

# ==========================================================
# Developer Section
# ==========================================================

st.markdown("---")
st.header("👨‍💻 Developer")

left, right = st.columns([1,3])

# with left:

#     if os.path.exists("assets/profile.jpg"):
#         st.image(
#             "assets/profile.jpg",
#             width=180
#         )
#     else:
#         st.info("📷 Add your profile photo as assets/profile.jpg")

#with right:

st.markdown("""
### Ganesan M

Aspiring **Data Scientist** and **Machine Learning Engineer**
with a strong interest in solving real-world problems using
Artificial Intelligence and Data Science.

### Skills

- Python
- Machine Learning
- Data Analysis
- XGBoost
- Scikit-Learn
- Streamlit
- SQL
- Power BI

This project demonstrates an end-to-end Machine Learning
workflow including data preprocessing, feature engineering,
model training, evaluation and deployment using Streamlit.
""")

st.write("")
st.write("")

# ==========================================================
# Project Achievements
# ==========================================================

st.markdown("---")
st.header("🏆 Project Highlights")

c1, c2, c3 = st.columns(3)

with c1:

    st.success("""
### 📊 Data Processing

✔ Data Cleaning

✔ Missing Value Handling

✔ Feature Engineering

✔ Encoding
""")

with c2:

    st.success("""
### 🤖 Machine Learning

✔ XGBoost Regression

✔ Model Evaluation

✔ Prediction Pipeline

✔ Model Serialization
""")

with c3:

    st.success("""
### 🌐 Deployment

✔ Streamlit Web App

✔ Interactive Dashboard

✔ Responsive UI

✔ Real-time Prediction
""")

st.write("")
st.write("")

# ==========================================================
# Contact Section
# ==========================================================

st.markdown("---")
st.header("📬 Connect")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("""
### 💻 GitHub

https://github.com/Ganesan-018
""")

with col2:
    st.info("""
### 🔗 LinkedIn

https://www.linkedin.com/in/ganesan-m-236a94350
""")

with col3:
    st.info("""
### 📧 Email

ganesan.mit.ec@gmail.com
""")

st.write("")
st.write("")

# ==========================================================
# Navigation Reminder
# ==========================================================

st.markdown("---")

st.success("""
### 🚀 Ready to Explore?

Use the **left sidebar** to navigate through the application:

🏠 Home

🔮 Predict

📊 Analytics

📈 Feature Importance

🤖 Model Performance

📂 Dataset

ℹ️ About

Start by visiting the **Predict** page to estimate house prices.
""")

# ==========================================================
# Footer
# ==========================================================

st.write("")
st.write("")

st.markdown("---")

st.markdown(
"""
<div style="text-align:center; padding:20px; color:gray;">

<h3>🏠 Chennai House Price Prediction</h3>

<p>
Machine Learning Project using <b>XGBoost Regressor</b>
</p>

<p>
Developed with ❤️ using
Python • Streamlit • XGBoost • Scikit-Learn • Plotly
</p>

<p>
© 2026 Ganesan M. All Rights Reserved.
</p>

</div>
""",
unsafe_allow_html=True
)