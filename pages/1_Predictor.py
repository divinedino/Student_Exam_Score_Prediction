import streamlit as st
import pandas as pd
import joblib


st.set_page_config(page_title="Score Predictor", layout="wide")

# Load the model 
try:
    model = joblib.load('exam_model.pkl')
except:
    st.error("Error: Model file not found. Ensure 'exam_model.pkl' is in the main folder.")

st.title("📝 Exam Score Predictor")
st.write("Enter your daily habits below to generate a prediction.")

# Mappings 
difficulty_map = {'Easy': 0, 'Moderate': 1, 'Hard': 2}
facility_map   = {'Low': 0, 'Medium': 1, 'High': 2}
sleep_map      = {'Poor': 0, 'Average': 1, 'Good': 2}
internet_map   = {'No': 0, 'Yes': 1}

# The Input Form
with st.form("student_data_form"):
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("👤 Personal Details")
        age = st.number_input("Age", 15, 30, 20)
        gender = st.selectbox("Gender", ['Female', 'Male', 'Other'])
        course = st.selectbox("Course", ['b.com', 'b.sc', 'b.tech', 'ba', 'bba', 'bca', 'diploma'])
        internet = st.radio("Internet Access", ['Yes', 'No'])

    with col2:
        st.subheader("📚 Study Habits")
        study_hours = st.slider("Daily Study Hours", 0.0, 15.0, 5.0)
        attendance = st.slider("Attendance (%)", 0.0, 100.0, 75.0)
        study_method = st.selectbox("Study Method", ['Coaching', 'Group study', 'Mixed', 'Online Videos', 'Self-study'])

    st.divider()
    
    col3, col4 = st.columns(2)
    with col3:
        sleep_hours = st.number_input("Daily Sleep Hours", 0.0, 12.0, 7.0)
        sleep_quality = st.selectbox("Sleep Quality", list(sleep_map.keys()))
    with col4:
        facility = st.selectbox("Facility Rating", list(facility_map.keys()))
        difficulty = st.selectbox("Exam Difficulty", list(difficulty_map.keys()))

    submit = st.form_submit_button("Predict My Score", use_container_width=True)

if submit:
    data = {
        'age': age, 'study_hours': study_hours, 'class_attendance': attendance,
        'internet_access': internet_map[internet], 'sleep_hours': sleep_hours,
        'sleep_quality': sleep_map[sleep_quality], 'facility_rating': facility_map[facility],
        'exam_difficulty': difficulty_map[difficulty]
    }
    
    # One-Hot Encoding
    data['gender_male'] = 1 if gender == 'Male' else 0
    data['gender_other'] = 1 if gender == 'Other' else 0
    for c in ['b.sc', 'b.tech', 'ba', 'bba', 'bca', 'diploma']:
        data[f'course_{c}'] = 1 if course == c else 0
    for m in ['group study', 'mixed', 'online videos', 'self-study']:
        data[f'study_method_{m}'] = 1 if study_method.lower() == m else 0

    feature_order = [
        'age', 'study_hours', 'class_attendance', 'internet_access', 
        'sleep_hours', 'sleep_quality', 'facility_rating', 'exam_difficulty',
        'gender_male', 'gender_other', 'course_b.sc', 'course_b.tech', 
        'course_ba', 'course_bba', 'course_bca', 'course_diploma',
        'study_method_group study', 'study_method_mixed', 
        'study_method_online videos', 'study_method_self-study'
    ]
    
    features_df = pd.DataFrame([data])[feature_order]
    prediction = model.predict(features_df)
    final_score = max(0, min(100, float(prediction[0])))

    # Display Result
    st.divider()
    st.metric("Predicted Exam Score", f"{round(final_score, 2)} / 100")
    st.progress(final_score / 100)

st.divider()


cl, cm, cr = st.columns([1, 1, 1])
with cm:
    if st.button("🏠 Return to Home", use_container_width=True):
        st.switch_page("Home.py")

st.markdown("<p style='text-align: center; color: #808495; font-size: 0.8em;'>Developed for Students & Educators</p>", unsafe_allow_html=True)