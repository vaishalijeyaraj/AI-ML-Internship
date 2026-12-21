"""Keyword retrieval: scores chunks by the exact words they share with the question."""
import re

from rank_bm25 import BM25Okapi

STOPWORDS = set("a an and are as at be by do does for from how in is it of on or the to "
                "what when which who with".split())


def tokenize(text):
    return [w for w in re.findall(r"\w+", text.lower()) if w not in STOPWORDS]


class BM25Retriever:
    def __init__(self, col):
        # Index the very same chunks that vector search uses
        got = col.get(include=["documents", "metadatas"])
        rows = sorted(zip(got["metadatas"], got["documents"]), key=lambda r: r[0]["chunk_index"])
        self.docs = [doc for _, doc in rows]
        self.index = BM25Okapi([tokenize(d) for d in self.docs])

    def search(self, question, k=10):
        words = tokenize(question)
        scores = self.index.get_scores(words)
        best = sorted(range(len(self.docs)), key=lambda i: scores[i], reverse=True)[:k]
        return [self.docs[i] for i in best if scores[i] > 0]
