import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def make_chunks(text, chunk_words=130, overlap=25):
    words = text.split()
    chunks = []
    step = max(1, chunk_words - overlap)
    for start in range(0, len(words), step):
        chunk = " ".join(words[start:start + chunk_words])
        if len(chunk.split()) >= 15:
            chunks.append(chunk)
    return chunks

def answer_question(text, question, top_k=3):
    chunks = make_chunks(text)
    if not chunks:
        return "No readable document text is available.", []
    try:
        vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        matrix = vectorizer.fit_transform(chunks + [question])
        scores = cosine_similarity(matrix[-1], matrix[:-1]).flatten()
        ranked = scores.argsort()[::-1][:top_k]
        evidence = [chunks[i] for i in ranked if scores[i] > 0]
    except ValueError:
        evidence = []
    if not evidence:
        return ("I could not find a closely matching passage. Try using important terms "
                "from the paper, or ask about its objective, method, results or conclusion."), []
    answer = ("The most relevant information in the uploaded paper is:\n\n" +
              "\n\n".join(evidence[:2]))
    return answer, evidence
