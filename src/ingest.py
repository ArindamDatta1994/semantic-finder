from src.utils import embed_texts, create_index, save_index
import pickle

def load_text_file(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()
    
def chunk_text(text, chunk_size=200, overlap=50):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]

        chunks.append(chunk)
        start += chunk_size - overlap

    return chunks

def prepare_chunks(text, source="sample.txt"):
    chunks = chunk_text(text)

    metadata = []
    for i, chunk in enumerate(chunks):
        metadata.append({
            "text": chunk,
            "chunk_id": i,
            "source": source
        })

    return metadata

def build_index(file_path):
    text = load_text_file(file_path)

    metadata = prepare_chunks(text)
    texts = [m["text"] for m in metadata]

    embeddings = embed_texts(texts)
    index = create_index(embeddings)

    save_index(index)

    with open("metadata.pkl", "wb") as f:
        pickle.dump(metadata, f)

    print("✅ Index built successfully!")