"""Petra-III: answers by TF-IDF + cosine similarity against a small list of keyword lines.

Run:  python petra_retrieval.py
"""
import nltk
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

for package in ("punkt", "punkt_tab"):
    nltk.download(package, quiet=True)

corpus_pairs = [
    ("hello hi hey greetings", 
     "Hello! I am Petra III, your AI Student Adviser."),
    
    # Q1: Definition
    ("what is nlp natural language processing definition meaning", 
     "NLP is a field of AI focusing on the interaction between computers and human language."),
    
    # Q2: Prerequisites (Distinct keywords)
    ("what are the prerequisites for nlp requirements course need", 
     "To take NLP, you should have a strong background in Python, Probability, and Linear Algebra."),
    
    ("who teaches the nlp course professor instructor", 
     "The NLP course is taught by your course instructor; the syllabus lists the office hours."),
    
    ("what is deep learning dl definition", 
     "Deep Learning is a subset of Machine Learning based on artificial neural networks."),
    
    ("what are deep learning prerequisites requirements need", 
     "For Deep Learning, you need Calculus, Linear Algebra, and proficiency in Python (PyTorch/TensorFlow)."),
    
    ("how can i prepare for exams study tips", 
     "Review your lecture notes, understand the math behind the models, and practice coding assignments."),
    
    ("bye quit exit goodbye", 
     "Goodbye! Good luck with your studies.")
]

questions = [q for q, a in corpus_pairs]
answers = [a for q, a in corpus_pairs]


# Words that carry no topic. In my first version "what is a transformer" got the deep learning
# answer just because both contain "what is". All words are still used for matching, but now the
# question must also contain at least one topic word the bot has seen.
QUESTION_WORDS = {"what", "is", "are", "a", "an", "the", "of", "for", "to", "in", "how", "can", "i", "do", "does"}


class PetraBot:
    def __init__(self, require_topic_word=True):
        self.require_topic_word = require_topic_word
        # Initialize Vectorizer
        self.vectorizer = TfidfVectorizer(
            tokenizer=self.clean_text,
            token_pattern=None
        )
        # Train on questions only
        self.tfidf_matrix = self.vectorizer.fit_transform(questions)
        
    def clean_text(self, text):
        # Normalize text
        tokens = word_tokenize(text.lower())
        
        return [t for t in tokens if t.isalnum()]

    def get_response(self, user_input):
        # Check empty input
        if not user_input.strip():
            return "Please type something."

        # Vectorize user input
        user_vec = self.vectorizer.transform([user_input])
        
        # Calculate Cosine Similarity
        similarities = cosine_similarity(user_vec, self.tfidf_matrix)
        
        # Find best match
        best_idx = similarities.argmax()
        best_score = similarities[0, best_idx]
        
        # Confidence Threshold
        known = set(self.clean_text(user_input)) & set(self.vectorizer.vocabulary_)
        if best_score < 0.2 or (self.require_topic_word and not known - QUESTION_WORDS):
            return "I'm sorry, I don't understand. Try asking about 'NLP prerequisites' or 'Deep Learning'."
        
        return answers[best_idx]


def main():
    bot = PetraBot()
    print("Petra III, AI student adviser. Type 'quit' to leave.")
    while True:
        try:
            text = input("You: ").strip()
        except EOFError:
            break
        if text.lower() in ("exit", "quit", "bye"):
            print("Petra: Goodbye!")
            break
        print("Petra:", bot.get_response(text))


if __name__ == "__main__":
    main()
