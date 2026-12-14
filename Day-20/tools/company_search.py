import math
import re
from collections import Counter

from tools.file_reader import DATA_FOLDER

COMPANY_FOLDER = DATA_FOLDER / "company"
# Common words that say nothing about the topic
STOPWORDS = set(
    "a an and are be can company do does for from get how i in is it many me my of on "
    "or our policy the there to we what when which who will with you your".split()
)


def _words(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    # Treat "days" and "day" as the same word
    return [w[:-1] if len(w) > 3 and w.endswith("s") else w
            for w in words if w not in STOPWORDS]


def _load_passages():
    passages = []
    for path in sorted(COMPANY_FOLDER.glob("*.md")):
        title = ""
        for block in path.read_text(encoding="utf-8").split("\n\n"):
            block = block.strip()
            if block.startswith("#"):
                title = block.lstrip("# ")
            elif block:
                # The title is searched too, so "leave" finds the leave policy
                passages.append((path.name, block, Counter(_words(f"{title} {block}"))))
    return passages


def company_search(query):
    if not isinstance(query, str) or not query.strip() or len(query) > 200:
        return {"ok": False, "error": "A search query of up to 200 characters is required"}
    try:
        passages = _load_passages()
    except (OSError, UnicodeDecodeError):
        return {"ok": False, "error": "Could not read the company documents"}
    if not passages:
        return {"ok": False, "error": "No company documents found"}

    terms = set(_words(query))
    scored = []
    for file_name, text, counts in passages:
        score = 0.0
        for term in terms:
            if counts[term]:
                # A word found in few passages is worth more
                found_in = sum(1 for p in passages if p[2][term])
                rarity = math.log(1 + len(passages) / found_in)
                score += rarity * counts[term] / (counts[term] + 1)
        if score > 0:
            scored.append((score, file_name, text))

    if not scored:
        return {"ok": False, "error": "Nothing in the company documents matches"}
    scored.sort(reverse=True)
    return {"ok": True, "result": [
        {"source": file_name, "passage": text} for _, file_name, text in scored[:3]
    ]}
