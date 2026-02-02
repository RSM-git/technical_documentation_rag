import faiss
import pickle
from sentence_transformers import SentenceTransformer

def build_index(chunks, index_path: str = "vector_store/faiss.index"):
    model = SentenceTransformer("all-MiniLM-L6-v2")

    texts = [chunk["text"] for chunk in chunks]
    embeddings = model.encode(texts, show_progress_bar=True)

    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)

    index.add(embeddings)

    faiss.write_index(index, index_path)

    with open("vector_store/metadata.pkl", "wb") as f:
        pickle.dump(chunks, f)

    return index

