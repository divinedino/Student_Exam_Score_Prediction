import streamlit as st
import pandas as pd
import joblib

# 1. Load the model
try:
    model = joblib.load('exam_model.pkl')
except Exception as e:
    st.error(f"Error loading model: {e}")

st.title("🎓 Student Exam Score Predictor")
st.write("Adjust the inputs to see the predicted exam score.")

# 2. Setup Mappings (Ordinal Encoding)
difficulty_map = {'Easy': 0, 'Moderate': 1, 'Hard': 2}
facility_map   = {'Low': 0, 'Medium': 1, 'High': 2}
sleep_map      = {'Poor': 0, 'Average': 1, 'Good': 2}
internet_map   = {'No': 0, 'Yes': 1}

# 3. Create the Form
with st.form("prediction_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        age = st.number_input("Age", 15, 30, 20)
        gender = st.sidebar.selectbox("Gender", ['Female', 'Male', 'Other'])
        course = st.selectbox("Course", ['b.com', 'b.sc', 'b.tech', 'ba', 'bba', 'bca', 'diploma'])
        study_hours = st.slider("Daily Study Hours", 0.0, 15.0, 5.0)
        attendance = st.slider("Attendance (%)", 0.0, 100.0, 75.0)
        internet = st.radio("Internet Access", ['Yes', 'No'])

    with col2:
        
        sleep_hours = st.number_input("Daily Sleep Hours", 0.0, 12.0, 7.0)
        sleep_quality = st.selectbox("Sleep Quality", list(sleep_map.keys()))
        study_method = st.selectbox("Study Method", ['Coaching', 'Group study', 'Mixed', 'Online Videos', 'Self-study'])
        facility = st.selectbox("Facility Rating", list(facility_map.keys()))
        difficulty = st.selectbox("Exam Difficulty", list(difficulty_map.keys()))

    submit = st.form_submit_button("Predict Score")

if submit:
    # 4. Create the 20 features expected by your model
    data = {
        'age': age,
        'study_hours': study_hours,
        'class_attendance': attendance,
        'internet_access': internet_map[internet],
        'sleep_hours': sleep_hours,
        'sleep_quality': sleep_map[sleep_quality],
        'facility_rating': facility_map[facility],
        'exam_difficulty': difficulty_map[difficulty]
    }
    
    # One-Hot Encoding (drop_first logic)
    data['gender_male'] = 1 if gender == 'male' else 0
    data['gender_other'] = 1 if gender == 'other' else 0
    
    for c in ['b.sc', 'b.tech', 'ba', 'bba', 'bca', 'diploma']:
        data[f'course_{c}'] = 1 if course == c else 0
        
    for m in ['group study', 'mixed', 'online videos', 'self-study']:
        data[f'study_method_{m}'] = 1 if study_method == m else 0

    # Ensure exact column order
    feature_order = [
        'age', 'study_hours', 'class_attendance', 'internet_access', 
        'sleep_hours', 'sleep_quality', 'facility_rating', 'exam_difficulty',
        'gender_male', 'gender_other', 'course_b.sc', 'course_b.tech', 
        'course_ba', 'course_bba', 'course_bca', 'course_diploma',
        'study_method_group study', 'study_method_mixed', 
        'study_method_online videos', 'study_method_self-study'
    ]
    
    features_df = pd.DataFrame([data])[feature_order]
    
    # 5. Predict and Clip
    prediction = model.predict(features_df)
    result = float(prediction[0])
    
    # Ensure score stays between 0 and 100
    final_score = max(0, min(100, result))
    
    st.markdown("---")
    st.success(f"### Predicted Exam Score: {round(final_score, 2)}/100")
    
    # Add a progress bar for visual effect
    st.progress(final_score / 100)

# --- BAR CHART SECTION ---
    st.subheader("📈 Study Hours vs. Predicted Score")
    st.write("See how your score changes if you adjust your study time:")

    # 1. Create a list of study hours to test (0 to 10)
    hours_to_test = [0, 2, 4, 6, 8, 10, 12]
    chart_results = []

    for h in hours_to_test:
        # We copy your current data but change 'study_hours' for each bar
        temp_data = data.copy()
        temp_data['study_hours'] = h
        
        # Prepare the features for the model
        temp_df = pd.DataFrame([temp_data])[feature_order]
        
        # Predict and Clip (0-100)
        temp_pred = model.predict(temp_df)
        temp_score = max(0, min(100, float(temp_pred[0])))
        
        # Save the result for the chart
        chart_results.append(temp_score)

    # 2. Organize the data for the chart
    chart_data = pd.DataFrame({
        'Study Hours': [f"{h} hrs" for h in hours_to_test],
        'Predicted Score': chart_results
    })
    chart_data = chart_data.set_index('Study Hours')

    # 3. Display the Bar Chart
    st.bar_chart(chart_data)