

def chunk_text(text, chunk_size: int = 500, overlap: int = 100):
    chunks = []
    start_idx = 0

    while start_idx < len(text):
        end_idx = start_idx + chunk_size
        chunk = text[start_idx:end_idx]
        chunks.append(chunk)
        start_idx += chunk_size - overlap

    return chunks

def chunk_documents(documents):
    chunked_docoments = []

    for document in documents:
        chunks = chunk_text(doc["text"])
        for i, chunk in enumerate(chunks):
            chunked_docs.append({
                "text": chunk,
                "source": doc["source"],
                "file": doc["file"],
                "chunk_id": i
            })

    return chunked_docs


