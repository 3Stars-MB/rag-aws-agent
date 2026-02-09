import json
import faiss
import numpy as np
from config.settings import VECTOR_DIMENSION
from rag.embeddings import embed_text

with open("data/processed/knowledge.json") as f:
  KNOWLEDGE = json.load(f)

index = faiss.IndexFlatL2(VECTOR_DIMENSION)
vectors = np.array([doc["embedding"] for doc in KNOWLEDGE]).astype("float32")
index.add(vectors)

def search_knowledge(query: str, k: int = 3):
  query_vec = np.array([embed_text(query)]).astype("float32")
  distances, indices = index.search(query_vec, k)

  return [KNOWLEDGE[i] for i in indices[0]]