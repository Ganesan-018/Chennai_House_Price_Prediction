import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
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
    page_title="Market Insights",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Chennai Real Estate Market Insights")

st.markdown("""
This dashboard provides general insights about the Chennai housing market
based on common real estate trends and the features used in the prediction model.
""")

st.markdown("---")

# =====================================
# Market Indicators
# =====================================

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Average Property Value",
    "₹ 68.5 Lakh",
    "+8.5%"
)

col2.metric(
    "Average Price / Sq.ft",
    "₹ 6,250",
    "+5.2%"
)

col3.metric(
    "Demand Index",
    "High",
    "+12%"
)

col4.metric(
    "Investment Score",
    "8.9 / 10"
)

st.markdown("---")

# =====================================
# Area Price Comparison
# =====================================

st.subheader("🏘 Estimated Average Prices by Area")

area_df = pd.DataFrame({

    "Area":[
        "Anna Nagar",
        "Adyar",
        "Velachery",
        "Tambaram",
        "T Nagar",
        "Porur",
        "Chromepet",
        "KK Nagar"
    ],

    "Average Price":[
        120,
        110,
        85,
        65,
        150,
        75,
        60,
        95
    ]

})

fig = px.bar(

    area_df,

    x="Area",

    y="Average Price",

    text="Average Price",

    title="Average Property Price (Lakhs)"

)

st.plotly_chart(fig, use_container_width=True)

# =====================================
# Build Type Distribution
# =====================================

st.subheader("🏠 Build Type Preference")

build_df = pd.DataFrame({

    "Build Type":[
        "Apartment",
        "House",
        "Others"
    ],

    "Percentage":[
        55,
        35,
        10
    ]

})

fig2 = px.pie(

    build_df,

    names="Build Type",

    values="Percentage",

    hole=0.45

)

st.plotly_chart(fig2, use_container_width=True)

# =====================================
# Investment Tips
# =====================================

st.markdown("---")

st.subheader("💡 Investment Suggestions")

st.success("""
✅ Properties with parking facilities generally have higher resale value.
""")

st.success("""
✅ Houses built within the last 10 years are preferred by most buyers.
""")

st.success("""
✅ Prime residential areas usually appreciate faster than suburban areas.
""")

st.success("""
✅ Better bedroom quality contributes positively to property valuation.
""")

st.success("""
✅ Larger built-up areas generally command higher market prices.
""")

# =====================================
# Gauge Chart
# =====================================

st.markdown("---")

st.subheader("📊 Chennai Market Growth Index")

fig3 = go.Figure(go.Indicator(

    mode="gauge+number",

    value=82,

    title={'text':"Market Growth Index"},

    gauge={

        'axis':{'range':[0,100]},

        'bar':{'color':'green'},

        'steps':[

            {'range':[0,40],'color':'red'},

            {'range':[40,70],'color':'orange'},

            {'range':[70,100],'color':'lightgreen'}

        ]

    }

))

st.plotly_chart(fig3, use_container_width=True)

st.markdown("---")

st.info("""
This page presents illustrative market insights for demonstration purposes.
They are intended to complement the machine learning prediction system and
should not be interpreted as live market statistics.
""")