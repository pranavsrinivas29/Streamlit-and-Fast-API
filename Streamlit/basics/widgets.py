import streamlit as st

name = st.text_input("Enter your name:")
if name:
    st.write(f"Hello, {name}!")


age = st.number_input("Enter your age:", min_value=0, max_value=100)
if age:
    st.write(f"You are {age} years old.")


feedback = st.text_area("Leave your feedback:")
if feedback:
    st.write("Thank you!")

level = st.slider("Select a level:", 1, 10)
st.write(f"You selected: {level}")


fruit = st.selectbox("Choose a fruit:", ["Apple", "Banana", "Cherry"])
st.write(f"You selected: {fruit}")


hobbies = st.multiselect("Select hobbies:", ["Reading", "Gaming", "Coding", "Music"])
st.write("You selected:", hobbies)

if st.checkbox("Show secret message"):
    st.write("🔐 This is a secret!")

gender = st.radio("Select gender:", ["Male", "Female", "Other"])
st.write(f"You selected: {gender}")

dob = st.date_input("Enter your birth date:")
st.write(f"Your birthdate is {dob}")
