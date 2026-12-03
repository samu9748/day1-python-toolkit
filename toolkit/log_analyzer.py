import re
from collections import Counter

PATTERN = re.compile(r'"level": "(\w+)"')


def analyze(path="app.log"):
    levels = Counter()
    with open(path, encoding="utf-8") as f:
        for line in f:
            m = PATTERN.search(line)
            if m:
                levels[m.group(1)] += 1
    return dict(levels)