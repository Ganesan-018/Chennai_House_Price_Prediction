import streamlit as st
import os

def show_sidebar():

    if os.path.exists("assets/logo.png"):
        st.sidebar.image(
            "assets/logo.png",
            width=120
        )

    st.sidebar.title("🏠 Chennai House Price Prediction")

    st.sidebar.markdown("---")

    st.sidebar.success("Machine Learning Project")

    st.sidebar.markdown("""
### 📌 Project

• XGBoost Regressor

• Chennai House Price Dataset

• Streamlit Deployment
""")

    st.sidebar.markdown("---")

    st.sidebar.info("""
Navigate

🏠 Home

🔮 Predict

📊 Analytics

📈 Feature Importance

🤖 Model Performance

📂 Dataset

ℹ About
""")

    st.sidebar.markdown("---")

    st.sidebar.caption("Developed by Ganesan M")