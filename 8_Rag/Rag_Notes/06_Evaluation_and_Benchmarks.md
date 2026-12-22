# RAG Evaluation

RAG quality should be measured at both the retrieval and generation stages.

## Evaluation areas

```text
Query
  -> Retrieval Quality
  -> Answer Quality
  -> Groundedness
  -> Citation Quality
  -> Safety and Latency
```

## Retrieval metrics

### Recall@K

How many relevant documents appear among the top-K retrieved results.

### Precision@K

How many of the top-K retrieved results are relevant.

### Mean Reciprocal Rank (MRR)

Measures how early the first relevant result appears.

### NDCG

Measures ranking quality while considering the relevance of every retrieved result.

Retrieval metrics require a labeled test set containing:

- Questions
- Relevant document IDs
- Ground-truth answers

## Generation metrics

### Faithfulness or groundedness

Does every answer claim follow from the retrieved context?

### Answer relevance

Does the answer address the user's question?

### Correctness

Does the answer match the expected or verified information?

### Completeness

Does the answer include all necessary facts?

### Citation accuracy

Do cited sources support the claims they are attached to?

## LLM-as-a-Judge

An evaluation model can score outputs for:

- Groundedness
- Relevance
- Completeness
- Safety
- Citation quality

LLM-based evaluation is useful, but it is imperfect and can be biased. It should complement human review rather than replace it entirely.

## Reference-free evaluation

A judge can evaluate:

- Answer versus retrieved context
- Answer versus user question

This is useful when exact expected answers are unavailable.

## Reference-based evaluation

A judge or metric compares the answer with a known correct answer.

Useful in:

- Benchmarks
- Regression testing
- Closed-domain FAQ systems

## Example test case

```text
Question:
What is the refund period for the Pro plan?

Relevant source:
Pricing policy, section 4: "Pro subscriptions may be refunded within 30 days."

Expected answer:
The Pro plan may be refunded within 30 days.

Failing answer:
The Pro plan may be refunded within 15 days.
```

## Online and offline evaluation

### Offline

- Run a fixed benchmark before deployment
- Compare configuration changes
- Prevent regressions

### Online

- Collect user ratings
- Track accepted answers
- Measure fallback rate
- Monitor unresolved conversations
- Review low-rated answers

## Operational metrics

- Retrieval latency
- Generation latency
- Total cost per query
- Token usage
- Index size
- Cache hit rate
- Hallucination reports
- User satisfaction

## Evaluation principle

A RAG system should be tested at the level of the complete pipeline. Better embeddings do not help if chunking destroys context, and a strong LLM cannot repair irrelevant retrieval.
