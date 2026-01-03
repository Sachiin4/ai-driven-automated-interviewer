class QuestionGenerator:
    def __init__(self, topics):
        self.topics = topics

    def generate_initial_questions(self):
        questions = []

        if "Machine Learning" in self.topics:
            questions.append(
                "Can you explain how you trained your machine learning model?"
            )

        if "Backend" in self.topics:
            questions.append(
                "How does your backend API handle requests?"
            )

        if not questions:
            questions.append(
                "Can you briefly explain your project?"
            )

        return questions

    def generate_follow_up_questions(self, response_text):
        response_text = response_text.lower()
        follow_ups = []

        if "accuracy" in response_text:
            follow_ups.append(
                "Why did you choose accuracy over other evaluation metrics?"
            )

        if "random forest" in response_text or "model" in response_text:
            follow_ups.append(
                "Did you try any other models before selecting this one?"
            )

        if "flask" in response_text:
            follow_ups.append(
                "How does Flask handle scalability for larger systems?"
            )

        if not follow_ups:
            follow_ups.append(
                "Can you go deeper into your implementation details?"
            )

        return follow_ups
