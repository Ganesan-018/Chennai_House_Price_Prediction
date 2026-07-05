import streamlit as st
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
    page_title="Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Chennai Housing Analytics Dashboard")

# Load Dataset
@st.cache_data
def load_data():
    return pd.read_csv("cleaned_house_data.csv")

df = load_data()

st.success("Dataset Loaded Successfully")

st.markdown("---")

st.subheader("Dataset Overview")

col1,col2,col3,col4=st.columns(4)

col1.metric(
    "Total Houses",
    len(df)
)

col2.metric(
    "Features",
    len(df.columns)
)

col3.metric(
    "Average Price",
    f"₹ {df['SALES_PRICE'].mean():,.0f}"
)

col4.metric(
    "Maximum Price",
    f"₹ {df['SALES_PRICE'].max():,.0f}"
)

st.markdown("---")

st.subheader("📍 Average Price by Area")

area = (

    df.groupby("AREA")["SALES_PRICE"]

    .mean()

    .sort_values(ascending=False)

)

fig = px.bar(

    area,

    x=area.index,

    y=area.values,

    labels={

        "x":"Area",

        "y":"Average Price"

    },

    color=area.values

)

st.plotly_chart(fig,use_container_width=True)

st.markdown("---")

st.subheader("🛣 Street Type Distribution")

street = df["STREET"].value_counts()

fig = px.pie(

    names=street.index,

    values=street.values,

    hole=.45

)

st.plotly_chart(fig,use_container_width=True)

st.markdown("---")

st.subheader("🚗 Parking Facility")

park = df["PARK_FACIL"].value_counts()

fig = px.bar(

    x=park.index,

    y=park.values,

    color=park.values

)

st.plotly_chart(fig,use_container_width=True)

st.markdown("---")

st.subheader("🛏 Bedroom Distribution")

fig = px.histogram(

    df,

    x="N_BEDROOM",

    nbins=6,

    color="N_BEDROOM"

)

st.plotly_chart(fig,use_container_width=True)

st.markdown("---")

st.subheader("📐 Price vs Built-up Area")

fig = px.scatter(

    df,

    x="INT_SQFT",

    y="SALES_PRICE",

    color="N_BEDROOM",

    size="N_ROOM",

    hover_data=["AREA"]

)

st.plotly_chart(fig,use_container_width=True)

st.markdown("---")

st.subheader("🏙 Zone-wise Average Price")

zone = (

    df.groupby("MZZONE")["SALES_PRICE"]

    .mean()

)

fig = px.bar(

    x=zone.index,

    y=zone.values,

    color=zone.values

)

st.plotly_chart(fig,use_container_width=True)

st.markdown("---")

st.subheader("📋 Dataset Preview")

st.dataframe(df.head(20),use_container_width=True)

csv=df.to_csv(index=False).encode()

st.download_button(

    "📥 Download Dataset",

    csv,

    "cleaned_house_data.csv",

    "text/csv"

)

st.markdown("---")

st.success("Analytics Dashboard Completed Successfully")