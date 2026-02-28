from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import os
from groq import Groq
from dotenv import load_dotenv
import PyPDF2
import io

# --- 1. Setup & Config ---
load_dotenv()
app = FastAPI()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# CORS for Frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- 2. Resume Analysis & Role Suggestion ---
@app.post("/analyze")
async def analyze_resume(file: UploadFile = File(...)):
    content = await file.read()
    pdf_reader = PyPDF2.PdfReader(io.BytesIO(content))
    text = "".join([page.extract_text() for page in pdf_reader.pages])
    
    # Suggesting Role & ATS Score
    prompt = f"""
    Analyze this B.Tech student resume: {text[:2000]}. 
    1. Identify the most suitable Job Title (2-3 words).
    2. Give an ATS Score/100 based on keywords.
    3. Give 1 sentence feedback for improvement.
    Format your response EXACTLY like this: Job Title | Score | Feedback
    """
    
    res = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    analysis = res.choices[0].message.content.split("|")
    
    return {
        "suggested_role": analysis[0].strip(),
        "ats_score": analysis[1].strip(),
        "feedback": analysis[2].strip() if len(analysis) > 2 else "Focus on core projects.",
        "text": text
    }

# --- 3. Moderate Technical Question Logic ---
@app.post("/ask")
async def ask_question(data: dict):
    role = data.get('role', 'Candidate')
    resume_text = data.get('resume_text', '')
    q_num = data.get('q_count', 0) + 1

    # MODERATE LEVEL PROMPT: Focus on Application & Logic
    prompt = f"""
    You are an expert technical interviewer for a {role} position. 
    Candidate is a Final Year B.Tech student. Resume: {resume_text[:1000]}.
    
    Task: Ask question #{q_num}. 
    Guidelines:
    1. Difficulty: Moderate (Practical & Conceptual). No basic definitions.
    2. Context: If Instrumentation, ask about sensor selection, PID logic, or Signal conditioning.
    3. Context: If AI/ML, ask about model evaluation, feature engineering, or algorithm trade-offs.
    4. Style: Ask "Why" or "How" questions (e.g., 'How would you choose between X and Y?').
    5. Length: Max 2 clear sentences.
    """
    
    res = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    return {"question": res.choices[0].message.content}

# --- 4. Final Performance Report ---
@app.post("/report")
async def generate_report(data: dict):
    history = str(data['history'])
    prompt = f"""
    Analyze this mock interview transcript: {history}. 
    Provide a professional scorecard:
    1. Technical Score (0-10) based on logic in answers.
    2. Communication Score (0-10).
    3. Specific Technical Gaps identified.
    4. Final Verdict: Ready for Placements or Needs Practice?
    Keep it concise and helpful for a student.
    """
    
    res = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    return {"report": res.choices[0].message.content}

# --- 5. Run Server ---
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)