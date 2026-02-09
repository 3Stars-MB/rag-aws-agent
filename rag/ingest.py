import json
from rag.embeddings import embed_text

def ingest_documents(docs: list[dict]):
  processed = []

  for doc in docs:
    embedding = embed_text(doc["content"])
    processed.append({
      "content": doc["content"],
      "embedding": embedding,
      "metadata": doc["metadata"]
    })

    with open("data/processed/knowledge.json", "w") as f:
      json.dump(processed, f)