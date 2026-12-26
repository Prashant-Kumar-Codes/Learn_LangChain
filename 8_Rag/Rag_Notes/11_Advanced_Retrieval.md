# Advanced Retrieval

Advanced retrieval should target a measured failure. The query pipeline can transform a question, select a domain, search multiple indexes, rerank candidates, and compress context. Preserve the original question and the provenance of every result throughout these steps.

## Pre-retrieval

### Query rewriting with an LLM

Conversation follow-ups such as “What about the second option?” may not make sense as standalone search queries. A rewrite step uses recent conversation to create a self-contained search query.

Good practice:

- Keep both the original user question and the rewritten query.
- Use the rewrite only for search; answer the original user request.
- Do not invent entities, dates, or constraints that the user did not provide.
- Test follow-up questions and rewrites that are incorrect or incomplete.
- Avoid sending unnecessary conversation history to the rewrite model.

Rewriting adds latency and may change intent. Compare retrieval results with and without it.

### Multi-query generation

Generate several alternate queries for a single question, retrieve candidates for each, then deduplicate and merge them. This can improve recall when one wording fails to match corpus language.

Use a bounded number of variants and preserve which query retrieved each result for diagnostics. More variants can add cost and irrelevant candidates. Multi-query improves the search surface; it does not make generated queries or retrieved evidence authoritative.

### Domain-aware routing

Route to a corpus, retriever, or search policy that matches the query, such as product documentation, HR policy, or support tickets. A router can use deterministic rules, a classifier, an LLM, or a combination.

- Derive tenant and authorization scope independently from trusted identity.
- Use an explicit “unknown/ambiguous” route instead of forcing a confident guess.
- For cross-domain questions, search multiple authorized domains or ask a clarification.
- Evaluate routing accuracy by domain and test wrong-route consequences.

Routing selects a search destination; it must not grant access.

## During retrieval

### Maximum Marginal Relevance (MMR)

MMR selects results that balance query relevance and novelty. It helps when the top results repeat the same passage or topic and the answer needs evidence from multiple parts of a corpus.

Tune the initial candidate pool, final result count, and relevance/diversity trade-off on representative queries. Excessive diversity can remove several passages that are each necessary for one answer.

### Hybrid retrieval

Hybrid retrieval combines dense semantic search with lexical search such as BM25. Dense search is useful for conceptual matches and paraphrases; lexical search is useful for exact names, codes, identifiers, and phrases.

A common flow is:

1. Search each index independently.
2. Merge candidates using rank fusion (for example, reciprocal-rank fusion) or calibrated scores.
3. Deduplicate by stable chunk ID.
4. Optionally rerank the merged candidates.

Do not add raw scores from unrelated systems without calibration. Evaluate both exact-match and paraphrase cases.

### Reranking

A reranker scores each query-candidate pair and sorts or filters a broad candidate set. It can improve precision when the initial retriever finds the relevant chunk but places it too low.

Retrieve enough candidates to give the reranker a chance, then send a smaller set to generation. Measure ranking quality, answer quality, latency, and cost. A reranker cannot recover a document that candidate retrieval never found.

## Post-retrieval

### Contextual compression

Compression reduces retrieved content to the portions that appear relevant to the current question. It can filter whole documents or extract relevant passages and sentences.

- Keep the source ID and exact location attached to each extracted passage.
- Prefer extraction that preserves source wording for high-stakes evidence.
- Check that negations, dates, exceptions, and qualifications survive.
- Compare answer support before and after compression.
- Keep an explicit no-evidence outcome; do not let compression manufacture a response from weak matches.

Compression can reduce token use, but it is another transformation that can discard evidence. Evaluate it for both context reduction and answer correctness.

## Putting the stages together

One possible pipeline is:

```text
Question + permitted conversation history
    -> Rewrite / generate bounded variants
    -> Route to authorized domain(s)
    -> Dense + lexical search
    -> Fuse and deduplicate
    -> MMR (if diversity is useful)
    -> Rerank candidates
    -> Compress while preserving source references
    -> Evidence sufficiency check
    -> Grounded generation
```

This is a menu, not a required sequence. Choose the shortest pipeline that meets quality, safety, latency, and cost targets. See [RAG Architecture Diagrams](15_RAG_Architecture_Diagrams.md).
