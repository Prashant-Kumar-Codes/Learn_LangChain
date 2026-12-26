# Industry-Grade RAG Architecture

An industry-grade RAG system is not just a vector database connected to an LLM. It is a versioned, observable, permission-aware product that reliably ingests changing data, retrieves evidence for each user, and has a measured behavior when evidence is missing.

## Design principles

- **Start with user tasks and measurable quality goals.** Define supported questions, answerability behavior, latency, availability, and cost budgets.
- **Keep evidence traceable.** Every indexed chunk needs stable source identity, version, location, and access attributes.
- **Enforce authorization before content reaches the model.** Derive access scope from authenticated identity and enforce it in retrieval; never trust a user-supplied tenant or filter.
- **Make ingestion repeatable.** Parsing, splitting, embedding, and indexing must be versioned and safe to rerun.
- **Separate candidate recall from answer generation.** Retrieve enough candidates, improve their ranking, then pass only useful evidence to the model.
- **Treat retrieved content as untrusted.** It can contain stale facts, malicious instructions, or sensitive data.
- **Measure each stage.** A fluent answer is not proof that retrieval or grounding worked.

## Logical components

| Component | Responsibility |
|---|---|
| User interface / API | Collect the question, present streaming or final answers, sources, and feedback |
| Identity and policy layer | Authenticate the user and determine tenant, roles, and allowed data scope |
| Query orchestrator | Validate input, optionally rewrite or route it, call retrieval, compose context, invoke generation |
| Retrieval services | Dense, lexical, hybrid, filtered, and optionally reranked search |
| Content and index stores | Keep source records, chunks, embeddings, metadata, and index versions |
| Ingestion workers | Connect to sources, parse, normalize, chunk, embed, upsert, and delete |
| Model gateway | Route model calls, apply timeouts/retries, track usage, and protect provider credentials |
| Evaluation and observability | Capture traces and metrics, run offline experiments, detect regressions |
| Operations and governance | Manage secrets, retention, access reviews, rollouts, backups, and incident response |

## Query path

1. Authenticate the caller; establish trusted tenant and permission scope.
2. Validate the request and load only the conversation history needed.
3. Classify or route the query when multiple domains or tools exist.
4. Optionally rewrite the query or create search variants; retain the original question for answering.
5. Retrieve a candidate set using authorized dense, lexical, or hybrid search.
6. Deduplicate, rerank, and optionally compress candidates while retaining source identity.
7. Check whether the remaining evidence is relevant and sufficient.
8. Build a token-budgeted prompt with explicit evidence boundaries.
9. Generate a structured answer or an explicit no-answer response.
10. Validate claims/citations and policy constraints; return answer, source references, and appropriate feedback controls.
11. Record a privacy-aware trace with timings, model/index versions, retrieved IDs, and outcome.

Do not send unauthorized documents to the model and then try to remove them from its answer. A post-generation filter cannot undo disclosure to the model provider or the model itself.

## Ingestion path

1. Discover source changes using source events, polling, or scheduled synchronization.
2. Fetch and parse with source-specific parsers; capture parse failures rather than silently indexing empty content.
3. Normalize content while preserving tables, code, headings, and source locations needed for attribution.
4. Attach stable source IDs, content version/hash, timestamps, tenant, and authorization metadata.
5. Split using a versioned, source-aware chunking policy; assign deterministic chunk IDs.
6. Embed using a pinned model and configuration.
7. Write chunks and metadata idempotently to a staging or versioned index.
8. Validate counts, sample content, metadata, permissions, and retrieval smoke tests.
9. Publish the index version atomically or by controlled alias swap.
10. Remove obsolete chunks and propagate source deletion or permission revocation.

Keep the prior index available for rollback until the new version passes checks. A partial ingestion should not silently replace a healthy index.

## Production concerns

### Reliability and latency

- Use bounded timeouts and retries for transient failures; do not retry invalid requests indefinitely.
- Set explicit per-stage and end-to-end latency budgets.
- Define behavior for a failed search, reranker, or model call, and identify when a fallback is safe.
- Use queues and backpressure for ingestion; isolate slow sources from query serving.
- Cache only when cache keys include relevant identity, tenant, filters, and index/version context.

### Security and privacy

- Apply tenant and document-level authorization in the retrieval path.
- Protect source credentials, model credentials, and logs; redact sensitive prompts where required.
- Define retention and deletion behavior for source text, embeddings, traces, and backups.
- Treat documents and tool outputs as untrusted input; constrain tool use and model output.
- Test cross-tenant access, revoked access, prompt injection, and data deletion.

### Change management

- Version parser, chunking, embedding, retrieval, prompt, and model configurations.
- Run offline evaluation before changing any quality-sensitive component.
- Canary or shadow new retrieval/index versions; compare quality, latency, and cost.
- Keep a rollback path for index aliases and application configuration.

### Service level objectives

Define targets that match the product, such as answer success/groundedness, p95 latency, availability, cost per resolved question, and freshness lag. Track both aggregate and cohort results; an overall score can hide failures for a language, tenant, document type, or query class.

## Architecture decision: managed service or self-hosted?

Choose based on data residency, access control, operational expertise, throughput, latency, cost, and recovery requirements. Evaluate the complete workload (filtering, updates, hybrid search, backups, and observability), not vector similarity in isolation. Keep application boundaries modular enough to change providers without requiring a rewrite of the user-facing contract.

For the visual query and indexing flows, see [RAG Architecture Diagrams](15_RAG_Architecture_Diagrams.md).
