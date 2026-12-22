# Introduction to Retrieval-Augmented Generation (RAG)

## What is RAG?

**Retrieval-Augmented Generation (RAG)** is an architecture that gives a Large Language Model (LLM) access to relevant external information before generating an answer.

Instead of relying only on knowledge learned during training, RAG:

1. Retrieves relevant documents or passages.
2. Adds that information to the model prompt.
3. Generates an answer grounded in the retrieved context.

A simple example:

```text
User question
    -> Search internal knowledge base
    -> Retrieve relevant passages
    -> Send passages + question to the LLM
    -> Generate an answer with citations
```

## Why RAG is needed

LLMs can be useful but have limitations:

- They may produce outdated answers.
- They may hallucinate facts.
- Private or organization-specific information is usually unavailable to them.
- They cannot easily cite an external source.
- Updating model weights whenever knowledge changes is expensive.

RAG separates knowledge access from model training. Information can be updated in the data source without retraining the model.

## The basic RAG flow

```mermaid
flowchart LR
    Q[User Query] --> R[Retriever]
    D[(Knowledge Base)] --> R
    R --> C[Relevant Context]
    C --> P[Prompt Builder]
    Q --> P
    P --> L[LLM]
    L --> A[Grounded Answer]
```

## RAG versus fine-tuning

| RAG | Fine-tuning |
|---|---|
| Uses external knowledge at runtime | Updates model behavior or knowledge during training |
| Easier to update | Updating knowledge requires retraining |
| Useful for grounding and citation | Useful for changing style, tone, or behavior |
| Retrieval quality strongly affects results | Training data quality strongly affects results |
| Lower knowledge-update cost | Usually higher compute and maintenance cost |

RAG and fine-tuning can be used together, but they solve different problems.

## Common RAG use cases

- Question answering over PDFs or documentation
- Internal company knowledge assistants
- Customer support from a help center
- Legal or financial document search
- Codebase assistants
- Research summarization
- Chatbots with access to frequently changing information

## RAG's central principle

> Retrieve only the information that is relevant, preserve useful source metadata, and let the LLM use that context to produce a supported answer.

RAG does not guarantee correctness. The generated answer can still be wrong if retrieval is poor, context is contradictory, or the model overstates the source information.
