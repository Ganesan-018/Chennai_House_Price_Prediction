# ============================================
# Chennai House Price Prediction
# Predict Page
# ============================================

import streamlit as st
import pandas as pd
import joblib
import datetime

# ============================================
# Page Configuration
# ============================================

st.set_page_config(
    page_title="Predict House Price",
    page_icon="🏠",
    layout="wide"
)


from utils.sidebar import show_sidebar

show_sidebar()


# ============================================
# Load Model Files
# ============================================

@st.cache_resource
def load_files():

    model = joblib.load("house_price_model.pkl")
    encoding = joblib.load("encoding.pkl")
    features = joblib.load("features.pkl")

    return model, encoding, features


model, encoding, features = load_files()

# ============================================
# Load CSS
# ============================================

def load_css():
    try:
        with open("style.css") as f:
            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True
            )
    except:
        pass


load_css()

# ============================================
# Sidebar
# ============================================

st.sidebar.title("🏠 Chennai House Price Prediction")

st.sidebar.markdown("---")

st.sidebar.success("✅ Model Loaded Successfully")

st.sidebar.write("### 📌 Project Information")

st.sidebar.info("""
This application predicts the selling price of
residential houses in Chennai using a trained
Machine Learning model.

**Model Used**

• XGBoost Regressor

**Target Variable**

• SALES_PRICE

**Deployment**

• Streamlit
""")

st.sidebar.markdown("---")

st.sidebar.write("### 🛠 Technologies")

st.sidebar.write("""
- Python
- Pandas
- NumPy
- XGBoost
- Scikit-Learn
- Streamlit
""")

st.sidebar.markdown("---")

st.sidebar.caption("Developed by Ganesan M")

# ============================================
# Hero Section
# ============================================

st.markdown("""
<div class="hero">

<h1>🏠 Chennai House Price Prediction</h1>

<p>

Estimate the selling price of residential properties
in Chennai using an XGBoost Machine Learning model.

Enter the property details below and click
<b>Predict House Price</b> to get an estimated
selling price.

</p>

</div>
""", unsafe_allow_html=True)

st.write("")

# ============================================
# About Project
# ============================================

col1, col2 = st.columns([2,1])

with col1:

    st.markdown("""
<div class="card">

## 📖 About this Project

This application predicts the selling price of
houses in Chennai using Machine Learning.

The complete pipeline includes:

✔ Data Cleaning

✔ Exploratory Data Analysis (EDA)

✔ Feature Engineering

✔ Label Encoding

✔ One-Hot Encoding

✔ XGBoost Regression

✔ Streamlit Deployment

</div>
""", unsafe_allow_html=True)

with col2:

    st.metric(
        "Model",
        "XGBoost"
    )

    st.metric(
        "Features",
        len(features)
    )

    st.metric(
        "Target",
        "SALES_PRICE"
    )

st.write("")
st.write("")

# ============================================
# Input Section
# ============================================

st.header("📝 Enter Property Details")

st.write(
    "Provide the property information below to estimate the house price."
)

st.write("")

# ============================================
# Property Input Form
# ============================================

current_year = datetime.datetime.now().year

col1, col2 = st.columns(2)

# ============================================
# Left Column
# ============================================

with col1:

    area = st.selectbox(
        "📍 Area",
        sorted(list(encoding["AREA"].keys()))
    )

    int_sqft = st.number_input(
        "📐 Built-up Area (Sq.ft)",
        min_value=300,
        max_value=10000,
        value=1200,
        step=50
    )

    n_bedroom = st.selectbox(
        "🛏 Number of Bedrooms",
        [1, 2, 3, 4, 5]
    )

    n_bathroom = st.selectbox(
        "🚿 Number of Bathrooms",
        [1, 2, 3, 4]
    )

    n_room = st.selectbox(
        "🏠 Total Number of Rooms",
        [2, 3, 4, 5, 6, 7]
    )

    park = st.radio(
        "🚗 Parking Facility",
        ["Yes", "No"],
        horizontal=True
    )

# ============================================
# Right Column
# ============================================

with col2:

    street = st.selectbox(
        "🛣 Street Type",
        sorted(list(encoding["STREET"].keys()))
    )

    zone = st.selectbox(
        "🏙 Municipal Zone",
        sorted(list(encoding["MZZONE"].keys()))
    )

    qs_bedroom = st.slider(
        "⭐ Bedroom Quality Score",
        min_value=0.0,
        max_value=5.0,
        value=3.5,
        step=0.1
    )

    year_built = st.number_input(
        "🏗 Year Built",
        min_value=1960,
        max_value=current_year,
        value=2015
    )

    build_type = st.selectbox(
        "🏡 Build Type",
        ["Apartment", "House", "Others"]
    )

st.write("")

# ============================================
# Property Preview
# ============================================

st.subheader("📋 Property Preview")

preview1, preview2, preview3 = st.columns(3)

with preview1:

    st.metric("Area", area)

    st.metric("Built-up Area", f"{int_sqft} Sq.ft")

    st.metric("Bedrooms", n_bedroom)

with preview2:

    st.metric("Bathrooms", n_bathroom)

    st.metric("Rooms", n_room)

    st.metric("Parking", park)

with preview3:

    st.metric("Street", street)

    st.metric("Zone", zone)

    st.metric("Build Type", build_type)

st.write("")

# ============================================
# Feature Engineering
# ============================================

# Calculate property age
age = current_year - year_built

# Label Encoding
area_encoded = encoding["AREA"][area]
street_encoded = encoding["STREET"][street]
park_encoded = encoding["PARK_FACIL"][park]
zone_encoded = encoding["MZZONE"][zone]

# ============================================
# One-Hot Encoding for Build Type
# ============================================

build_house = 0
build_others = 0

if build_type == "House":
    build_house = 1
elif build_type == "Others":
    build_others = 1
# Apartment is treated as the reference category

st.write("")

# ============================================
# Prediction Button
# ============================================

predict = st.button(
    "💰 Predict House Price",
    use_container_width=True
)

# ============================================
# Prediction Logic
# ============================================

if predict:

    input_data = pd.DataFrame([{

        "AREA": area_encoded,
        "INT_SQFT": int_sqft,
        "N_BEDROOM": n_bedroom,
        "N_BATHROOM": n_bathroom,
        "N_ROOM": n_room,
        "PARK_FACIL": park_encoded,
        "STREET": street_encoded,
        "MZZONE": zone_encoded,
        "QS_BEDROOM": qs_bedroom,
        "AGE": age,
        "BUILDTYPE_House": build_house,
        "BUILDTYPE_Others": build_others

    }])

    # Arrange columns exactly as used during training
    input_data = input_data[features]

    # Predict price
    prediction = model.predict(input_data)[0]

    st.write("")
    st.write("")

    st.markdown(f"""
    <div class="result">

    <h2>🏠 Estimated House Price</h2>

    <h1>₹ {prediction:,.0f}</h1>

    </div>
    """, unsafe_allow_html=True)

    st.success("✅ Prediction completed successfully!")

    # ============================================
    # Prediction Analysis
    # ============================================

    st.write("")
    st.write("")

    col1, col2 = st.columns(2)

    # --------------------------------------------
    # Property Summary
    # --------------------------------------------

    with col1:

        st.subheader("🏡 Property Summary")

        st.info(f"""

    📍 **Area:** {area}

    📐 **Built-up Area:** {int_sqft} Sq.ft

    🛏 **Bedrooms:** {n_bedroom}

    🚿 **Bathrooms:** {n_bathroom}

    🏠 **Total Rooms:** {n_room}

    🚗 **Parking Facility:** {park}

    🛣 **Street Type:** {street}

    🏙 **Municipal Zone:** {zone}

    ⭐ **Bedroom Quality Score:** {qs_bedroom}

    🏗 **Building Age:** {age} Years

    🏡 **Build Type:** {build_type}

    """)

    # --------------------------------------------
    # Prediction Details
    # --------------------------------------------

    with col2:

        st.subheader("📊 Prediction Analysis")

        if prediction < 3000000:
            category = "🟢 Budget House"

        elif prediction < 6000000:
            category = "🟡 Mid-Range House"

        elif prediction < 10000000:
            category = "🟠 Premium House"

        else:
            category = "🔴 Luxury House"

        st.metric(
            "Estimated Price",
            f"₹ {prediction:,.0f}"
        )

        st.metric(
            "Property Category",
            category
        )

        st.metric(
            "Building Age",
            f"{age} Years"
        )

        # ============================================
        # Prediction Note
        # ============================================

        st.write("")

        st.info("""
        ### ℹ️ Prediction Information

        This estimated selling price is generated using a trained
        **XGBoost Regression Model**.

        The prediction is based on:

        - Area
        - Built-up Area
        - Number of Bedrooms
        - Number of Bathrooms
        - Number of Rooms
        - Parking Facility
        - Street Type
        - Municipal Zone
        - Bedroom Quality Score
        - Building Age
        - Build Type

        The actual market value may vary depending on factors such as
        location demand, nearby amenities, legal approvals, market trends,
        and property condition.
        """)

        # ============================================
# Footer
# ============================================

st.write("")
st.markdown("---")

# st.markdown("""
# <div class="footer">

# <h3>🏠 Chennai House Price Prediction</h3>

# Machine Learning Project using
# <b>XGBoost Regressor</b>

# <br><br>

# Developed by <b>Ganesan M</b>

# </div>
# """, unsafe_allow_html=True)