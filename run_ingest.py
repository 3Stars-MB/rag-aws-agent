from rag.ingest import ingest_documents
from pathlib import Path

raw_dir = Path("data/raw")
docs = []

for file_path in raw_dir.glob("*.md"):
  content = file_path.read_text()
  docs.append({
    "content": content,
    "metadata": {"source": file_path.name}
  })
  print(f"Loaded: {file_path.name}")

if docs:
  ingest_documents(docs)
  print(f"\nIngestion completed: {len(docs)} document(s) processed")
else:
  print("No markdown files found in data/raw/")