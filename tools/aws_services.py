from strands import tool
from rag.retriever import search_knowledge

@tool
def describe_aws_service(service_name: str) -> str:
  results = search_knowledge(f"{service_name} overview")
  if not results:
    return "No internal documentation found."
  return "\n\n".join(r["content"] for r in results)