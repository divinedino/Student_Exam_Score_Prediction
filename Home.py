import streamlit as st


st.set_page_config(
    page_title="ExamScore Pro | Welcome", 
    page_icon="👋",
    layout="centered"
)


st.markdown("<h1 style='text-align: center;'>🎓 Welcome to ExamScore Pro</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #808495; font-size: 20px;'>AI-Powered Academic Insights</p>", unsafe_allow_html=True)



st.markdown("""
    <div style='text-align: center; font-size: 1.1em; line-height: 1.6;'>
        This system uses <b>Machine Learning</b> to predict student performance based on daily habits.
    </div>
""", unsafe_allow_html=True)

st.divider()

# Centered Middle Section
st.markdown("<h3 style='text-align: center;'>How it works</h3>", unsafe_allow_html=True)
st.markdown("""
    <div style='text-align: center; font-size: 1.05em; color: #808495;'>
        Our model was trained on thousands of student records to understand how factors like 
        <b>study hours</b>, <b>sleep quality</b>, and <b>class attendance</b> 
        influence the final exam score.
    </div>
""", unsafe_allow_html=True)

st.divider()

col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.markdown("<h3 style='color: #3498db; text-align: center;'>📝 Predictor</h3>", unsafe_allow_html=True)
        st.markdown("<div style='height: 80px; text-align: center;'>Input student data to get an instant score estimate.</div>", unsafe_allow_html=True)
        
        if st.button("🚀 Go to Predictor", use_container_width=True):
            st.switch_page("pages/1_Predictor.py")

with col2:
    with st.container(border=True):
        st.markdown("<h3 style='color: #2ecc71; text-align: center;'>📊 Analytics</h3>", unsafe_allow_html=True)
        st.markdown("<div style='height: 80px; text-align: center;'>See visual charts of how different habits impact scores.</div>", unsafe_allow_html=True)
        
        if st.button("📈 View Analytics", use_container_width=True):
            st.switch_page("pages/2_Analytics.py")


st.write("") 

cl, cm, cr = st.columns([0.05, 0.9, 0.05])

with cm:
    st.markdown("""
        <div style="
            background-color: #152737; 
            color: #38bdf8; 
            padding: 15px; 
            border-radius: 10px; 
            text-align: center; 
            border: 1px solid #1e3a8a;
            width: 100%;
        ">
            👈 Use the <b>Sidebar</b> on the left to switch between pages!
        </div>
    """, unsafe_allow_html=True)

st.divider()


st.markdown("<h4 style='text-align: center; color: #808495; font-size: 20px;'>Developed for Students & Educators</h4>", unsafe_allow_html=True)