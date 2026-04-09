import streamlit as st

st.title("My first streamlit app")

name = st.text_input("Enter you name")

if st.button("Say Hello"):

    if name:
        st.success(f"Hello {name}, welcome to my page")

    else:
        st.warning("Please enter your name")