import streamlit as st

st.title("Simple Calculator")

x = st.number_input("First Number")
y = st.number_input("Second Number")

if st.button("Add"):
    st.success(f"Result: {x + y}")
    
    