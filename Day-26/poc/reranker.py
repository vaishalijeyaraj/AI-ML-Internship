"""Cross-encoder: reads the question and a chunk TOGETHER and scores the match."""
MODEL = "cross-encoder/ms-marco-MiniLM-L-6-v2"
_model = None


def get_model():
    global _model
    if _model is None:
        from sentence_transformers import CrossEncoder
        _model = CrossEncoder(MODEL)
    return _model


def rerank(question, chunks, top_k=3):
    scores = get_model().predict([(question, c) for c in chunks])
    order = sorted(range(len(chunks)), key=lambda i: scores[i], reverse=True)
    return [chunks[i] for i in order[:top_k]]
