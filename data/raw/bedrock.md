# Amazon Bedrock

## What role does Bedrock play in this system?

Amazon Bedrock is the **model execution layer** of the RAG Agent.

It is responsible for:
- generating embeddings for documents and queries
- generating final answers using retrieved context

Bedrock does **not**:
- store documents
- retrieve data
- manage conversation state

Those responsibilities belong to the pipeline around it.

---

## How Bedrock Is Used Here

This project uses Bedrock in **two distinct phases**:

### 1. Ingestion phase
- Documents are chunked
- Each chunk is converted into an embedding using a Titan model
- Embeddings are stored in a vector store

This step happens **once per document**, not per query.

---

### 2. Query phase
- The user query is embedded
- Similar chunks are retrieved from the vector store
- Retrieved text is injected into a prompt
- A text generation model (Claude) produces the answer

Bedrock only sees:
- the prompt
- the context provided

It has no awareness of the original documents.

---

## Models Chosen

### Embeddings
- `amazon.titan-embed-g1-text-02`
- ON_DEMAND invocation
- Optimized for semantic similarity

Chosen because:
- simple cost model
- no throughput provisioning
- stable and predictable embeddings

---

### Text Generation
- Claude (via Bedrock)

Chosen because:
- strong reasoning with retrieved context
- good behavior with tool-based agents
- predictable answers when constrained by prompts

---

## Important Mental Model

> Bedrock models do not validate your data.

If irrelevant chunks are retrieved, the model will still:
- read them
- reason over them
- answer confidently

Retrieval quality defines answer quality.

---

## Operational Notes

- Prefer ON_DEMAND models during development
- Log prompts and retrieved chunks
- Treat model invocation as a pure function:
  input → output

The intelligence of the system lives in the pipeline, not in Bedrock itself.