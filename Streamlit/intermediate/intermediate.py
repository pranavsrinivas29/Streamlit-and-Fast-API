import streamlit as st

if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Increment"):
    st.session_state.count += 1

st.write(f"Counter: {st.session_state.count}")


col1, col2 = st.columns(2)

with col1:
    st.header("Column 1")
    st.button("A")
    st.checkbox("First Checkbox", ["a", "b"])

with col2:
    st.header("Column 2")
    st.button("B")
    st.checkbox("Second Checkbox", ["c", "d"])


tab1, tab2 = st.tabs(["Input", "Output"])

with tab1:
    st.text_input("Name")

with tab2:
    st.write("Your results go here")


with st.expander("More info"):
    st.write("Hidden by default")

with st.form("my_form"):
    name = st.text_input("Name")
    age = st.number_input("Age")
    submitted = st.form_submit_button("Submit")

if submitted:
    st.success(f"Name: {name}, Age: {age}")

show_more = st.checkbox("Show more fields")
if show_more:
    st.text_input("Extra field")
