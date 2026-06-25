from collections import Counter
import re

def count_words(filename):
    with open(filename, encoding="utf-8") as f:
        words = re.findall(r"\w+", f.read().lower())
    return dict(Counter(words))