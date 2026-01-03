import streamlit as st

from nlp.content_analyzer import ContentAnalyzer
from questions.question_generator import QuestionGenerator
from evaluation.scorer import Scorer
from feedback.feedback_generator import FeedbackGenerator
from feedback.report_writer import ReportWriter

st.set_page_config(page_title="AI Interviewer", layout="centered")

st.title("AI-Driven Automated Interviewer")
st.write("Prototype demo using simulated presentation and responses.")

if st.button("Run Interview Evaluation"):

    # Load data
    with open("data/presentation.txt") as f:
        presentation_text = f.read()

    with open("data/responses.txt") as f:
        responses = f.readlines()

    # Analyze content
    analyzer = ContentAnalyzer(presentation_text)
    topics = analyzer.detect_topics()

    st.subheader("Detected Topics")
    for t in topics:
        st.write(f"- {t}")

    # Generate questions
    question_gen = QuestionGenerator(topics)
    initial_questions = question_gen.generate_initial_questions()

    st.subheader("Initial Interview Questions")
    for q in initial_questions:
        st.write(f"- {q}")

    followups = []
    for r in responses:
        followups.extend(question_gen.generate_follow_up_questions(r))

    st.subheader("Adaptive Follow-up Questions")
    for fq in followups:
        st.write(f"- {fq}")

    # Scoring
    scorer = Scorer(" ".join(responses))
    scores = scorer.score()

    st.subheader("Scores")
    for k, v in scores.items():
        st.write(f"{k}: {v}/10")

    # Feedback
    feedback_gen = FeedbackGenerator()
    feedback = feedback_gen.generate(scores)

    st.subheader("Final Feedback")
    st.text(feedback)

    # Report
    writer = ReportWriter()
    writer.write_report(
        topics=topics,
        initial_questions=initial_questions,
        followup_questions=followups,
        scores=scores,
        feedback=feedback
    )

    st.success("Evaluation complete. Report saved as final_report.txt")
