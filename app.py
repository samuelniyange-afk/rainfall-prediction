import streamlit as st
import pickle
import numpy as np
with open('sam.pkl','rb') as file:
     model=pickle.load(file)
     
     
st.title("rainfall prediction dashboard")
st.write("enter the following input to get prediction")
pressure=st.number_input("pressure")
humidity=st.number_input("humidity")
temperature=st.number_input("temperature")
cloud=st.number_input("cloud")
windspeed=st.number_input("windspeed")

if st.button("predict"):
    input_data=np.array([[pressure,humidity,temperature,cloud,windspeed]])
    result=model.predict(input_data)
    #st.success("predicted rainfall= ", result)
    st.success(f"predicted rainfall:{result[0]:}")