from strands import tool
from rag.retriever import search_knowledge

@tool
def validate_architecture_text(architecture: str) -> str:
  best_practices = search_knowledge("AWS architecture best practices")
  
  return f"""
Architecture:
{architecture}

Relevant best practices:
{chr(10).join(bp["content"] for bp in best_practices)}
"""