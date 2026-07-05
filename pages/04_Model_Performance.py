import streamlit as st
import joblib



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
    page_title="Model Performance",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Model Performance")

st.write("""
This page displays the evaluation metrics of the trained
XGBoost Regression model.
""")

metrics = joblib.load("metrics.pkl")

st.markdown("---")

c1, c2, c3, c4 = st.columns(4)

c1.metric("R² Score", f"{metrics['R2 Score']:.4f}")
c2.metric("MAE", f"{metrics['MAE']:,.2f}")
c3.metric("MSE", f"{metrics['MSE']:,.2f}")
c4.metric("RMSE", f"{metrics['RMSE']:,.2f}")

st.markdown("---")

st.subheader("📘 Metric Explanation")

st.info("""
### R² Score
Indicates how well the model explains the variation in house prices.
A value closer to **1.0** means better performance.

### MAE (Mean Absolute Error)
Represents the average prediction error in rupees.

### MSE (Mean Squared Error)
Squares each error before averaging, giving more weight to larger errors.

### RMSE (Root Mean Squared Error)
The square root of MSE. It is easier to interpret because it has the same unit as the target variable (house price).
""")


st.markdown("---")

if metrics["R2 Score"] >= 0.95:
    st.success("✅ Excellent model performance with very high predictive accuracy.")
elif metrics["R2 Score"] >= 0.90:
    st.success("✅ Very good model performance.")
else:
    st.warning("⚠️ The model has room for improvement.")