import re
from collections import Counter

STOPWORDS = set("""
a an and are as at be been being by for from has have he her hers him his i in into is it its
of on or our she that the their them then there these they this to was we were what when where
which who will with would you your using use used based also can may study paper research
""".split())

def clean_text(text):
    return re.sub(r"\s+", " ", text).strip()

def split_sentences(text):
    text = clean_text(text)
    return re.split(r"(?<=[.!?])\s+(?=[A-Z0-9])", text)

def summarize(text, max_sentences=7):
    sentences = [s.strip() for s in split_sentences(text) if len(s.split()) >= 8]
    if not sentences:
        return "Not enough readable text was found to create a summary."
    words = re.findall(r"\b[a-zA-Z]{3,}\b", text.lower())
    freq = Counter(w for w in words if w not in STOPWORDS)
    if not freq:
        return "Not enough meaningful text was found to create a summary."
    max_freq = max(freq.values())
    scores = {}
    for i, sentence in enumerate(sentences):
        tokens = re.findall(r"\b[a-zA-Z]{3,}\b", sentence.lower())
        scores[i] = sum(freq[t] / max_freq for t in tokens if t in freq) / max(len(tokens), 1)
    chosen = sorted(sorted(scores, key=scores.get, reverse=True)[:max_sentences])
    return " ".join(sentences[i] for i in chosen)

def find_section(text, labels):
    lines = [re.sub(r"\s+", " ", line).strip() for line in text.splitlines()]
    lines = [line for line in lines if line]
    start = None
    for i, line in enumerate(lines):
        normalized = line.lower().strip(" .:-")
        if any(normalized == label or normalized.startswith(label + " ") for label in labels):
            start = i + 1
            break
    if start is None:
        return ""
    collected = []
    stop_labels = ["abstract", "introduction", "related work", "literature review",
                   "methodology", "methods", "results", "findings", "discussion",
                   "conclusion", "references", "acknowledgement"]
    for line in lines[start:]:
        low = line.lower().strip(" .:-")
        if any(low == x or low.startswith(x + " ") for x in stop_labels):
            break
        collected.append(line)
        if len(" ".join(collected).split()) > 170:
            break
    return " ".join(collected)

def keywords(text, limit=10):
    words = re.findall(r"\b[a-zA-Z]{3,}\b", text.lower())
    counts = Counter(w for w in words if w not in STOPWORDS)
    return [w for w, _ in counts.most_common(limit)]

def analyze_document(text):
    sentences = [s for s in split_sentences(text) if s.strip()]
    return {
        "summary": summarize(text),
        "objectives": find_section(text, ["objectives", "research objectives", "aim"]),
        "problem": find_section(text, ["problem statement", "research problem"]),
        "methodology": find_section(text, ["methodology", "methods", "materials and methods"]),
        "findings": find_section(text, ["results", "findings", "results and discussion"]),
        "conclusion": find_section(text, ["conclusion", "conclusions"]),
        "keywords": keywords(text),
        "sentence_count": len(sentences)
    }
