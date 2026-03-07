# 🤖 AI-Interview-Pro
### *Elevate Your Interview Readiness with Real-Time AI Coaching*

**AI-Interview-Pro** is a specialized, full-stack mock interview platform designed specifically for B.Tech students and aspiring engineers. Unlike static question banks, this platform simulates a live video-call environment, providing real-time voice-to-text interaction and deep resume analysis to bridge the gap between academic knowledge and professional interviews.



---

## 🌟 Key Features

* **📄 Intelligent Resume Analysis**: Leverages `PyPDF2` to parse resumes and provides an immediate **ATS Score** with actionable feedback before the interview begins.
* **🎥 Immersive Video Interface**: Uses a camera-enabled UI to mimic the feel of a real remote interview (Zoom/Google Meet).
* **🎙️ Voice-Triggered Interaction**: Built-in **Voice-to-Text** capabilities. Users can navigate the interview naturally by saying *"Next Question"* to advance.
* **🧠 Context-Aware Questioning**: Powered by **Llama 3.3 (via Groq)**, the AI confirms your target role and generates 10 moderate-level technical questions tailored to your profile.
* **📊 Comprehensive Scorecard**: After 10 questions, the system generates a final report evaluating both **Technical Accuracy** and **Communication Skills**.

---

## 🛠️ Tech Stack

### **Backend**
* **Framework**: [FastAPI](https://fastapi.tiangolo.com/) (Python)
* **LLM Orchestration**: [Groq Cloud](https://groq.com/) (utilizing **Llama 3.3 70B** for high-speed inference)
* **Multimodal AI**: [Google Gemini 1.5 Flash](https://aistudio.google.com/) (for video/image analysis)
* **PDF Processing**: `PyPDF2`
* **Deployment**: [Render](https://render.com/)

### **Frontend**
* **Languages**: HTML5, CSS3, JavaScript
* **APIs**: [Web Speech API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API) (for Speech-to-Text)
* **Hosting**: [GitHub Pages](https://pages.github.com/)

---

## 📂 Project Structure

```text
AI-Interview-Pro/
├── app/                  # FastAPI Backend logic
│   ├── main.py           # API endpoints & LLM integration
│   └── utils/            # Resume parsing & scoring logic
├── frontend/             # Static UI files
│   ├── index.html        # Main Video Interview UI
│   ├── script.js         # Voice recognition & API handling
│   └── style.css         # Custom styling
├── requirements.txt      # Python dependencies
└── README.md

