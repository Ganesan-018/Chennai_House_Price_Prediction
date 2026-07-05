import streamlit as st
import joblib
import pandas as pd
import plotly.express as px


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
    page_title="Feature Importance",
    page_icon="⭐",
    layout="wide"
)

st.title("⭐ Feature Importance Analysis")

st.markdown("""
This page explains which features contribute the most to the
predicted house price according to the trained XGBoost model.
""")

st.markdown("---")

# ==========================================
# Load Model
# ==========================================

model = joblib.load("house_price_model.pkl")
features = joblib.load("features.pkl")

# ==========================================
# Feature Importance
# ==========================================

importance = model.feature_importances_

importance_df = pd.DataFrame({

    "Feature": features,

    "Importance": importance

})

importance_df = importance_df.sort_values(
    by="Importance",
    ascending=False
)

st.subheader("📊 Feature Importance Table")

st.dataframe(
    importance_df,
    use_container_width=True
)

st.markdown("---")

st.subheader("📈 Feature Importance Chart")

fig = px.bar(

    importance_df,

    x="Importance",

    y="Feature",

    orientation="h",

    color="Importance",

    text="Importance",

    title="XGBoost Feature Importance"

)

fig.update_layout(

    yaxis={'categoryorder':'total ascending'}

)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.markdown("---")

st.subheader("🥧 Feature Contribution")

fig2 = px.pie(

    importance_df,

    names="Feature",

    values="Importance",

    hole=0.45

)

st.plotly_chart(
    fig2,
    use_container_width=True
)

st.markdown("---")

st.subheader("🏆 Top 5 Most Important Features")

top = importance_df.head(5)

for i, row in top.iterrows():

    st.success(

        f"{row['Feature']}   →   {row['Importance']:.4f}"

    )

    st.markdown("---")

    st.subheader("📖 Understanding Feature Importance")

    st.info("""

    Feature importance measures how much each input variable
    contributes to the prediction made by the XGBoost model.

    Higher importance indicates that the feature has a greater
    influence on the predicted selling price.

    For example:

    • Built-up Area usually has a strong influence.

    • Residential Area significantly impacts price.

    • Building Age affects depreciation.

    • Number of Bedrooms contributes to valuation.

    • Parking availability generally increases property value.

    """)

    st.markdown("---")

    st.subheader("🏅 Feature Ranking")

    importance_df.index = range(1, len(importance_df)+1)

    st.table(importance_df)

    st.markdown("---")

    st.success(
        "Feature Importance generated directly from the trained XGBoost model."
    )