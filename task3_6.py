import streamlit as st
from transformers import pipeline
import torch

st.title("Streamlit App")

Generator = pipeline("text-generation", model="gpt2")

prompt = st.text_input("Enter a prompt")

if st.button("Generate"):
  if prompt:
    result = Generator(prompt, max_length=50)
    st.write(result)

  else:
    st.warning("Please enter some text")  