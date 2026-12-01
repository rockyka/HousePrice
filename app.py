import streamlit as st

# create a folder and then open into VSCode, set environment
# command py -m myenv, create file with extension .py, then run command streamlit run app.py
st.title("Student Registration Form")
name = st.text_input("Enter your name:")
mobile_number = st.text_input("Enter your mobile number:")
email = st.text_input("Enter your email:")
age = st.number_input("Enter your age:", min_value=15, max_value=20)
address = st.text_area("Enter your address:")

if st.button("Submit"):
    st.success("Registration successful!")
    st.write(f"Name: {name}")
    st.write(f"Mobile Number: {mobile_number}")
    st.write(f"Email: {email}")
    st.write(f"Age: {age}")
    st.write(f"Address: {address}")