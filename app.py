import streamlit as st
import os
import PyPDF2
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def local_css(file_name):
    try:
        with open(file_name) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        st.warning(f"Could not find {file_name}. Using default styles.")

# Initialize streamlit
st.set_page_config(page_title="AI Career Co-Pilot", layout="wide")
local_css("style.css")

# Helper functions
def extract_text_from_pdf(uploaded_file):
    """Extracts raw text from an uploaded PDF file."""
    pdf_reader = PyPDF2.PdfReader(uploaded_file)
    text = ""
    for page in pdf_reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted
    return text

def get_ai_analysis(cv_text, job_text):
    """Calls the Gemini API to perform the deep match analysis."""
    model = genai.GenerativeModel('gemini-flash-latest')

    prompt = f"""
    You are an expert technical recruiter and career coach. 
    Analyze the following CV/Resume against the provided job description and provide a deep match analysis.

    Structure your response using clear Markdown headings:
    1. Match Percentage & Overall Summary (Provide a realistic percentage based on the requirements)
    2. Key Strengths (What parts of the CV match the job description best?)
    3. Skill Gaps & Areas for Improvement (What keywords, technologies, or experiences are missing from the CV that are required or preferred in the job post?)
    4. Actionable Interview & Application Advice (What should the candidate emphasize or prepare for when applying for this specific role?)

    Maintain a professional, constructive, and honest tone.

    Job Description:
    {job_text}

    CV/Resume Text:
    {cv_text}
    """
    
    response = model.generate_content(prompt)
    return response.text

# Title
st.title("AI Career Co-Pilot")
st.subheader("Optimize your CV and uncover hidden match insights against job descriptions")

# Layout columns
col1, col2 = st.columns(2)

with col1:
    st.header("1. Your CV / Resume")
    cv_input = st.file_uploader("Upload your CV (PDF format)", type=["pdf"])

with col2:
    st.header("2. Job Description")
    job_input = st.text_area("Paste the job description here...", height=400)

# Logic for analysis and session state
if 'ai_resultat' not in st.session_state:
    st.session_state.ai_resultat = None

if st.button("Start Match Analysis", use_container_width=True):
    if cv_input and job_input:
        with st.spinner("AI is analyzing your profile and cross-referencing job requirements..."):
            # Extract and clean text
            cv_text = extract_text_from_pdf(cv_input).strip()
            
            # Check if PDF text is empty (e.g., scanned image)
            if not cv_text:
                st.error("Could not extract text from your PDF. Please ensure it is not a scanned image or an encrypted document.")
            else:
                try:
                    st.session_state.ai_resultat = get_ai_analysis(cv_text, job_input)
                except Exception as e:
                    if "429" in str(e):
                        st.error("Rate limit reached! Please wait 60 seconds and try again.")
                    else:
                        st.error(f"An error occurred while communicating with the AI: {e}")
    else:
        st.warning("Please upload a CV and paste a job description first.")

# Presentation of results
if st.session_state.ai_resultat:
    st.markdown("---")
    st.header("📋 Results: Match Analysis")
    
    # Render the markdown response inside a clean styled block
    st.markdown(st.session_state.ai_resultat)