# 🌾 Crop Yield Prediction

This is a **Streamlit web app** that predicts crop yield based on key agricultural factors like rainfall, fertilizer usage, temperature, and soil nutrients (N, P, K).  
It uses a **Linear Regression model** trained on sample crop yield data to give real-time predictions.  

---

## 🚀 Features
- **Interactive Inputs** → Enter rainfall, fertilizer, temperature, and soil nutrient values  
- **Predictions** → Get estimated crop yield (tons/ha) instantly  
- **Data Overview** → Maximum & minimum values of each parameter displayed  
- **Visualizations** →  
  - Rainfall vs Crop Yield (Scatter Plot)  
  - Fertilizer vs Crop Yield (Scatter Plot)  
  - Yield Distribution (Histogram)  

---

## 🛠️ Tech Stack
- **Python**  
- **Pandas, NumPy, Matplotlib**  
- **scikit-learn (Linear Regression, Imputation)**  
- **Streamlit (Web App & UI)**  

---

## 📊 How it Works
1. Uploads and cleans crop yield dataset  
2. Handles missing values using **mean imputation**  
3. Trains a **Linear Regression model** on the data  
4. Takes user input and predicts yield  
5. Displays insights with charts and tables  

---

## ▶️ Run the App Locally
```bash
# Clone the repository
git clone https://github.com/your-username/crop-yield-prediction.git
cd crop-yield-prediction

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
