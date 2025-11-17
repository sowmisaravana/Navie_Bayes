import streamlit as st
import pandas as pd
import numpy as np
from joblib import load

# Load model (pipeline contains preprocessing + model)
model = load("mushroom_model.joblib")

st.set_page_config(page_title="Mushroom Classification AI", layout="centered")

# Title
st.title("🍄 Mushroom Classification AI")
st.write("Predict whether a mushroom is **Edible or Poisonous** using Machine Learning.")

# Sidebar
with st.sidebar:
    st.header("📘 About")
    st.write("""
    This AI model classifies mushrooms as:
    - **Edible (E)**
    - **Poisonous (P)**  

    Model: **Random Forest Classifier**  
    Preprocessing: **OneHotEncoding inside Pipeline**  
    """)
    st.write("Dataset: *Mushroom Classification Dataset*")

# Load dataset for feature names
df = pd.read_csv("mushroom_classification.csv")
feature_cols = df.drop("class", axis=1).columns

st.subheader("🧾 Enter Mushroom Features")

# User inputs
user_inputs = {}
for col in feature_cols:
    unique_vals = sorted(df[col].unique())
    user_inputs[col] = st.selectbox(f"{col}", unique_vals)

# Predict button
if st.button("🔮 Predict Mushroom Type"):
    input_df = pd.DataFrame([user_inputs])

    # Directly predict using pipeline (includes preprocessing)
    pred = model.predict(input_df)[0]

    # Result
    if pred == "e":
        st.success("✅ **Edible Mushroom**")
    else:
        st.error("❌ **Poisonous Mushroom**")

    # Explanation
    st.subheader("🤖 AI Explanation")
    st.write("""
    This prediction is based on:
    - Cap shape, surface, color  
    - Odor  
    - Gill size and color  
    - Stalk characteristics  
    - Habitat & population  

    The AI compares your input with patterns learned from thousands of mushrooms.
    """)

# Footer
st.markdown("---")
st.caption("Developed with ❤️ using Streamlit & Machine Learning")
