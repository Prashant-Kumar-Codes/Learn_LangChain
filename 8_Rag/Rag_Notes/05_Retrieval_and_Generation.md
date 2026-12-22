# Retrieval and Generation

## Retrieval

Retrieval is the process of finding chunks relevant to a user's query.

## Dense retrieval

Dense retrieval compares embedded query and document vectors.

It works well for:

- Semantic similarity
- Paraphrased questions
- Concept matching

It can miss:

- Exact identifiers
- Rare names
- Error codes
- Acronyms with unusual meanings

## Sparse retrieval

Sparse retrieval uses keyword-based methods such as BM25 or TF-IDF.

It works well for:

- Exact keywords
- Names
- IDs
- Technical terms

It may miss semantically similar wording.

## Hybrid retrieval

Hybrid retrieval combines dense and sparse methods.

A typical workflow:

```text
Vector results = top 10
Keyword results = top 10
Merge and de-duplicate
Rerank
Pass top 3-5 chunks to the LLM
```

## Query transformation

A raw query may be too vague or poorly structured.

Transformations include:

- Query rewriting
- Hypothetical document generation
- Multi-query generation
- Decomposition into sub-questions
- Conversation-aware reformulation

Example:

```text
Raw: "How do I reset it?"
Rewritten: "How do I reset the company's Wi-Fi router model X1000?"
```

## Re-ranking

A reranker evaluates query-document pairs and ranks documents by relevance more precisely.

Benefits:

- Better final context
- Reduced irrelevant documents
- Improved answer grounding

Costs:

- Additional latency
- Additional compute or API calls

## Generation

The LLM receives:

- System instructions
- Retrieved context
- Conversation history
- The user's question

A grounding prompt should instruct the model to:

- Use retrieved context
- Clearly state if the context is insufficient
- Separate facts from inferences
- Cite sources
- Avoid claims unsupported by context

## Citation strategy

Citations can be implemented by:

- Adding source IDs to chunks
- Requiring the model to cite source IDs
- Post-linking citations to source metadata
- Returning source cards in the UI

Citation quality should be tested; a model may attach the correct-looking source to an unsupported claim.

## Answerability and fallback

The system should detect when it cannot answer reliably.

Examples:

- "I do not have enough information in the available documents."
- "Please provide the document name or upload the missing policy."
- "This could refer to several products; which one do you mean?"

A good fallback is preferable to confident hallucination.

## Context window control

Prompt size must account for:

- System instructions
- Retrieved chunks
- Chat history
- Required output format
- Safety or citation instructions

Techniques include:

- Limit the number of chunks
- Summarize history
- Use references instead of repeating entire documents
- Filter low-relevance chunks
- Allocate an output token budget
