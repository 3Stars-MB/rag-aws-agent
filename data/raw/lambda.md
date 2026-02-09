# AWS Lambda — Orchestrating the RAG Pipeline

Lambda is the **execution engine** of the RAG Agent.

It coordinates:
- retrieval
- prompt construction
- model invocation
- response formatting

Lambda does not “add intelligence”.  
It enforces **structure**.

---

## RAG Pipeline Inside Lambda

A typical invocation follows this sequence:

1. Receive user query
2. Generate embedding for the query
3. Retrieve top-k similar document chunks
4. Build a prompt with retrieved context
5. Invoke the LLM
6. Return the answer

Each step should be explicit and observable.

---

## Why Lambda Works Well for RAG

- Short-lived execution fits query-based systems
- Scales automatically with demand
- Easy integration with Bedrock via boto3
- Clear cost model per invocation

---

## Common Pitfalls

### 1. Over-abstracting the Pipeline
Libraries can hide:
- what is retrieved
- why a chunk was selected
- how prompts are built

During learning, **prefer explicit code**.

---

### 2. Treating the Model as a Database
Lambda should never:
- rely on the LLM to “remember” data
- skip retrieval steps

LLMs are stateless.

---

### 3. Ignoring Payload Size
Large retrieved contexts:
- increase latency
- increase cost
- reduce answer quality

Retrieval quality > quantity.

---

## Operational Tips

- Log embeddings during development
- Log retrieved chunks before calling the LLM
- Add timeouts around model calls
- Fail fast if retrieval returns nothing

A silent failure is worse than a hard failure.

---

## Final Mental Model

> Lambda is not the brain.  
> It is the nervous system.

The intelligence emerges from how the pipeline is composed, not from any single function.