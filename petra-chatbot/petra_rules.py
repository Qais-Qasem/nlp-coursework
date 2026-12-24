"""Petra-II: a rule based study adviser (regular expressions + NLTK's Chat), English and Arabic.

Run:  python petra_rules.py
"""
import re
import sys

from nltk.chat.util import Chat, reflections

advisor_patterns = [
    # --- Greetings (English) ---
    (r'hi|hello|hey', ['Hello! How can I help you with your AI studies?', 'Hey there! Ready to learn?']),
    (r'how are you', ['I am just a bot, but I am ready to help!', 'I am functioning perfectly, thank you.']),
    (r'(.*) your name?', ['I am Petra-Advisor, your AI study companion.', 'My name is Petra-Advisor.']),
    
    # --- Greetings (Arabic) ---
    (r'مرحبا|اهلين|سلام|هلا', ['أهلا وسهلا! كيف يمكنني مساعدتك في دراستك؟', 'مرحبا بك! اسألني عن معالجة اللغات الطبيعية.']),
    (r'كيفك|كيف حالك|شلونك', ['أنا بخير، شكرا لسؤالك!', 'تمام، الحمد لله. جاهز للمساعدة.']),
    (r'شو اسمك|ما اسمك|اسمك', ['اسمي بترا-أدفايزر، مستشارك الدراسي الذكي.', 'أنا بوت للمساعدة في مواد الذكاء الاصطناعي.']),
    (r'صباح الخير', ['صباح النور والسرور!', 'يسعد صباحك.']),
    (r'مساء الخير', ['مساء الورد!', 'يسعد مساك.']),

    # --- NLP Technical Concepts (English) ---
    (r'(.*) nlp prerequisite(.*)', ['To study NLP, you should know Python, Basic Probability, and Linear Algebra.']),
    (r'(.*) what is nlp(.*)', ['NLP (Natural Language Processing) is about computers understanding human language.']),
    (r'(.*) tokenization(.*)', ['Tokenization is splitting text into words or sentences. It is a fundamental step.']),
    (r'(.*) stemming(.*)', ['Stemming is reducing words to their root form (e.g., running -> run).']),
    (r'(.*) lemmatization(.*)', ['Lemmatization maps words to their dictionary form (lemma), considering context.']),
    (r'(.*) stop words(.*)', ['Stop words are common words (the, is, at) often removed to focus on meaning.']),
    (r'(.*) regex|regular expression(.*)', ['Regular expressions are patterns used to match character combinations in strings.']),
    (r'(.*) bag of words(.*)', ['Bag of Words (BoW) is a representation of text that describes the occurrence of words within a document.']),
    (r'(.*) tf-idf(.*)', ['TF-IDF stands for Term Frequency-Inverse Document Frequency. It reflects how important a word is.']),
    (r'(.*) word embedding(.*)', ['Word embeddings are vector representations of words (e.g., Word2Vec, GloVe).']),

    # --- NLP Technical Concepts (Arabic) ---
    (r'(.*) شو يعني nlp|ما هو nlp', ['معالجة اللغات الطبيعية هي مجال يجمع بين الذكاء الاصطناعي واللغويات.']),
    (r'(.*) التوكنايزيشن|التقطيع', ['التوكنايزيشن هو عملية تقسيم النص إلى كلمات أو جمل صغيرة.']),
    (r'(.*) الستيمينغ|التجذير', ['الستيمينغ هو إرجاع الكلمة إلى أصلها (جذرها) بحذف الزوائد.']),
    (r'(.*) الليماتايزيشن', ['الليماتايزيشن هو إرجاع الكلمة إلى أصلها اللغوي الصحيح بناءً على السياق.']),

    # --- Deep Learning Concepts (English) ---
    (r'(.*) dl prerequisite(.*)', ['For Deep Learning, you need Calculus, Linear Algebra, and Python (PyTorch/TensorFlow).']),
    (r'(.*) what is deep learning(.*)', ['Deep Learning is a subset of ML based on artificial neural networks.']),
    (r'(.*) neural network(.*)', ['A Neural Network mimics the human brain to recognize patterns in data.']),
    (r'(.*) activation function(.*)', ['Activation functions (like ReLU, Sigmoid) decide if a neuron should fire.']),
    (r'(.*) backpropagation(.*)', ['Backpropagation is the algorithm used to train networks by updating weights to minimize error.']),
    (r'(.*) cnn|convolutional(.*)', ['CNNs are deep learning models particularly effective for image processing.']),
    (r'(.*) rnn|recurrent(.*)', ['RNNs are used for sequential data like time series or natural language.']),
    (r'(.*) transformer(.*)', ['Transformers are the architecture behind modern NLP (like BERT and GPT).']),

    # --- Deep Learning Concepts (Arabic) ---
    (r'(.*) شو يعني deep learning|التعلم العميق', ['التعلم العميق هو فرع من تعلم الآلة يعتمد على الشبكات العصبية الاصطناعية.']),
    (r'(.*) الشبكات العصبية', ['الشبكات العصبية هي أنظمة حاسوبية مستوحاة من الدماغ البشري.']),

    # --- Course & General Info (English) ---
    (r'(.*) instructor|professor(.*)', ['Your course instructor is the best person to ask. Check their office hours.']),
    (r'(.*) assignment(.*)', ['Assignments are crucial. Do you need help with Assignment 1 or 2?']),
    (r'(.*) exam(.*)', ['Focus on lecture notes and assignments for the exam. Good luck!']),
    (r'(.*) python(.*)', ['Python is the primary language for AI. Libraries: NLTK, Spacy, PyTorch.']),
    (r'(.*) help(.*)', ['I can help with NLP, DL, and course info. Try asking "what is nlp" or "كيفك".']),

    # --- Course & General Info (Arabic) ---
    (r'(.*) الدكتور|المدرس', ['مدرس المساق هو أفضل من تسأله، راجع الساعات المكتبية.']),
    (r'(.*) الواجب|الوظيفة', ['تأكد من تسليم الواجبات في وقتها! هل تحتاج مساعدة؟']),
    (r'(.*) الامتحان', ['ادرس جيداً من الملاحظات والواجبات. بالتوفيق!']),

    # --- Polite Expressions (Bilingual) ---
    (r'shukran|thanks|thank you', ['You are welcome!', 'Anytime!', 'Afwan!']),
    (r'شكرا|يعطيك العافية|يسلمو', ['عفوا!', 'الله يعافيك!', 'أهلا وسهلا.']),
    (r'bye|quit|exit', ['Goodbye! Have a nice day.', 'See you later!']),
    (r'مع السلامة|باي|خروج', ['مع السلامة!', 'إلى اللقاء!', 'باي باي.']),

    # --- Fallback ---
    (r'(.*)', ['That is interesting, tell me more.', 'I am not sure I understand. Can you rephrase?', 'Please ask about NLP or DL.'])
]

# The list above is as I wrote it for the assignment. NLTK matches each pattern from the first
# character, so "(.*) what is nlp(.*)" needs a space before "what": typing "what is nlp" fell through
# to the fallback. A bare "|" also split patterns in unintended places, and "hi" matched "history".
# fix_patterns() repairs all three without changing the list.
def fix_patterns(patterns):
    fixed = []
    for pattern, responses in patterns[:-1]:
        anywhere = pattern.startswith("(.*) ")
        body = pattern.removeprefix("(.*) ").removesuffix("(.*)")
        start = r".*?\b" if anywhere else ""
        fixed.append((start + "(?:" + body + r")(?:e?s)?(?!\w)", responses))
    return fixed + [patterns[-1]]   # the last one is the catch-all


FIXED_PATTERNS = fix_patterns(advisor_patterns)
EXIT_WORDS = {"quit", "exit", "bye", "باي", "مع السلامة"}


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    chat = Chat(FIXED_PATTERNS, reflections)
    print("Petra-Advisor. Ask about NLP or deep learning, in English or Arabic. Type 'quit' to leave.")
    print("مرحبا بك في بترا أدفايزر")
    while True:
        try:
            text = input("You: ").strip()
        except EOFError:
            break
        if text.lower() in EXIT_WORDS:
            print("Petra-Advisor: Goodbye! / مع السلامة!")
            break
        print("Petra-Advisor:", chat.respond(text))


if __name__ == "__main__":
    main()
