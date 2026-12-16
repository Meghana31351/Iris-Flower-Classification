
import streamlit as st
import numpy as np
import joblib

# Load trained model
model = joblib.load("iris_model.pkl")

# Page settings
st.set_page_config(
    page_title="Iris Flower Prediction",
    page_icon="🌸",
    layout="wide"
)

# Heading
st.title("🌸 Iris Flower Classification")
st.subheader("Smart Flower Prediction Using Machine Learning")

st.write("Enter the flower measurements below.")

st.divider()

# Input fields
st.header("🌿 Flower Measurements")

col1, col2 = st.columns(2)

with col1:
    sepal_length = st.number_input(
        "Sepal Length (cm)", min_value=0.0,
        max_value=10.0, value=5.1, step=0.1
    )

    sepal_width = st.number_input(
        "Sepal Width (cm)", min_value=0.0,
        max_value=10.0, value=3.5, step=0.1
    )

with col2:
    petal_length = st.number_input(
        "Petal Length (cm)", min_value=0.0,
        max_value=10.0, value=1.4, step=0.1
    )

    petal_width = st.number_input(
        "Petal Width (cm)", min_value=0.0,
        max_value=10.0, value=0.2, step=0.1
    )

st.divider()

# Prediction button
if st.button("🌸 Predict Flower", use_container_width=True):

    input_data = np.array([[
        sepal_length,
        sepal_width,
        petal_length,
        petal_width
    ]])

    prediction = model.predict(input_data)[0]

    st.success(f"Predicted Flower Species: {prediction}")

    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(input_data)[0]

        st.subheader("Prediction Confidence")

        for name, probability in zip(model.classes_, probabilities):
            st.write(f"{name}: {probability * 100:.2f}%")
            st.progress(float(probability))

st.divider()

st.caption("Developed using Python, Streamlit and Machine Learning")
