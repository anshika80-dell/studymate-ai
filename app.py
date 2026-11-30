
import streamlit as st
import requests
import json

st.set_page_config(
    page_title="StudyMate AI",
    page_icon="📚",
    layout="wide"
)

# ---------------- DESIGN ----------------

st.markdown("""
<style>
.stApp, [data-testid="stAppViewContainer"] {
    background: #F4F6FC !important;
    color: #20243A !important;
}
[data-testid="stHeader"] {
    background: #F4F6FC !important;
}
.block-container {
    max-width: 1150px;
    padding-top: 2rem;
}
h1,h2,h3,h4,p,label,li {
    color: #20243A !important;
}
.hero {
    background: linear-gradient(120deg,#302B78,#7163D6);
    padding: 30px;
    border-radius: 18px;
    margin-bottom: 24px;
}
.hero h1,.hero p {
    color: white !important;
}
section[data-testid="stSidebar"] {
    background: #24243D !important;
}
section[data-testid="stSidebar"] * {
    color: white !important;
}
section[data-testid="stSidebar"] input {
    background: white !important;
    color: #20243A !important;
    -webkit-text-fill-color: #20243A !important;
}
.stApp input,.stApp textarea {
    background: white !important;
    color: #20243A !important;
    -webkit-text-fill-color: #20243A !important;
}
.stApp input::placeholder,.stApp textarea::placeholder {
    color: #7A8197 !important;
    -webkit-text-fill-color: #7A8197 !important;
}
.stApp [data-baseweb="select"] > div {
    background: white !important;
    color: #20243A !important;
}
.stApp [data-baseweb="select"] * {
    color: #20243A !important;
    -webkit-text-fill-color: #20243A !important;
}
.stApp button[kind="primary"] {
    background: #5145BD !important;
    color: white !important;
    border: none !important;
}
.stApp button[kind="primary"] * {
    color: white !important;
}
.stApp [data-testid="stAlert"] {
    background: #E8EEFF !important;
    color: #20243A !important;
}
.stApp [data-testid="stAlert"] * {
    color: #20243A !important;
}
.stApp pre,.stApp code {
    background: #E9EDF7 !important;
    color: #18243B !important;
}
.feature {
    background: white;
    padding: 20px;
    border: 1px solid #E1E5EF;
    border-radius: 15px;
    min-height: 130px;
}
.feature h3 {color:#5145BD !important;}
.feature p {color:#596078 !important;}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
<h1>📚 StudyMate AI</h1>
<p><b>Your Personal AI Study Companion</b></p>
<p>Learn smarter. Revise faster. Practise better.</p>
</div>
""", unsafe_allow_html=True)

# ---------------- FEATURES ----------------

a, b, c = st.columns(3)

with a:
    st.markdown("""
    <div class="feature">
    <h3>💡 Learn</h3>
    <p>Understand difficult concepts with
    simple explanations and examples.</p>
    </div>
    """, unsafe_allow_html=True)

with b:
    st.markdown("""
    <div class="feature">
    <h3>📝 Revise</h3>
    <p>Create structured and concise
    revision notes.</p>
    </div>
    """, unsafe_allow_html=True)

with c:
    st.markdown("""
    <div class="feature">
    <h3>🎯 Practise</h3>
    <p>Test your understanding with
    interactive quizzes and scores.</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.title("⚙️ Settings")
    api_key = st.text_input(
        "Groq API key (optional)",
        type="password"
    )
    st.caption("Keep your API key private. Never upload it to GitHub.")

    st.divider()
    st.subheader("Prompt Engineering: R-C-T-F")
    st.markdown("""
    **R — Role**

    AI Study Tutor

    **C — Context**

    Student level and subject

    **T — Task**

    Explain, summarise or quiz

    **F — Format**

    Clear structured output
    """)

# ---------------- PROMPT ENGINEERING ----------------

def build_prompt(mode, topic, subject, level, extra):
    role = "Act as a patient and supportive academic tutor."

    context = f"""
    Student level: {level}
    Subject: {subject}
    Topic: {topic}
    Extra instructions: {extra}
    """

    if mode == "Explain":
        task = """
        Explain the topic from basics.
        Include definition, purpose, working,
        analogy, practical example and recap.
        If programming-related, include Python code
        and explain it line by line.
        """

        output_format = """
        Use headings, bullets, examples and
        a short recap. Avoid unnecessary jargon.
        """

    elif mode == "Notes":
        task = """
        Create exam-oriented revision notes.
        Include definitions, important concepts,
        properties, examples and revision questions.
        """

        output_format = """
        Use clear headings and concise bullet points.
        """

    else:
        task = """
        Create 5 multiple-choice questions.
        Each question must have 4 options.
        Include the correct answer and explanation.
        """

        output_format = """
        Return valid JSON only, using this structure:
        {
          "questions": [
            {
              "question": "Question text",
              "options": ["A", "B", "C", "D"],
              "answer": "A",
              "explanation": "Explanation"
            }
          ]
        }
        """

    return f"""
ROLE:
{role}

CONTEXT:
{context}

TASK:
{task}

FORMAT:
{output_format}
"""

# ---------------- AI CONNECTION ----------------

def ask_ai(prompt):
    if not api_key.strip():
        return None, "Demo mode: no API key entered."

    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {api_key.strip()}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {
                "role": "system",
                "content": "You are StudyMate AI, a helpful academic tutor."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.4,
        "max_tokens": 2500
    }

    try:
        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=60
        )

        data = response.json()

        if response.status_code != 200:
            message = data.get("error", {}).get(
                "message", "AI request failed."
            )
            return None, message

        return data["choices"][0]["message"]["content"], None

    except requests.RequestException:
        return None, "Connection problem. Check your internet."

    except (KeyError, IndexError, ValueError):
        return None, "Unexpected response from AI service."

# ---------------- QUIZ DEMO ----------------

def demo_quiz():
    return [
        {
            "question": "Which keyword is used to define a function in Python?",
            "options": ["function", "def", "fun", "define"],
            "answer": "def",
            "explanation": "Python uses the def keyword to define a function."
        },
        {
            "question": "Which concept combines data and methods inside a class?",
            "options": ["Encapsulation", "Iteration", "Compilation", "Looping"],
            "answer": "Encapsulation",
            "explanation": "Encapsulation bundles data and related methods."
        },
        {
            "question": "Which method is commonly used as a constructor in Python?",
            "options": ["start()", "__init__()", "main()", "create()"],
            "answer": "__init__()",
            "explanation": "__init__() initializes a newly created object."
        },
        {
            "question": "Which keyword creates a class in Python?",
            "options": ["object", "struct", "class", "new"],
            "answer": "class",
            "explanation": "The class keyword defines a class in Python."
        },
        {
            "question": "What is inheritance?",
            "options": [
                "Repeating a loop",
                "A class acquiring features of another class",
                "Deleting an object",
                "Printing a variable"
            ],
            "answer": "A class acquiring features of another class",
            "explanation": "Inheritance allows a class to reuse features of another class."
        }
    ]

def parse_quiz(text):
    cleaned = text.strip()
    cleaned = cleaned.replace("```json", "").replace("```", "").strip()
    data = json.loads(cleaned)
    questions = data["questions"]

    if len(questions) != 5:
        raise ValueError("Quiz must contain five questions.")

    for q in questions:
        if len(q["options"]) != 4:
            raise ValueError("Each question must have four options.")
        if q["answer"] not in q["options"]:
            raise ValueError("Invalid answer in quiz.")

    return questions

# ---------------- WORKSPACE ----------------

st.markdown("## Your Learning Workspace")

tab1, tab2, tab3 = st.tabs([
    "💡 Explain a Topic",
    "📝 Quick Notes",
    "🎯 Practice Quiz"
])

# ---------------- EXPLAIN ----------------

with tab1:
    st.subheader("Understand any topic")

    left, right = st.columns(2)

    with left:
        topic = st.text_input(
            "Enter topic",
            placeholder="e.g. Python OOP",
            key="ex_topic"
        )
        subject = st.text_input(
            "Subject",
            placeholder="e.g. Python",
            key="ex_subject"
        )

    with right:
        level = st.selectbox(
            "Your learning level",
            ["Beginner", "Intermediate", "Exam preparation"],
            key="ex_level"
        )
        extra = st.text_area(
            "Specific instructions",
            placeholder="Explain with a simple example...",
            key="ex_extra"
        )

    if st.button("Explain Topic ✨", type="primary"):
        if not topic.strip():
            st.warning("Please enter a topic.")
        else:
            prompt = build_prompt(
                "Explain", topic, subject or "General Studies",
                level, extra
            )

            with st.expander("View R-C-T-F prompt"):
                st.code(prompt)

            with st.spinner("Preparing explanation..."):
                answer, error = ask_ai(prompt)

            if answer:
                st.success("Live AI response generated.")
                st.markdown(answer)
            else:
                st.info(error)
                st.markdown(f"""
                ### Learning Guide: {topic}

                **1. Definition**

                Understand what {topic} means.

                **2. Purpose**

                Learn why this concept is used in {subject or "your subject"}.

                **3. Core Concept**

                Break the topic into smaller parts.

                **4. Practical Example**

                Connect the concept with an example from your textbook.

                **5. Quick Recap**

                Explain the topic in your own words.

                *This is a demo preview, not a live AI-generated explanation.*
                """)

# ---------------- NOTES ----------------

with tab2:
    st.subheader("Create revision notes")

    topic_n = st.text_input(
        "Topic for notes",
        placeholder="e.g. Data Structures: Stack"
    )

    subject_n = st.text_input(
        "Subject",
        placeholder="e.g. Data Structures",
        key="notes_subject"
    )

    level_n = st.selectbox(
        "Notes level",
        ["Beginner", "Intermediate", "Exam preparation"],
        key="notes_level"
    )

    extra_n = st.text_area(
        "Notes instructions",
        placeholder="Focus on definitions and examples..."
    )

    if st.button("Generate Notes ✍️", type="primary"):
        if not topic_n.strip():
            st.warning("Please enter a topic.")
        else:
            prompt = build_prompt(
                "Notes", topic_n, subject_n or "General Studies",
                level_n, extra_n
            )

            with st.expander("View R-C-T-F prompt"):
                st.code(prompt)

            with st.spinner("Creating revision notes..."):
                answer, error = ask_ai(prompt)

            if answer:
                st.success("Notes generated.")
                st.markdown(answer)
            else:
                st.info(error)
                st.markdown(f"""
                ### Revision Notes: {topic_n}

                - **Definition:** Add the textbook definition.
                - **Core concept:** Write the main idea.
                - **Important points:** List key properties.
                - **Working:** Explain the steps.
                - **Example:** Add one practical example.
                - **Exam revision:** Prepare important questions.

                *This is a demo outline, not AI-generated notes.*
                """)

# ---------------- QUIZ ----------------

with tab3:
    st.subheader("Test your knowledge")

    topic_q = st.text_input(
        "Quiz topic",
        placeholder="e.g. Python OOP",
        key="quiz_topic"
    )

    subject_q = st.text_input(
        "Subject",
        placeholder="e.g. Python",
        key="quiz_subject"
    )

    level_q = st.selectbox(
        "Difficulty",
        ["Beginner", "Intermediate", "Exam preparation"],
        key="quiz_level"
    )

    if st.button("Generate Interactive Quiz 🎯", type="primary"):

        if not topic_q.strip():
            st.warning("Please enter a topic.")
        else:
            prompt = build_prompt(
                "Quiz", topic_q,
                subject_q or "General Studies",
                level_q, ""
            )

            with st.expander("View R-C-T-F prompt"):
                st.code(prompt)

            with st.spinner("Creating quiz..."):
                answer, error = ask_ai(prompt)

            if answer:
                try:
                    questions = parse_quiz(answer)
                    st.session_state.quiz_questions = questions
                    st.session_state.quiz_submitted = False
                    st.session_state.quiz_answers = {}
                    st.session_state.quiz_demo = False
                    st.success("Live AI quiz created!")
                except (ValueError, KeyError, TypeError, json.JSONDecodeError):
                    st.error("AI returned an invalid quiz. Please try again.")
            else:
                st.info(error)
                st.session_state.quiz_questions = demo_quiz()
                st.session_state.quiz_submitted = False
                st.session_state.quiz_answers = {}
                st.session_state.quiz_demo = True
                st.success("Demo quiz ready! Sample questions are about Python OOP.")

    if st.session_state.get("quiz_questions"):

        st.divider()
        st.markdown("### Your Practice Quiz")

        questions = st.session_state.quiz_questions

        for i, q in enumerate(questions):
            st.markdown(f"**Q{i+1}. {q['question']}**")

            selected = st.radio(
                f"Choose your answer for question {i+1}",
                q["options"],
                index=None,
                key=f"answer_{i}",
                disabled=st.session_state.get("quiz_submitted", False)
            )

            st.session_state.quiz_answers[i] = selected
            st.divider()

        if not st.session_state.get("quiz_submitted", False):
            if st.button("Submit Quiz", type="primary"):
                unanswered = [
                    i for i in range(len(questions))
                    if not st.session_state.quiz_answers.get(i)
                ]

                if unanswered:
                    st.warning("Please answer all five questions first.")
                else:
                    st.session_state.quiz_submitted = True
                    st.rerun()

        if st.session_state.get("quiz_submitted", False):

            score = sum(
                1 for i, q in enumerate(questions)
                if st.session_state.quiz_answers.get(i) == q["answer"]
            )

            st.markdown("## Your Result")
            st.metric("Your Score", f"{score} / 5")

            if score == 5:
                st.success("Excellent! All answers are correct.")
            elif score >= 3:
                st.success("Good work! Keep practising.")
            else:
                st.info("Keep revising. You can improve with practice.")

            st.markdown("### Answer Review")

            for i, q in enumerate(questions):
                user_answer = st.session_state.quiz_answers.get(i)

                if user_answer == q["answer"]:
                    st.success(f"Q{i+1}: Correct — {q['answer']}")
                else:
                    st.error(
                        f"Q{i+1}: Your answer: {user_answer} | "
                        f"Correct answer: {q['answer']}"
                    )

                st.write(q["explanation"])

            if st.button("Try Another Quiz"):
                st.session_state.quiz_questions = None
                st.session_state.quiz_answers = {}
                st.session_state.quiz_submitted = False
                st.rerun()

# ---------------- FOOTER ----------------

st.divider()

st.markdown("""
<div style="text-align:center; padding:20px;">
<h3>📚 StudyMate AI</h3>
<p>Built for the Prompt Engineering Workshop</p>
</div>
""", unsafe_allow_html=True)

st.caption(
    "AI-generated content may contain mistakes. "
    "Verify important information with trusted study material."
)
