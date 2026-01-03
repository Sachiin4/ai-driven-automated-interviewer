import re
from collections import Counter

class ContentAnalyzer:
    def __init__(self, text: str):
        self.text = text.lower()

    def extract_keywords(self):
        words = re.findall(r'\b[a-z]{4,}\b', self.text)
        stopwords = {
            "this", "that", "been", "used", "into",
            "from", "were", "using", "have", "with"
        }
        keywords = [w for w in words if w not in stopwords]
        return Counter(keywords).most_common(10)

    def detect_topics(self):
        topic_map = {
            "Machine Learning": ["model", "training", "accuracy", "prediction"],
            "Backend": ["api", "flask", "server", "backend"],
            "Architecture": ["design", "architecture", "structure"]
        }

        detected = []
        for topic, terms in topic_map.items():
            if any(term in self.text for term in terms):
                detected.append(topic)

        return detected