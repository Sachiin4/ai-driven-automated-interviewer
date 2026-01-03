import re

class Scorer:
    def __init__(self, responses_text: str):
        self.text = responses_text.lower()

    def _count_keywords(self, keywords):
        count = 0
        for word in keywords:
            count += self.text.count(word)
        return count

    def score(self):
        scores = {}

        # -------- Technical Depth --------
        technical_keywords = [
            "model", "training", "api", "database",
            "accuracy", "algorithm", "framework"
        ]
        tech_count = self._count_keywords(technical_keywords)
        scores["Technical Depth"] = min(10, 5 + tech_count)

        # -------- Clarity --------
        sentences = re.split(r'[.!?]', self.text)
        avg_length = sum(len(s.split()) for s in sentences if s.strip()) / max(1, len(sentences))
        scores["Clarity"] = 8 if avg_length < 20 else 6

        # -------- Originality --------
        originality_keywords = ["custom", "optimized", "designed", "improved"]
        orig_count = self._count_keywords(originality_keywords)
        scores["Originality"] = 6 + orig_count if orig_count > 0 else 6

        # -------- Understanding --------
        understanding_keywords = ["because", "why", "reason", "tradeoff"]
        understand_count = self._count_keywords(understanding_keywords)
        scores["Understanding"] = min(10, 6 + understand_count)

        return scores
