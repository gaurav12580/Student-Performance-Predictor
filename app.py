import streamlit as st 
import numpy as np
import joblib 
import warnings
warnings.filterwarnings("ignore")


model=joblib.load("best_model.pkl")
st.title("Student Performance Predictor")
study_hours=st.slider("Study Hours per day",0.0,12.0,2.0)
attendance=st.slider("Attendance Percentage",0.0,100.0,80.0)
mental_health=st.slider("Mental Health Rating (1-10)",1,10,5)
sleep_hours=st.slider("Sleep Hours per day",0.0,12.0,7.0)
gender = st.selectbox("Gender", ["Male", "Female"])
internet = st.selectbox("Internet Access", ["No", "Yes"])
family_support = st.selectbox("Family Support", ["Low", "Medium", "High"])
gender_encoded = 1 if gender == "Male" else 0
internet_encoded = 1 if internet == "Yes" else 0
support_map = {"Low": 0, "Medium": 1, "High": 2}
part_time_job=st.selectbox("Part-time Job",["No","Yes"])
ptj_encoded= 1 if part_time_job=="Yes" else 0

if st.button("Predicted Exam Score"):
     input_data=np.array([[study_hours, attendance, mental_health, sleep_hours,
                        ptj_encoded, gender_encoded, internet_encoded, support_map[family_support]]])
     prediction=model.predict(input_data)[0]

     prediction=max(0,min(100,prediction))

     st.success(f"The  Predicted Exam Score is:{prediction:.2f}")