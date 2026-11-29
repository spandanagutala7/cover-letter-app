import os

import streamlit as st
from dotenv import load_dotenv
from google import genai

# Load the API key from the .env file (never put the key directly in this code)
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# If you get a "model not found" error, change this name to another Gemini model
MODEL = "gemini-3.8-flash"

st.set_page_config(page_title="AI Cover Letter Generator", page_icon="✉️")
st.title("✉️ AI Cover Letter Generator")
st.write("Fill in your details and get a ready-to-send cover letter.")

# ---- Input ----
name = st.text_input("Your name")
degree = st.text_input("Your degree (e.g. B.Tech CSE - AI)")
skills = st.text_input("Your skills (e.g. Python, HTML, SQL)")
projects = st.text_area("Projects / internship", height=100)
company = st.text_input("Company name")
role = st.text_input("Job role")
job_desc = st.text_area("Job description", height=150)

if "letter" not in st.session_state:
    st.session_state.letter = ""

# ---- Process with AI ----
if st.button("Generate cover letter"):
    if not (name and company and role):
        st.warning("Please fill in at least your name, the company and the job role.")
    else:
        prompt = f"""Write a professional, personalized cover letter in under 300 words.

Candidate name: {name}
Degree: {degree}
Skills: {skills}
Projects / internship: {projects}
Company: {company}
Job role: {role}
Job description: {job_desc}

Connect the candidate's skills and projects to the job description.
Start with "Dear Hiring Manager," and end with "Sincerely, {name}".
Return only the letter text."""
        with st.spinner("Writing your cover letter..."):
            try:
                response = client.models.generate_content(model=MODEL, contents=prompt)
                st.session_state.letter = response.text
            except Exception as e:
                st.error(f"Something went wrong: {e}")

# ---- Output ----
if st.session_state.letter:
    st.subheader("Your cover letter")
    st.write(st.session_state.letter)
    st.download_button(
        "Download as .txt",
        data=st.session_state.letter,
        file_name="cover_letter.txt",
        mime="text/plain",
    )
