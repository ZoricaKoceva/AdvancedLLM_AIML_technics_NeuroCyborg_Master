from sentence_transformers import SentenceTransformer
import faiss

model = SentenceTransformer("all-MiniLM-L6-v2")

def load_notes(path="data/notes.txt"):
    with open(path, "r", encoding="utf-8") as f:
        notes = f.read().split("\n\n")
    return notes

notes = load_notes()
embeddings = model.encode(notes, convert_to_numpy=True)

index = faiss.IndexFlatIP(embeddings.shape[1])
index.add(embeddings)

def retrieve_en(query: str, k=5):
    q_emb = model.encode([query], convert_to_numpy=True)
    scores, idx = index.search(q_emb, k)
    return [notes[i] for i in idx[0]]
