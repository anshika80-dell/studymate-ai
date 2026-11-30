# StudyMate AI — AI-Powered Study Assistant

StudyMate AI is a student-focused study companion built with Python and Streamlit for a Prompt Engineering workshop.

## Features
- Explain academic topics in simple language
- Create concise, exam-oriented revision notes
- Generate practice quizzes (5 MCQs with answer key)
- Uses the R-C-T-F prompt structure: Role, Context, Task, Format
- Optional live AI responses through the Gemini API
- Demo mode works without an API key

## Run locally
1. Install Python.
2. Open this folder in VS Code / terminal.
3. Install dependencies:
   `pip install -r requirements.txt`
4. Run:
   `streamlit run app.py`

## Enable live AI
Create a Gemini API key from Google AI Studio and enter it in the app's sidebar. Do not publish your API key in GitHub or paste it into source code.

## Deploy
Push `app.py`, `requirements.txt`, and `README.md` to a GitHub repository. On Streamlit Community Cloud, create a new app, select the repository, branch `main`, and main file `app.py`.

## Responsible AI
AI output may be inaccurate. Verify important information with textbooks or trusted academic sources.
