import streamlit as st

st.header("Hello AI App")

name = st.text_input("Enter your name:")

if name:
    st.write(f"Hello {name}! Welcome to AI ")
else:
    st.warning("Enter your name")
