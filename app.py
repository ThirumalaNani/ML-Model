import streamlit as st
import pandas as pd
import joblib

model = joblib.load("placement_model.joblib")

st.title("Campus Placement Prediction")
st.write("Enter the student's details:")

ssc = st.number_input("10th Percentage", 0.0, 100.0, 70.0)
hsc = st.number_input("12th Percentage", 0.0, 100.0, 70.0)
degree = st.number_input("Degree Percentage", 0.0, 100.0, 70.0)
workex = st.selectbox("Work Experience", ["No", "Yes"])
etest = st.number_input("Employability Test Percentage", 0.0, 100.0, 70.0)
mba = st.number_input("MBA Percentage", 0.0, 100.0, 60.0)

if st.button("Predict Placement"):
    data = pd.DataFrame([[
        ssc, hsc, degree, 1 if workex == "Yes" else 0, etest, mba
    ]], columns=["ssc_p", "hsc_p", "degree_p", "workex", "etest_p", "mba_p"])

    result = model.predict(data)[0]
    if result == 1:
        st.success("Prediction: Placed")
    else:
        st.warning("Prediction: Not Placed")
