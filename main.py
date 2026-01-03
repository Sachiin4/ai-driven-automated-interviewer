from nlp.content_analyzer import ContentAnalyzer
from questions.question_generator import QuestionGenerator
from evaluation.scorer import Scorer
from feedback.feedback_generator import FeedbackGenerator
from feedback.report_writer import ReportWriter

# -----------------------------
# Load presentation content
# -----------------------------
with open("data/presentation.txt", "r") as f:
    presentation_text = f.read()

analyzer = ContentAnalyzer(presentation_text)
keywords = analyzer.extract_keywords()
topics = analyzer.detect_topics()

print("\nDetected Topics:", topics)
print("Top Keywords:", keywords)

# -----------------------------
# Generate initial questions
# -----------------------------
question_gen = QuestionGenerator(topics)
initial_questions = question_gen.generate_initial_questions()

print("\nInitial Interview Questions:")
for q in initial_questions:
    print("-", q)

# -----------------------------
# Load student responses
# -----------------------------
with open("data/responses.txt", "r") as f:
    responses = f.readlines()

# -----------------------------
# Generate follow-up questions
# -----------------------------
all_followups = []

print("\nAdaptive Follow-up Questions:")
for response in responses:
    followups = question_gen.generate_follow_up_questions(response)
    for fq in followups:
        print("-", fq)
        all_followups.append(fq)

# -----------------------------
# Score responses
# -----------------------------
responses_text = " ".join(responses)
scorer = Scorer(responses_text)
scores = scorer.score()

print("\nScores:")
for k, v in scores.items():
    print(f"{k}: {v}/10")

# -----------------------------
# Generate feedback
# -----------------------------
feedback_gen = FeedbackGenerator()
feedback = feedback_gen.generate(scores)

print("\nFinal Feedback:")
print(feedback)

# -----------------------------
# Write final report
# -----------------------------
report_writer = ReportWriter()
report_writer.write_report(
    topics=topics,
    initial_questions=initial_questions,
    followup_questions=all_followups,
    scores=scores,
    feedback=feedback
)

print("\nFinal report saved as final_report.txt")
