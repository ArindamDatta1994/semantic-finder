from src.utils import model
import numpy as np

def search(query, index, metadata, top_k=3):
    query_vec = model.encode([query])

    distances, indices = index.search(query_vec, top_k)

    results = []
    for i, idx in enumerate(indices[0]):
        results.append({
            "text": metadata[idx]["text"],
            "score": float(distances[0][i]),
            "source": metadata[idx]["source"]
        })

    return results