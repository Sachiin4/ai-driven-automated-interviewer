## AI-Driven Automated Interviewer (Prototype)

This project is a Python-based prototype of an AI-driven interviewer designed to evaluate student project presentations.

To keep the scope realistic for a hackathon, presentation content and speech are provided as text inputs, simulating OCR and speech-to-text outputs. The focus of this prototype is on the core intelligence layer rather than real-time media processing.

### What the System Does
- Analyzes presentation content to detect key technical topics
- Generates context-aware interview questions
- Asks adaptive follow-up questions based on student responses
- Evaluates responses across multiple dimensions
- Produces a structured evaluation report with feedback

### Tech Stack
- Python 3
- Lightweight NLP techniques
- Streamlit for demo UI

### Design Approach
The system uses explainable, rule-based NLP techniques to keep the solution transparent and easy to extend. More advanced OCR, speech recognition, and ML-based evaluation models can be integrated later without changing the overall architecture.

### How to Run
```bash
pip install -r requirements.txt
python main.py
streamlit run app.py
