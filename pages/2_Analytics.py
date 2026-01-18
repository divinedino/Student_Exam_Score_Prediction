import streamlit as st
import pandas as pd
import joblib


st.set_page_config(page_title="Performance Analytics", layout="centered")

st.markdown("<h1 style='text-align: center;'>📊 Performance Analytics</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #808495;'>Understand the habits behind the grades</p>", unsafe_allow_html=True)

st.divider()

# Load the Model
try:
    model = joblib.load('exam_model.pkl')
except:
    st.error("Model file not found. Ensure 'exam_model.pkl' is in the main folder.")

# Sidebar Controls
st.sidebar.header("⚙️ Simulation Settings")
st.sidebar.write("Adjust these values to see how the trend chart updates.")
attendance = st.sidebar.slider("Class Attendance %", 0, 100, 85)
difficulty = st.sidebar.selectbox("Exam Difficulty", ['Easy', 'Moderate', 'Hard'])

difficulty_map = {'Easy': 0, 'Moderate': 1, 'Hard': 2}

# Simulation Logic
study_levels = [0, 2, 4, 6, 8, 10, 12, 14]
results = []

for h in study_levels:
    test_data = {
        'age': 20, 'study_hours': h, 'class_attendance': attendance,
        'internet_access': 1, 'sleep_hours': 7, 'sleep_quality': 1,
        'facility_rating': 1, 'exam_difficulty': difficulty_map[difficulty],
        'gender_male': 0, 'gender_other': 0, 'course_b.sc': 0, 'course_b.tech': 1, 
        'course_ba': 0, 'course_bba': 0, 'course_bca': 0, 'course_diploma': 0,
        'study_method_group study': 0, 'study_method_mixed': 1, 
        'study_method_online videos': 0, 'study_method_self-study': 0
    }
    
    feature_order = [
        'age', 'study_hours', 'class_attendance', 'internet_access', 
        'sleep_hours', 'sleep_quality', 'facility_rating', 'exam_difficulty',
        'gender_male', 'gender_other', 'course_b.sc', 'course_b.tech', 
        'course_ba', 'course_bba', 'course_bca', 'course_diploma',
        'study_method_group study', 'study_method_mixed', 
        'study_method_online videos', 'study_method_self-study'
    ]
    
    df = pd.DataFrame([test_data])[feature_order]
    pred = model.predict(df)
    results.append(max(0, min(100, float(pred[0]))))

# Data Preparation 
chart_df = pd.DataFrame({
    'Study Hours': study_levels, 
    'Predicted Score': results
})
chart_df = chart_df.sort_values('Study Hours').set_index('Study Hours')


st.markdown("<h3 style='text-align: center;'>📈 Predicted Score vs. Study Time</h3>", unsafe_allow_html=True)
st.markdown(f"<p style='text-align: center; color: #808495;'>Showing performance growth at <b>{attendance}%</b> attendance.</p>", unsafe_allow_html=True)


st.bar_chart(chart_df, color="#3498db", x_label="Study Hours (h)", y_label="Predicted Score (%)")

with st.expander("💡 What does this chart tell me?"):
    st.write("""
        This chart shows how the AI model weights **Study Hours**. 
        If the bars increase steeply, it means the model believes 
        study time is a high-impact factor for your specific course.
    """)

st.divider()

# Navigation Home 
cl, cm, cr = st.columns([1, 1, 1])
with cm:
    if st.button("🏠 Return to Home", use_container_width=True):
        try:
            st.switch_page("Home.py")
        except:
            st.error("File 'Home.py' not found. Please rename your main file.")


st.markdown("<p style='text-align: center; color: #808495; font-size: 0.8em;'>Developed for Students & Educators</p>", unsafe_allow_html=True)