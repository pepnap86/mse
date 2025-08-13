import os
import math
import re
from collections import defaultdict, Counter

# === 1. Preprocessing functions ===
def tokenize(text):
    text = text.lower()
    tokens = re.findall(r'\b\w+\b', text)  # split words
    return tokens

# === Function to generate text snippet ===
def make_snippet(text, query_terms, window=30):
    text_lower = text.lower()
    for term in query_terms:
        idx = text_lower.find(term.lower())
        if idx != -1:
            # start = max(0, idx - window)
            # end = min(len(text), idx + len(term) + window)
            snippet = text.replace("\n", " ")  # full text without line breaks
            return f"...{snippet}..."
    return text[:window*2] + "..."

# === 2. Build inverted index ===
def build_inverted_index(documents):
    inverted_index = defaultdict(list)  # term -> [(doc_id, freq), ...]
    doc_lengths = {}
    N = len(documents)

    for doc_id, text in documents.items():
        tokens = tokenize(text)
        term_freq = Counter(tokens)
        doc_lengths[doc_id] = len(tokens)

        for term, freq in term_freq.items():
            inverted_index[term].append((doc_id, freq))

    # Calculate IDF (Inverse Document Frequency)
    idf = {}
    for term, postings in inverted_index.items():
        idf[term] = math.log(N / len(postings))

    return inverted_index, idf, doc_lengths

# === 3. TF-IDF score calculation ===
def search(query, inverted_index, idf, documents):
    query_terms = tokenize(query)
    scores = defaultdict(float)

    for term in query_terms:
        if term in inverted_index:
            for doc_id, tf in inverted_index[term]:
                scores[doc_id] += (tf * idf[term])

    # Sort by descending score
    ranked_results = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    return ranked_results

# === 4. Example usage ===
if __name__ == "__main__":
    # Load all text files from the "docs" folder
    documents = {}
    for filename in os.listdir("docs"):
        if filename.endswith(".txt"):
            with open(os.path.join("docs", filename), "r", encoding="utf-8") as f:
                documents[filename] = f.read()

    # Build the index
    inverted_index, idf, doc_lengths = build_inverted_index(documents)

    # Example search loop
    while True:
        query = input("\nSearch: ")
        if query.lower() in ["exit", "quit"]:
            break
        results = search(query, inverted_index, idf, documents)
        if not results:
            print("No results found.")
        else:
            for doc_id, score in results:
                snippet = make_snippet(documents[doc_id], tokenize(query))
                print(f"   {snippet}")
