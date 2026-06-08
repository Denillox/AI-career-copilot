# AI Career Co-Pilot

An AI-powered web application built with Streamlit and the Gemini API designed to bridge the gap between job seekers and their dream roles. The tool extracts text from a user's CV (PDF format) and analyzes it side-by-side with a pasted job description to deliver real-time, tailored career insights.

## Application Previews

### 1. Main Dashboard & Input Interface
The application provides a two-column layout where users can seamlessly upload their CV as a PDF and paste the target job description side-by-side.
![Main Application Interface](results/MainUI.png)

### 2. Deep Match Analysis & Insights
Once analyzed, the app outputs a structured evaluation directly below, showcasing the calculated match percentage, key strengths, identified skill gaps, and custom interview advice.
![AI Match Analysis Output](results/AnalysisResult.png)

## Key Features

- **Automated PDF Parsing**: Seamlessly extracts raw text from uploaded CV resumes using `PyPDF2`.
- **Side-by-Side Analysis**: Dual-column layout in Streamlit for an intuitive user experience.
- **LLM-Powered Evaluation**: Leverages `gemini-flash-latest` to cross-reference professional experiences against specific job requirements.
- **Structured Feedback**: Generates an instantaneous assessment featuring:
  - Overall match percentage.
  - Core strengths aligned with the job role.
  - Technical or soft skill gaps.
  - Tailored preparation advice for upcoming interviews.

## Tech Stack

- **Frontend/UI**: [Streamlit](https://streamlit.io/) & Custom CSS
- **LLM Engine**: [Google Gemini API](https://ai.google.dev/) (`gemini-flash-latest`)
- **PDF Processing**: `PyPDF2`
- **Environment Management**: `python-dotenv`

# Setup and Installation

Follow these steps to run the application locally:

### 1. Clone the Repository, or download it as a ZIP file

### 2. Make sure you have Python installed, then run: pip install -r requirements.txt

### 3. Configure enviroment variables, since you'll need an Gemini API key 

Create a .env file in the root directory, and add your key there like GEMINI_API_KEY=your_actual_key

### 4. Launch the streamlit app with: streamlit run app.py