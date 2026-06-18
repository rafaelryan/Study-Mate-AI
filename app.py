import os
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv

from utils.pdf_reader import extract_text

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")

st.set_page_config(
    page_title="StudyMate AI",
    page_icon="📚",
    layout="wide"
)

st.markdown("""
<style>

.block-container {
    padding-top: 2rem;
}

.stButton > button {
    width: 100%;
    border-radius: 12px;
    height: 3em;
    font-weight: bold;
}

.stDownloadButton > button {
    width: 100%;
    border-radius: 12px;
}

.stats-box {
    padding: 15px;
    border-radius: 10px;
    text-align: center;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<h1 style='text-align:center;color:#4F46E5;'>
StudyMate AI
</h1>

<h4 style='text-align:center;'>
AI-Powered Personalized Learning Assistant
</h4>
""", unsafe_allow_html=True)

st.markdown("---")

with st.sidebar:

    st.title("StudyMate AI")

    st.info("""
    Features

    • Notes Summary

    • Quiz Generator

    • Flashcards

    • Question Answering

    • Study Planner
    """)

col1, col2 = st.columns(2)

with col1:
    st.info("""
    Smart Summary

    Generate concise summaries from lengthy notes.
    """)

with col2:
    st.info("""
    Quiz Generator

    Create Easy, Medium, and Hard quizzes instantly.
    """)

col3, col4 = st.columns(2)

with col3:
    st.info("""
    Flashcards

    Convert notes into revision cards.
    """)

with col4:
    st.info("""
    Study Planner

    Generate a 7-Day study schedule.
    """)

st.markdown("---")

uploaded_file = st.file_uploader(
    "Upload PDF Notes",
    type=["pdf"]
)

if uploaded_file:

    notes_text = extract_text(uploaded_file)

    st.success("PDF uploaded successfully")

    word_count = len(notes_text.split())
    char_count = len(notes_text)

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Words", word_count)

    with col2:
        st.metric("Characters", char_count)

    st.markdown("---")

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Summary",
        "Quiz",
        "Flashcards",
        "Ask AI",
        "Study Plan"
    ])

    with tab1:

        if st.button("Generate Summary"):

            with st.spinner("Generating summary..."):

                prompt = f"""
                Summarize the following notes in simple language.

                Notes:
                {notes_text}
                """

                response = model.generate_content(prompt)

                st.success("Summary generated")

                with st.expander("View Summary", expanded=True):
                    st.write(response.text)

                st.download_button(
                    "Download Summary",
                    response.text,
                    file_name="summary.txt"
                )

    with tab2:

        difficulty = st.selectbox(
            "Select Difficulty",
            ["Easy", "Medium", "Hard"]
        )

        if st.button("Generate Quiz"):

            with st.spinner("Generating quiz..."):

                prompt = f"""
                Generate 10 MCQs.

                Difficulty: {difficulty}

                Notes:
                {notes_text}

                Include answers at the end.
                """

                response = model.generate_content(prompt)

                st.success("Quiz generated")

                with st.expander("View Quiz", expanded=True):
                    st.write(response.text)

                st.download_button(
                    "Download Quiz",
                    response.text,
                    file_name="quiz.txt"
                )

    with tab3:

        if st.button("Generate Flashcards"):

            with st.spinner("Generating flashcards..."):

                prompt = f"""
                Create flashcards.

                Format:

                Question:
                Answer:

                Notes:
                {notes_text}
                """

                response = model.generate_content(prompt)

                st.success("Flashcards generated")

                with st.expander("View Flashcards", expanded=True):
                    st.write(response.text)

                st.download_button(
                    "Download Flashcards",
                    response.text,
                    file_name="flashcards.txt"
                )

    with tab4:

        question = st.text_input(
            "Enter your question"
        )

        if st.button("Get Answer"):

            with st.spinner("Generating answer..."):

                prompt = f"""
                Use the notes below to answer.

                Notes:
                {notes_text}

                Question:
                {question}
                """

                response = model.generate_content(prompt)

                st.success("Answer generated")

                with st.expander("View Answer", expanded=True):
                    st.write(response.text)

    with tab5:

        if st.button("Generate Study Plan"):

            with st.spinner("Generating study plan..."):

                prompt = f"""
                Create a practical 7-day study plan using these notes.

                Notes:
                {notes_text}
                """

                response = model.generate_content(prompt)

                st.success("Study plan generated")

                with st.expander("View Study Plan", expanded=True):
                    st.write(response.text)

                st.download_button(
                    "Download Study Plan",
                    response.text,
                    file_name="study_plan.txt"
                )

st.markdown("---")

st.markdown(
    """
    <center>
    Built with Streamlit and Gemini AI
    </center>
    """,
    unsafe_allow_html=True
)