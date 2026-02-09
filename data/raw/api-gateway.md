# Amazon API Gateway

## What role does API Gateway play in this system?

API Gateway is the **entry point** to the RAG Agent.

It exposes the agent as an HTTP API and isolates clients from internal implementation details.

---

## Why API Gateway?

API Gateway is used because it:
- provides a stable HTTP interface
- integrates natively with Lambda
- supports authentication, throttling, and logging

It keeps the AI system decoupled from consumers.

---

## Responsibilities

API Gateway is responsible for:
- receiving requests
- validating payload structure
- forwarding requests to Lambda
- returning responses

It does not perform:
- retrieval
- prompt construction
- model invocation

---

## Typical Request Flow

1. Client sends a query
2. API Gateway forwards the request to Lambda
3. Lambda executes the RAG pipeline
4. Response is returned as JSON

The API remains stateless.

---

## Design Principles

### Keep the API Thin
Avoid embedding:
- AI logic
- prompt logic
- model configuration

All intelligence lives downstream.

---

### Observability Matters

Enable:
- access logs
- execution logs

AI systems fail silently if inputs and outputs are not logged.

---

## Security Notes

- Use IAM or Cognito for protected APIs
- Apply rate limiting
- Never expose Bedrock credentials publicly

API Gateway protects the system boundary, not the model behavior.