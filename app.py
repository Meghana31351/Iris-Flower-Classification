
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

# Custom design
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #f3e8ff, #e0f2fe);
}
.main-title {
    text-align: center;
    color: #6b21a8;
    font-size: 42px;
    font-weight: bold;
}
.sub-title {
    text-align: center;
    color: #475569;
    font-size: 18px;
}
.result-box {
    background: white;
    padding: 30px;
    border-radius: 20px;
    text-align: center;
    box-shadow: 0 4px 15px rgba(0,0,0,0.1);
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    '<div class="main-title">🌸 Iris Flower Classification</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Smart Flower Prediction Using Machine Learning</div>',
    unsafe_allow_html=True
)

st.write("")
st.divider()

# Welcome section
st.subheader("Welcome to Iris Flower Prediction!")
st.write(
    "Enter the four flower measurements below to predict "
    "the species of the Iris flower."
)

# Input section
st.subheader("🌿 Flower Measurements")

col1, col2 = st.columns(2)

with col1:
    sepal_length = st.number_input(
        "Sepal Length (cm)", 0.0, 10.0, 5.1, 0.1
    )
    sepal_width = st.number_input(
        "Sepal Width (cm)", 0.0, 10.0, 3.5, 0.1
    )

with col2:
    petal_length = st.number_input(
        "Petal Length (cm)", 0.0, 10.0, 1.4, 0.1
    )
    petal_width = st.number_input(
        "Petal Width (cm)", 0.0, 10.0, 0.2, 0.1
    )

st.write("")

# Prediction
if st.button("🌸 Predict Flower", use_container_width=True):

    input_data = np.array([[
        sepal_length,
        sepal_width,
        petal_length,
        petal_width
    ]])

    prediction = model.predict(input_data)[0]

    st.divider()
    st.subheader("🔍 Prediction Result")

    st.markdown(
        f"""
        <div class="result-box">
            <h2>Predicted Flower Species</h2>
            <h1 style="color:#7e22ce;">🌺 {prediction}</h1>
            <p>Your flower has been classified successfully!</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(input_data)[0]

        st.subheader("Prediction Confidence")

        for name, probability in zip(model.classes_, probabilities):
            st.write(f"{name}: {probability * 100:.2f}%")
            st.progress(float(probability))

# Footer
st.divider()
st.markdown(
    "<center>Developed using Python | Streamlit | Machine Learning</center>",
    unsafe_allow_html=True
)
