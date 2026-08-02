"""
CodeAlpha_FAQChatbot - Task 2: Chatbot for FAQs
------------------------------------------------
Core chatbot engine:
 - Loads FAQ data (question/answer pairs) from a JSON file
 - Preprocesses text using NLTK (tokenize, lowercase, remove stopwords, lemmatize)
 - Matches the user's question to the most similar FAQ using TF-IDF + cosine similarity
 - Returns the best matching answer, or a fallback message if nothing matches well
"""

import json
import string
import os

import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def ensure_nltk_data():
    """Download required NLTK data packages if they are not already present."""
    packages = [
        ("tokenizers/punkt", "punkt"),
        ("tokenizers/punkt_tab", "punkt_tab"),
        ("corpora/stopwords", "stopwords"),
        ("corpora/wordnet", "wordnet"),
        ("corpora/omw-1.4", "omw-1.4"),
    ]
    for path, name in packages:
        try:
            nltk.data.find(path)
        except LookupError:
            nltk.download(name, quiet=True)


ensure_nltk_data()


class FAQChatbot:
    def __init__(self, data_path="faq_data.json", similarity_threshold=0.25):
        self.data_path = data_path
        self.similarity_threshold = similarity_threshold
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words("english"))

        self.faqs = self._load_faqs(data_path)
        self.questions = [item["question"] for item in self.faqs]
        self.answers = [item["answer"] for item in self.faqs]

        self.processed_questions = [self._preprocess(q) for q in self.questions]

        # Build TF-IDF vectorizer over the known FAQ questions
        self.vectorizer = TfidfVectorizer()
        self.question_vectors = self.vectorizer.fit_transform(self.processed_questions)

    def _load_faqs(self, path):
        if not os.path.exists(path):
            raise FileNotFoundError(f"FAQ data file not found: {path}")
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list) or len(data) == 0:
            raise ValueError("FAQ data file must contain a non-empty list of Q&A pairs.")
        return data

    def _preprocess(self, text: str) -> str:
        """Lowercase, remove punctuation, tokenize, remove stopwords, and lemmatize."""
        text = text.lower()
        text = text.translate(str.maketrans("", "", string.punctuation))
        tokens = word_tokenize(text)
        tokens = [
            self.lemmatizer.lemmatize(tok)
            for tok in tokens
            if tok not in self.stop_words and tok.strip() != ""
        ]
        return " ".join(tokens)

    def get_response(self, user_input: str):
        """
        Returns a tuple: (answer_text, matched_question, similarity_score)
        If no good match is found, returns a fallback message.
        """
        if not user_input or not user_input.strip():
            return "Please type a question so I can help you.", None, 0.0

        processed_input = self._preprocess(user_input)
        input_vector = self.vectorizer.transform([processed_input])

        similarities = cosine_similarity(input_vector, self.question_vectors)[0]
        best_idx = similarities.argmax()
        best_score = similarities[best_idx]

        if best_score < self.similarity_threshold:
            fallback = (
                "I'm sorry, I don't have an answer for that yet. "
                "Try rephrasing your question, or contact support at "
                "services@codealpha.tech."
            )
            return fallback, None, float(best_score)

        return self.answers[best_idx], self.questions[best_idx], float(best_score)

    def list_questions(self):
        """Utility: returns all known FAQ questions (useful for a UI suggestions list)."""
        return list(self.questions)


if __name__ == "__main__":
    # Simple command-line test / demo loop
    bot = FAQChatbot()
    print("FAQ Chatbot (type 'quit' or 'exit' to stop)")
    print("-" * 50)
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ("quit", "exit"):
            print("Bot: Goodbye!")
            break
        answer, matched_q, score = bot.get_response(user_input)
        if matched_q:
            print(f"Bot: {answer}\n     (matched: \"{matched_q}\", score: {score:.2f})")
        else:
            print(f"Bot: {answer}")
