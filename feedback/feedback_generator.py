class FeedbackGenerator:
    def generate(self, scores):
        feedback = []

        for category, value in scores.items():
            if value >= 8:
                feedback.append(f"{category}: Strong performance.")
            elif value >= 6:
                feedback.append(f"{category}: Adequate but can be improved.")
            else:
                feedback.append(f"{category}: Needs more depth.")

        return "\n".join(feedback)
