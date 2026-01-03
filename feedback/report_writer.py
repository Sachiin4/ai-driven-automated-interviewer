from datetime import datetime

class ReportWriter:
    def write_report(
        self,
        topics,
        initial_questions,
        followup_questions,
        scores,
        feedback
    ):
        report_lines = []

        report_lines.append("AI-Driven Interviewer – Evaluation Report")
        report_lines.append("-" * 50)
        report_lines.append(f"Generated On: {datetime.now()}")
        report_lines.append("")

        report_lines.append("Detected Topics:")
        for topic in topics:
            report_lines.append(f"- {topic}")

        report_lines.append("\nInitial Interview Questions:")
        for q in initial_questions:
            report_lines.append(f"- {q}")

        report_lines.append("\nAdaptive Follow-up Questions:")
        for fq in followup_questions:
            report_lines.append(f"- {fq}")

        report_lines.append("\nScores:")
        for metric, value in scores.items():
            report_lines.append(f"{metric}: {value}/10")

        report_lines.append("\nFinal Feedback:")
        report_lines.append(feedback)

        with open("final_report.txt", "w") as f:
            f.write("\n".join(report_lines))
