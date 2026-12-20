
import streamlit as st
from groq import Groq
from dotenv import load_dotenv
from pypdf import PdfReader
import os

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

st.set_page_config(
    page_title="AI Study & Quiz Generator",
    page_icon="📚"
)

st.title("📚 AI Study & Quiz Generator")
st.write("Generate study notes and quizzes using AI!")

if not api_key:
    st.error("Groq API key not found. Check your .env file.")
    st.stop()

client = Groq(api_key=api_key)

uploaded_file = st.file_uploader(
    "Upload your study PDF",
    type=["pdf"]
)

topic = st.text_input("Enter your topic")

if uploaded_file:
    try:
        reader = PdfReader(uploaded_file)
        pdf_text = ""

        for page in reader.pages:
            pdf_text += page.extract_text() or ""

        if not pdf_text.strip():
            st.error("No readable text found. Try another PDF.")
            st.stop()

        st.success("PDF uploaded successfully!")

        if st.button("📝 Generate Notes"):
            with st.spinner("Generating notes..."):
                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=[
                        {
                            "role": "user",
                            "content": f"""
                            Create simple and clear study notes.
                            Topic: {topic}
                            Content: {pdf_text[:20000]}
                            """
                        }
                    ]
                )

                st.subheader("Your Study Notes")
                st.write(response.choices[0].message.content)

        if st.button("❓ Generate Quiz"):
            with st.spinner("Generating quiz..."):
                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=[
                        {
                            "role": "user",
                            "content": f"""
                            Create 5 multiple choice questions.
                            Give four options for each question.
                            Include the correct answer.
                            Topic: {topic}
                            Content: {pdf_text[:20000]}
                            """
                        }
                    ]
                )

                st.subheader("Your Quiz")
                st.write(response.choices[0].message.content)

    except Exception as e:
        st.error(f"Error: {e}")

