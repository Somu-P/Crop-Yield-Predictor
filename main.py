import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.impute import SimpleImputer
import streamlit as st

st.set_page_config(
    page_title="Crop Yield Prediction",
    page_icon="🌾",
    layout="centered"
)

data = pd.read_csv("crop_yield_data.csv")  
columns_to_process = ["Rainfall", "Fertilizer", "Temperature", "Nitrogen", "Phosphorus", "Potassium", "Yield"]
data[columns_to_process] = data[columns_to_process].apply(pd.to_numeric, errors="coerce")

# Handle missing values by imputing with the mean
imputer = SimpleImputer(strategy="mean")
data[columns_to_process] = imputer.fit_transform(data[columns_to_process])
max_values = data.max()
min_values = data.min()

# Model Training
x = data[["Rainfall", "Fertilizer", "Temperature", "Nitrogen", "Phosphorus", "Potassium"]]
y = data["Yield"]
model = LinearRegression()
model.fit(x, y)

st.image(
    "https://satpalda.com/wp-content/uploads/2024/03/crop-yield-prediction-.png",
    use_column_width=True
)
st.title("🌾 Crop Yield Prediction")
st.subheader("Enter the following details")

# Units for columns
units = {
    "Rainfall": "mm",
    "Fertilizer": "kg",
    "Temperature": "°C",
    "Nitrogen": "%",
    "Phosphorus": "%",
    "Potassium": "%",
    "Yield": "tons/ha"
}
max_values_styled = pd.DataFrame({
    "Parameter": max_values.index,
    "Value": [f"{int(value)} {units[col]}" for col, value in max_values.items()]
})
min_values_styled = pd.DataFrame({
    "Parameter": min_values.index,
    "Value": [f"{int(value)} {units[col]}" for col, value in min_values.items()]
})

# Display max and min values 
st.write("### Data Overview")
col1, col2 = st.columns(2)

with col1:
    st.markdown(
        "<h4 style='text-align: center; color: #4CAF50;'>Maximum Values</h4>",
        unsafe_allow_html=True
    )
    st.table(max_values_styled.style.set_properties(**{
        'background-color': '#d4f4dd',
        'color': '#1b6b3b',
        'border': '1px solid #3b923b'
    }))

with col2:
    st.markdown(
        "<h4 style='text-align: center; color: #f44336;'>Minimum Values</h4>",
        unsafe_allow_html=True
    )
    st.table(min_values_styled.style.set_properties(**{
        'background-color': '#fce4e4',
        'color': '#a94442',
        'border': '1px solid #e6b0b0'
    }))

# User Inputs
rainfall = st.number_input("Rainfall (mm)", min_value=0, max_value=1500, step=10)
fertilizer = st.number_input("Fertilizer (kg)", min_value=0, max_value=80, step=1)
temperature = st.number_input("Temperature (°C)", min_value=0, max_value=49, step=1)
nitrogen = st.number_input("Nitrogen (%)", min_value=0, max_value=80, step=1)
phosphorus = st.number_input("Phosphorus (%)", min_value=0, max_value=30, step=1)
potassium = st.number_input("Potassium (%)", min_value=0, max_value=30, step=1)
predict = st.button("Predict Yield")

# Prediction and Visualization
if predict:
    if any(param == 0 for param in [rainfall, fertilizer, temperature, nitrogen, phosphorus, potassium]):
        st.error("Please provide valid input values for all fields.")
    else:
        # Perform prediction
        prediction = model.predict([[rainfall, fertilizer, temperature, nitrogen, phosphorus, potassium]])
        prediction = max(0, prediction[0])  # Ensure prediction is non-negative
        
        st.markdown(f"""
        <div class="prediction-box">
            <h2>Predicted Crop Yield:</h2>
            <h1>{prediction:.2f} tons/ha</h1>
        </div>
        """, unsafe_allow_html=True)

        # Scatter Plot: Rainfall vs Crop Yield
        st.write("### Data Visualization")
        st.subheader("📊 Rainfall vs Crop Yield")
        fig, ax = plt.subplots()
        ax.scatter(data["Rainfall"], data["Yield"], color="#00bfa5", edgecolor="black", label="Data Points", alpha=0.7, s=50)
        ax.set_title("Rainfall vs Crop Yield", fontsize=14, color="#1a237e")
        ax.set_xlabel("Rainfall (mm)", fontsize=12, color="#0d47a1")
        ax.set_ylabel("Yield (tons/ha)", fontsize=12, color="#0d47a1")
        ax.grid(color='gray', linestyle='--', linewidth=0.5, alpha=0.7)
        ax.legend(loc="upper left", fontsize=10)
        st.pyplot(fig)

        # Scatter Plot: Fertilizer vs Crop Yield
        st.subheader("📊 Fertilizer vs Crop Yield")
        fig, ax = plt.subplots()
        ax.scatter(data["Fertilizer"], data["Yield"], color="#ffa000", edgecolor="black", label="Data Points", alpha=0.7, s=50)
        ax.set_title("Fertilizer vs Crop Yield", fontsize=14, color="#1a237e")
        ax.set_xlabel("Fertilizer (kg)", fontsize=12, color="#0d47a1")
        ax.set_ylabel("Yield (tons/ha)", fontsize=12, color="#0d47a1")
        ax.grid(color='gray', linestyle='--', linewidth=0.5, alpha=0.7)
        ax.legend(loc="upper left", fontsize=10)
        st.pyplot(fig)

        # Histogram: Yield Distribution
        st.subheader("📊 Crop Yield Distribution")
        fig, ax = plt.subplots()
        ax.hist(data["Yield"], bins=15, color="#6aad57", edgecolor="black", alpha=0.8)
        ax.set_title("Crop Yield Distribution", fontsize=14, color="#1a237e")
        ax.set_xlabel("Yield (tons/ha)", fontsize=12, color="#0d47a1")
        ax.set_ylabel("Frequency", fontsize=12, color="#0d47a1")
        ax.grid(axis="y", color='gray', linestyle='--', linewidth=0.5, alpha=0.7)
        st.pyplot(fig)

# Styling
st.markdown("""
<style>
/* Background styling */
html, body, [data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #f0ef7a, #e1be7e);
    color: #123275;
}

/* Prediction Box */
.prediction-box {
    background-color: #ffe8b3;
    border-radius: 10px;
    padding: 20px;
    text-align: center;
    color: #123275;
    font-weight: bold;
    margin-top: 20px;
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
}
</style>
""", unsafe_allow_html=True)
