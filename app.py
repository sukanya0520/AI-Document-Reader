import streamlit as st
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key)

# Load model
model = genai.GenerativeModel("gemini-3.6-flash")

st.title("AI Document Assistant")

question = st.text_input("Ask anything")

if st.button("Generate"):
    if question:
        response = model.generate_content(question)
        st.write(response.text)