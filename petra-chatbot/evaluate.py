"""Sanity test for both bots on the hand-written questions in test_questions.tsv.

Run:  python evaluate.py
"""
import csv
import re
import sys
from pathlib import Path

from petra_retrieval import PetraBot, answers
from petra_rules import FIXED_PATTERNS, advisor_patterns

sys.stdout.reconfigure(encoding="utf-8")

# one name per pattern, in the same order as advisor_patterns
TOPICS = """greeting_en how_are_you name_en greeting_ar how_are_you_ar name_ar morning evening
nlp_prerequisites what_is_nlp tokenization stemming lemmatization stop_words regex bag_of_words tf_idf embeddings
what_is_nlp_ar tokenization_ar stemming_ar lemmatization_ar
dl_prerequisites what_is_dl neural_network activation backpropagation cnn rnn transformer
what_is_dl_ar neural_network_ar
instructor assignment exam python help instructor_ar assignment_ar exam_ar
thanks_en thanks_ar bye_en bye_ar fallback""".split()
assert len(TOPICS) == len(advisor_patterns)

with open(Path(__file__).with_name("test_questions.tsv"), encoding="utf-8") as f:
    tests = list(csv.DictReader(f, delimiter="\t"))


def matched_topic(patterns, text):
    for topic, (pattern, _) in zip(TOPICS, patterns):
        if re.match(pattern, text, re.IGNORECASE):
            return topic


for label, patterns in [("rules, as first written", advisor_patterns), ("rules, fixed", FIXED_PATTERNS)]:
    wrong = [(t["question"], matched_topic(patterns, t["question"])) for t in tests if matched_topic(patterns, t["question"]) != t["topic"]]
    print(f"{label}: {len(tests) - len(wrong)}/{len(tests)} questions reach the right rule")
    for question, got in wrong:
        print(f"    {question!r} -> {got}")

# The retrieval bot only knows a few English topics, so it gets its own short list:
# question -> index of the expected answer (None = it should say it does not understand)
RETRIEVAL = {
    "hello": 0, "what is nlp": 1, "define natural language processing": 1, "nlp prerequisites": 2,
    "who teaches the nlp course": 3, "what is deep learning": 4, "deep learning requirements": 5,
    "study tips for exams": 6, "goodbye": 7, "what is the weather today": None, "what is a transformer": None,
}
for label, bot in [("retrieval, as first written", PetraBot(require_topic_word=False)), ("retrieval, fixed", PetraBot())]:
    wrong = [q for q, i in RETRIEVAL.items()
             if (bot.get_response(q) != answers[i] if i is not None else not bot.get_response(q).startswith("I'm sorry"))]
    print(f"{label}: {len(RETRIEVAL) - len(wrong)}/{len(RETRIEVAL)} correct")
    for q in wrong:
        print(f"    {q!r} -> {bot.get_response(q)}")
