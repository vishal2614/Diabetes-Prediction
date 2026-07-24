import streamlit as st
import joblib
import pandas as pd

# create a streamlit application
# Load the model and scaler
model= joblib.load('diabetes_model.pkl')
scaler= joblib.load('scaler.pkl')

# create the page title
st.title('Diabetes Prediction using Logistic Regression')
st.write("Enter the patient's details below")

# create input field, we need one input for every feature
preg = st.number_input("Pregnancies", min_value=0, value=0)

glucose = st.number_input("Glucose", min_value=0, value=120)

bp = st.number_input("Blood Pressure", min_value=0, value=70)

skin = st.number_input("Skin Thickness", min_value=0, value=20)

insulin = st.number_input("Insulin", min_value=0, value=80)

bmi = st.number_input("BMI", min_value=0.0, value=25.0)

dpf = st.number_input("Diabetes Pedigree Function", min_value=0.0, value=0.5)

age = st.number_input("Age", min_value=0, value=30)

# create prediction button
# when the buttonn is clicked, prediction should happen
if st.button('Predict'):
    # prepare input
    # the model expects a DataFrame with the same feature order used during training
    input_data= pd.DataFrame(
        [[preg, glucose, bp, skin, insulin, bmi, dpf, age]], 
        columns= ['Pregnancies', 'Glucose', 'BloodPressure','SkinThickness', 'Insulin', 'BMI', 'DiabetesPedigreeFunction', 'Age']
    )

    # Scale the input
    # remember model was trained on scaled data
    input_scaled= scaler.transform(input_data)

    # predict
    prediction= model.predict(input_scaled)

    # Display the result
    if prediction[0]== 1:
        st.error('The patient is likely diabetic.')
    else:
        st.success('The patient is likely non-diabetic.')

    # Display the probability.
    probability= model.predict_proba(input_scaled)
    st.write(f'Probability of Diabetes: {probability[0][1]*100:.2f}%')
    st.write(f"Probability of Non-Diabetes: {probability[0][0]*100:.2f}%")