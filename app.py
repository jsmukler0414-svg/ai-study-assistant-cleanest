import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

# Load API key from .env
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

st.title("AI Study Assistant for Psychology 🧠📚")
st.write("Paste your lecture notes or textbook text, and get a summary + flashcards!")

# User input
user_input = st.text_area("Paste your notes here:", height=250)

if st.button("Generate Study Pack"):
    if user_input.strip() == "":
        st.warning("Please paste some text first!")
    else:
        with st.spinner("Generating study materials..."):
            prompt = f"""
            You are a helpful study assistant for psychology students.
            Read the following text and:
            1. Provide a concise summary in 5 bullet points.
            2. Create 10 flashcards in Q&A format for studying.

            Text:
            {user_input}
            """

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=800
            )

            output = response.choices[0].message.content

        st.subheader("📌 Study Materials")
        st.write(output)
