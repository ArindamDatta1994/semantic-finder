from fastapi import FastAPI
import pickle
from src.utils import load_index
from src.search import search

app = FastAPI()

index = load_index("faiss.index")

with open("metadata.pkl", "rb") as f:
    metadata = pickle.load(f)


@app.get("/search")
def search_api(query: str, top_k: int = 3):
    results = search(query, index, metadata, top_k)
    return {"results": results}