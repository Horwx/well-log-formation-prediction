
import streamlit as st
import pandas as pd
from predict import predict_formation

# Page configuration
st.set_page_config(
    page_title="WellLog AI - Formation Predictor",
    page_icon="🛢️",
    layout="wide"
)

# Application title
st.title("🛢️ WellLog AI")
st.subheader("Geological Formation Prediction from Well Logs")

st.write(
    "Upload your well-log CSV file to predict "
    "geological formations using a trained Random Forest model."
)

st.divider()

# Upload CSV
uploaded_file = st.file_uploader(
    "Upload your well-log CSV file",
    type=["csv"]
)

if uploaded_file is not None:

    data = pd.read_csv(uploaded_file)

    st.success("File uploaded successfully!")

    st.subheader("Uploaded Data")
    st.dataframe(data.head())

    if st.button("Predict Formations"):

        try:
            results = predict_formation(data)

            st.subheader("Prediction Results")
            st.dataframe(results)

            # Download results
            csv = results.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="Download Predictions",
                data=csv,
                file_name="formation_predictions.csv",
                mime="text/csv"
            )

        except Exception as e:
            st.error(f"Prediction error: {e}")

else:
    st.info("Please upload a CSV file to begin.")
