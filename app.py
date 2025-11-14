import streamlit as st

# --------------------------------------
# 🎀 Page Setup
# --------------------------------------
st.set_page_config(page_title="Health Risk Prediction App 💖", page_icon="💖", layout="centered")

# --------------------------------------
# 🌸 Custom CSS Styling
# --------------------------------------
st.markdown("""
    <style>
    body {
        background-color: #fff0f5;
        color: #4a4a4a;
        font-family: 'Segoe UI', sans-serif;
    }
    .main-title {
        text-align: center;
        color: #ff4b6e;
        font-size: 38px;
        font-weight: 800;
        margin-bottom: -10px;
    }
    .sub-title {
        text-align: center;
        color: #ff85a2;
        font-size: 18px;
        margin-bottom: 30px;
    }
    .stButton>button {
        background-color: #ff85a2;
        color: white;
        border-radius: 10px;
        font-size: 18px;
        height: 3em;
        width: 100%;
        border: none;
    }
    .stButton>button:hover {
        background-color: #ff4b6e;
        color: white;
    }
    .stProgress > div > div > div > div {
        background-color: #ff4b6e;
    }
    </style>
""", unsafe_allow_html=True)

# --------------------------------------
# 🌼 Title & Subtitle
# --------------------------------------
st.markdown("<h1 class='main-title'>💖 Health Risk Prediction App</h1>", unsafe_allow_html=True)
st.markdown("<p class='sub-title'>Check your health condition and get lifestyle tips 🌿</p>", unsafe_allow_html=True)

# --------------------------------------
# 🩺 Input Section
# --------------------------------------
st.header("👩‍⚕️ Enter Your Details")

col1, col2 = st.columns(2)

with col1:
    age = st.slider("Age", 10, 100, 25)
    bmi = st.number_input("BMI (Body Mass Index)", 10.0, 50.0, 22.5)
    bp = st.number_input("Blood Pressure (mmHg)", 80, 200, 120)
    cholesterol = st.selectbox("Cholesterol Level", ["Normal", "Borderline", "High"])
    
with col2:
    smoke = st.selectbox("Do you smoke?", ["No", "Yes"])
    exercise = st.selectbox("Do you exercise regularly?", ["Yes", "No"])
    diabetic = st.selectbox("Do you have diabetes?", ["No", "Yes"])

# --------------------------------------
# 💡 Simple Rule-Based Logic
# --------------------------------------
risk_score = 0

if age > 50: risk_score += 1
if bmi > 30: risk_score += 1
if bp > 140: risk_score += 1
if cholesterol == "High": risk_score += 1
if smoke == "Yes": risk_score += 1
if exercise == "No": risk_score += 1
if diabetic == "Yes": risk_score += 1

if risk_score <= 2:
    risk_level = "Low Risk 💚"
    advice = "You're doing great! Keep maintaining a healthy lifestyle and stay active. 🌸"
elif risk_score <= 4:
    risk_level = "Moderate Risk 💛"
    advice = "Be careful! Try to improve your habits — eat healthy, exercise, and get regular checkups. 🌿"
else:
    risk_level = "High Risk ❤️‍🔥"
    advice = "Please consult a doctor soon and follow a proper diet & exercise plan. Take care of yourself. 💗"

# --------------------------------------
# 🎯 Result Display
# --------------------------------------
if st.button("💡 Check My Health Risk"):
    st.subheader(f"Your Health Risk Level: {risk_level}")
    st.write(advice)
    st.progress(min(risk_score / 7, 1.0))

# --------------------------------------
# 🌷 Footer
# --------------------------------------
st.markdown("---")
st.markdown("<p style='text-align:center; color:#ff85a2;'>Made with 💖 by Lakshmi</p>", unsafe_allow_html=True)
