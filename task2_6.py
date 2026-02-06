import streamlit as st
import pandas as pd

st.header("Welcome to Streamlit App")

file = st.file_uploader("file uploaded", ["csv"])

if file:
    df = pd.read_csv(file)

    st.subheader("Data preview")
    st.dataframe(df)

    st.subheader("Summary Staistics")
    st.write(df.describe())