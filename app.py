import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")
client = genai.Client(api_key=API_KEY)


st.markdown(
    "<h1 style='text-align:center; color:#8A2BE2;'>AI CHATBOT</h1>",
    unsafe_allow_html=True
)


prompt = st.chat_input("Ask AI anything...")

if prompt:
    st.markdown(f'**You:** <span style="color: #77DD77; font-weight: bold;">{prompt}</span>', unsafe_allow_html=True)
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    st.write("AI:", response.text)
