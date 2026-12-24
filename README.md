# NLP coursework

My assignments from the natural language processing course at the University of Petra: a study adviser chatbot in English and Arabic, and a small regular expression text cleaner.

## بالعربي
هذا عملي في مساق معالجة اللغات الطبيعية في جامعة البترا.
فيه بوت دردشة (Petra) يساعد الطالب بالعربي والإنجليزي، بطريقتين: أنماط Regex، وTF-IDF مع Cosine Similarity.
وفيه أيضا تمرين تنظيف النصوص من الروابط والإيميلات وأرقام الهواتف باستخدام التعابير النمطية.

## What is here

| Folder | Content |
|---|---|
| `petra-chatbot/petra_rules.py` | Petra-II: 45+ regex patterns and responses on top of NLTK's `Chat` |
| `petra-chatbot/petra_retrieval.py` | Petra-III: TF-IDF and cosine similarity over a short list of keyword lines |
| `petra-chatbot/wordnet_and_fasttext.ipynb` | Wu-Palmer similarity in WordNet, and Arabic FastText similarity and analogy |
| `regex-text-cleaning/` | Find and remove URLs, e-mail addresses and phone numbers |

## How the chatbots work

Petra-II tries each pattern in order and answers with a random reply from the first one that matches. The last pattern catches everything else.

Petra-III turns each of its eight keyword lines into a TF-IDF vector, does the same to the question, and returns the answer of the closest line. Below a similarity of 0.2 it says it does not understand.

## Results

I wrote a short list of questions with the answer I expect (`test_questions.tsv` for the rules, a dictionary in `evaluate.py` for retrieval) and ran both versions on it.

| Bot | As first written | After the fixes |
|---|---|---|
| Rules (31 questions) | 25 | 31 |
| Retrieval (11 questions) | 9 | 11 |

This is a sanity test, not a benchmark. The list is tiny, and I fixed the bots while looking at what failed on it, so the right column says nothing about questions I did not think of.

What was wrong:

- `(.*) what is nlp(.*)` needs a space before "what", so typing just "what is nlp" reached the fallback. Same for "tokenization" and the Arabic "شو يعني nlp".
- `hi|hello|hey` was not limited to whole words, so "history of computers" got a greeting.
- The retrieval bot answered "what is a transformer" and "what is the weather today" with the deep learning definition, because they share "what is". It now also asks for at least one topic word it knows.

## How to run

```
pip install -r requirements.txt
python petra-chatbot/petra_rules.py        # chat with the rule bot
python petra-chatbot/petra_retrieval.py    # chat with the retrieval bot
python petra-chatbot/evaluate.py           # the table above
python regex-text-cleaning/clean_text.py regex-text-cleaning/sample.txt
python smoke_test.py
```

The scripts download the NLTK data they need on first run. The FastText cell needs `cc.ar.300.vec.gz` from [fasttext.cc](https://fasttext.cc/docs/en/crawl-vectors.html) and is skipped without it, so I did not rerun it here; the numbers quoted in the notebook are from my original run.

The instructor's name appeared in a few of my bot replies; I replaced it with "the course instructor".

## What I would improve

Both bots only know what I typed into them. I would move the questions and answers into a data file, normalise Arabic spelling (alef forms, taa marbuta) before matching, and replace TF-IDF with multilingual sentence embeddings so that a rephrased question still finds its answer. I would also write the test questions before touching the code.

## Credits

The assignments, including the idea of the Petra bots and the starting examples for the first two versions, come from the course instructor. The assignment text and the starter programs are not included. The bots use [NLTK](https://www.nltk.org/), WordNet, [scikit-learn](https://scikit-learn.org/) and the [FastText Arabic vectors](https://fasttext.cc/).
