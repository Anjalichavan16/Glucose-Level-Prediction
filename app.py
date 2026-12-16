
import streamlit as st
import pandas as pd
import requests

# Page Configuration
st.set_page_config(
    page_title="Glucose Prediction",
    layout="wide"
)

# Render FastAPI URL
API_URL = "https://glucose-level-prediction.onrender.com"

# Custom CSS
st.markdown("""
<style>

.stApp {
    background-color: #F4F6F9;
    color: #1E293B;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

[data-testid="stSidebar"] {
    background-color: #172B4D;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

h1, h2, h3 {
    color: #172B4D !important;
    font-weight: 600;
}

p, label {
    color: #475569;
}

[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    padding: 20px;
    border-radius: 8px;
}

[data-testid="stMetricValue"] {
    color: #2563EB;
}

.stButton > button {
    background-color: #2563EB;
    color: white;
    border: none;
    border-radius: 6px;
    padding: 10px 24px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #1D4ED8;
    color: white;
}

.stNumberInput input {
    background-color: white;
    border-radius: 6px;
}

[data-testid="stDataFrame"] {
    border: 1px solid #E2E8F0;
    border-radius: 8px;
}

hr {
    border-color: #E2E8F0;
}

</style>
""", unsafe_allow_html=True)


# Dataset
df = pd.DataFrame({
    "Exercise Hours": [0.5, 1.0, 1.5, 2.0, 2.5, 3.0],
    "Glucose Level": [190, 180, 172, 165, 158, 150]
})


# Sidebar
st.sidebar.title("Glucose Prediction")
st.sidebar.caption("LINEAR REGRESSION")
st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Dataset", "Prediction"]
)


# Dashboard
if page == "Dashboard":

    st.title("Dashboard")
    st.caption("Overview of the prediction dataset")

    st.divider()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Records", len(df))
    col2.metric("Minimum Value", df["Glucose Level"].min())
    col3.metric("Maximum Value", df["Glucose Level"].max())

    st.write("")

    left, right = st.columns(2)

    with left:
        st.subheader("Exercise vs Glucose Level")

        st.line_chart(
            df.set_index("Exercise Hours")["Glucose Level"]
        )

    with right:
        st.subheader("Glucose Level Distribution")

        st.bar_chart(
            df.set_index("Exercise Hours")["Glucose Level"]
        )

    st.divider()

    st.subheader("Dataset Preview")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )


# Dataset
elif page == "Dataset":

    st.title("Dataset")
    st.caption("Dataset used for model training")

    st.divider()

    col1, col2 = st.columns(2)

    col1.metric("Total Rows", df.shape[0])
    col2.metric("Total Columns", df.shape[1])

    st.write("")

    st.subheader("Complete Dataset")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Statistical Summary")

    st.dataframe(
        df.describe(),
        use_container_width=True
    )


# Prediction
elif page == "Prediction":

    st.title("Glucose Level Prediction")
    st.caption("Linear Regression Model")

    st.divider()

    st.subheader("Enter Input")

    hours = st.number_input(
        "Exercise Hours",
        min_value=0.5,
        max_value=3.0,
        value=1.0,
        step=0.5
    )

    if st.button("Predict"):

        try:
            response = requests.get(
                f"{API_URL}/predict",
                params={"hours": hours},
                timeout=30
            )

            if response.status_code == 200:

                result = response.json()

                st.divider()

                st.success("Prediction Successful")

                st.metric(
                    "Predicted Glucose Level (Dataset Value)",
                    result["predicted_glucose"]
                )

            else:
                st.error(
                    f"Prediction Failed. Status Code: {response.status_code}"
                )

        except requests.exceptions.ConnectionError:
            st.error("Unable to connect to FastAPI server.")

        except requests.exceptions.Timeout:
            st.error("API request timed out. Please try again.")

        except requests.exceptions.RequestException as e:
            st.error(f"Unable to connect to API: {e}")

    st.caption(
        "Educational sample model. Not intended for medical diagnosis."
    )
