"""Find and remove URLs, e-mail addresses and "Tel:" numbers with regular expressions.

Run:  python clean_text.py sample.txt
"""
import re
import sys

PATTERNS = {
    # scheme, host, optional path. It may not end on a dot, so the full stop of a sentence stays.
    "url": r"https?://[a-zA-Z0-9.-]+(?:/[a-zA-Z0-9._~%/-]*)?(?<!\.)",
    # name@domain.tld
    "email": r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
    # "Tel:" or "tel:" followed by digits
    "tel": r"[Tt]el:\d+",
}


def find(kind, text):
    return re.findall(PATTERNS[kind], text)


def remove(kind, text):
    return re.sub(PATTERNS[kind], "", text)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    path = sys.argv[1] if len(sys.argv) > 1 else "sample.txt"
    with open(path, encoding="utf-8") as f:
        text = f.read()
    for kind in PATTERNS:
        print(f"{kind}: {find(kind, text)}")
    for kind in PATTERNS:
        text = remove(kind, text)
    print("-" * 40)
    print(text)
