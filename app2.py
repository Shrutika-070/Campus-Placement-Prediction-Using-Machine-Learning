import streamlit as st
import pickle
import pandas as pd

# Load the trained model
with open('best_model.pkl', 'rb') as f:
    model = pickle.load(f)

# UI Title
st.title("Placement Prediction App")

# Input fields for user data
gender = st.selectbox("Gender", ["M", "F"])
ssc_p = st.slider("Secondary Education Percentage (ssc_p)", 0.0, 100.0)
ssc_b = st.selectbox("Board of Education for Secondary", ["Central", "Others"])
hsc_p = st.slider("Higher Secondary Education Percentage (hsc_p)", 0.0, 100.0)
hsc_b = st.selectbox("Board of Education for Higher Secondary", ["Central", "Others"])
hsc_s = st.selectbox("Specialization in Higher Secondary", ["Commerce", "Science", "Arts"])
degree_p = st.slider("Degree Percentage (degree_p)", 0.0, 100.0)
degree_t = st.selectbox("Undergraduate Degree Type", ["Sci&Tech", "Comm&Mgmt", "Others"])
workex = st.selectbox("Work Experience", ["Yes", "No"])
etest_p = st.slider("E-test Percentage (etest_p)", 0.0, 100.0)
specialisation = st.selectbox("MBA Specialization", ["Mkt&HR", "Mkt&Fin"])
mba_p = st.slider("MBA Percentage (mba_p)", 0.0, 100.0)

# Collect the inputs in a DataFrame
input_data = pd.DataFrame({
    'gender': [gender],
    'ssc_p': [ssc_p],
    'ssc_b': [ssc_b],
    'hsc_p': [hsc_p],
    'hsc_b': [hsc_b],
    'hsc_s': [hsc_s],
    'degree_p': [degree_p],
    'degree_t': [degree_t],
    'workex': [workex],
    'etest_p': [etest_p],
    'specialisation': [specialisation],
    'mba_p': [mba_p]
})

# Predict button
if st.button("Predict Placement"):
    prediction = model.predict(input_data)
    if prediction[0] == 1:
        st.success("Prediction: Placed")
    else:
        st.error("Prediction: Not Placed")
