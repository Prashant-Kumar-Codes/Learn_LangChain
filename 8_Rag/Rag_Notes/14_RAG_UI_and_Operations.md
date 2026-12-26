# RAG UI and Operations

The interface is part of answer quality. Users need to understand what the system knows, what evidence it used, and what to do when it cannot answer.

## UI enhancements

### Clear source attribution

- Render citations as links to the source and location, not just footnote-like text.
- Let users inspect the quoted or retrieved passage when access permits.
- Distinguish system-provided metadata from model-written answer text.
- Hide or invalidate citations that are no longer accessible.

### Honest uncertainty and recovery

- Show a clear no-answer or partial-answer state instead of a blank or confident guess.
- Offer a focused clarifying question when the request is ambiguous.
- Explain when a source is outdated or sources disagree, where known.
- Make retrieval or service errors distinct from “the documents do not contain this.”

### Useful interaction

- Support streaming when it improves perceived latency, while preserving final validation.
- Provide copy/export controls and accessible keyboard navigation.
- Allow thumbs-up/down or a concise issue category, such as incorrect, unsupported, or missing source.
- Offer retry or refinement only when it will usefully change the request; avoid implying that repeated generation verifies correctness.
- Display the scope of connected knowledge sources when users need to know what is searchable.

Collect only feedback needed to improve the product and communicate how it may be used. Feedback may contain sensitive data; apply retention and access policies.

## Operational observability

Use correlated, privacy-aware traces to follow each request through the pipeline. Useful fields include:

- Request ID, model/config/index versions, and query category
- Stage latency, errors, retries, and token/cost estimates
- Search methods, result counts, stable retrieved IDs, and ranking metadata
- Whether the system answered, abstained, or asked a clarification
- Citation IDs and validation results
- User feedback where permitted

Avoid putting full sensitive source text, secrets, or raw personal data in routine logs. Restrict trace access and set retention periods.

## Dashboards and alerts

Track trends and slices for:

- End-to-end and per-stage p50/p95 latency
- Availability, timeouts, and error rates
- Cost and token use per request and per resolved task
- Retrieval candidate counts, empty retrievals, and freshness lag
- Abstention, clarification, and citation-validation rates
- User feedback and answer-quality evaluation results

Alert on meaningful changes from the system's own baseline. A rising abstention rate can mean a source sync failed; a falling rate can mean the system is answering when it should not.

## Human review and improvement loop

Route high-impact, low-confidence, disputed, or repeatedly down-rated answers to a review workflow where appropriate. Use reviewer findings to update evaluation cases and source content. Do not automatically convert user feedback into trusted source material without validation.

## Operational readiness

- Publish clear ownership for source sync, index quality, and incident response.
- Provide a way to pause ingestion or roll back an index/configuration release.
- Test source deletion and permission revocation end-to-end.
- Set rate limits and cost controls.
- Document retention, backups, recovery, and provider-failure behavior.
- Review UI accessibility and source visibility under each role.

Pair this guide with the [Industry-Grade RAG Architecture](09_Industry_Grade_RAG_Architecture.md) and [RAG Evaluation](13_RAG_Evaluation_Ragas_and_LangSmith.md).
