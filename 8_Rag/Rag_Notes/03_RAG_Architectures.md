# RAG Architectures and Usage Patterns

## Naive RAG

Naive RAG follows the simplest pipeline:

```mermaid
flowchart LR
    D[Documents] --> S[Split]
    S --> E[Embed]
    E --> V[(Vector Store)]
    Q[Question] --> QE[Embed Query]
    QE --> V
    V --> C[Top-k Chunks]
    C --> P[Prompt]
    Q --> P
    P --> LLM
```

### When to use it

- Prototype or learning project
- Small, clean, stable knowledge base
- Single-domain question answering
- Low query volume

### Limitations

- Poor handling of ambiguous queries
- Retrieval errors are passed directly to the LLM
- No reranking or result validation
- Chunk boundaries may lose context

## Retrieve-and-Rerank RAG

Retrieve-and-rerank retrieves a larger set of documents first and then uses a reranker to choose the most relevant items.

```text
Question -> Broad retrieval -> 20 candidates -> Reranker -> 3-5 chunks -> LLM
```

### Advantages

- Better retrieval precision
- Reduces irrelevant context
- Often improves answer quality

### Disadvantage

- Additional model or service cost
- More latency

## Hybrid RAG

Hybrid RAG combines vector similarity search and keyword search.

```mermaid
flowchart LR
    Q[Question] --> V[Vector Search]
    Q --> K[Keyword Search]
    V --> H[Merge Results]
    K --> H
    H --> R[Rerank]
    R --> LLM
```

It is useful when queries contain exact names, IDs, codes, error messages, or uncommon terms that vector search may miss.

## Corrective RAG

Corrective RAG evaluates whether retrieved documents are sufficient or relevant. If needed, it performs additional retrieval or falls back to another source.

Possible steps:

1. Retrieve context.
2. Score or classify document relevance.
3. Use relevant documents.
4. Perform web or database search if knowledge is missing.
5. Generate or decline to answer.

## Self-RAG

Self-RAG allows the model to decide whether retrieval is needed and whether an answer is supported by retrieved evidence.

Typical decisions include:

- Retrieve or answer directly
- Relevant or irrelevant document
- Supported or unsupported claim
- Useful or unhelpful answer

This pattern requires model behavior that has been trained or prompted to perform these checks.

## Agentic RAG

Agentic RAG uses an agent or orchestration layer to plan multiple retrieval steps and use tools.

It may dynamically:

- Search several sources
- Perform database queries
- Rewrite a vague question
- Compare documents
- Use calculators or APIs
- Decide to stop or continue research

Agentic RAG is powerful but less predictable and can cost more in latency and tokens.

## Multi-Index RAG

Data can be divided across specialized indexes.

Examples:

- Documentation index
- Product index
- Policy index
- Customer ticket index
- Code index

The system routes the query to the appropriate index or searches all indexes with metadata-based filtering.

## Query-Aware RAG

The system may detect query type and apply a specialized strategy:

| Query type | Strategy |
|---|---|
| Factual lookup | Keyword or filtered retrieval |
| Definition | Semantic search over documentation |
| Comparison | Retrieve both subjects and compare |
| Troubleshooting | Retrieve errors plus relevant fixes |
| Recent events | Search date-filtered or live sources |
| Unanswerable | Refuse or ask for clarification |

## Architecture choice

Start simple:

1. Naive RAG
2. Improve chunking and retrieval
3. Add hybrid search
4. Add reranking
5. Add query transformation
6. Add agents or corrective behavior only if measurements justify it

Avoid advanced architecture without first establishing retrieval and answer-quality baselines.
