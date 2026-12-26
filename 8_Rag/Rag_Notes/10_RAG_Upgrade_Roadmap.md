# RAG Upgrade Roadmap

Upgrade a RAG system by finding the failing stage, changing one or a small number of variables, and measuring the result. Adding more components without a baseline can increase latency and cost while making the root cause harder to identify.

## Step 1: Establish a baseline

Create a versioned set of representative questions before tuning:

- Common, difficult, ambiguous, multi-part, and unanswerable questions
- Exact identifiers, names, dates, and domain terminology
- Questions with multiple valid source documents
- Permission-sensitive questions from different user roles
- Known bad cases and regressions reported by users

For each case, record expected answer facts, relevant source IDs, whether abstention is appropriate, and any required citations. Measure retrieval quality, answer correctness/groundedness, citation support, latency, errors, and cost.

## Step 2: Verify data and indexing first

Before changing prompts or models, inspect actual indexed chunks:

- Is source text complete and current?
- Are tables, headings, code, and page/section locations preserved?
- Are duplicate, stale, and deleted chunks handled?
- Are metadata and tenant/permission attributes correct?
- Can expected source IDs be found with simple lexical search?

If evidence is absent or corrupted in the index, query-time sophistication will not fix it. Improve parsing, normalization, chunk boundaries, stable IDs, metadata, and update/deletion behavior. See [Indexing and Ingestion](04_Indexing_and_Ingestion.md).

## Step 3: Improve retrieval in evidence order

Use retrieval traces to diagnose:

| Observation | Likely next experiment |
|---|---|
| Relevant source never appears in candidates | Improve parsing/chunking; check query wording; add lexical search or query variants |
| Correct result appears but ranks too low | Tune candidate count; test fusion; add a reranker |
| Several near-duplicate chunks crowd out other evidence | Test MMR, deduplication, or parent-child retrieval |
| Query refers to a prior turn or is vague | Rewrite it to a standalone search query while preserving the original |
| Question spans multiple topics or domains | Decompose it or route to the appropriate index |
| Candidates are relevant but overly long/noisy | Test contextual compression and measure lost evidence |
| Search results include unauthorized material | Fix authorization enforcement before further quality tuning |

Run each experiment against the same dataset and compare relevant subsets, not only one aggregate score. See [Advanced Retrieval](11_Advanced_Retrieval.md).

## Step 4: Improve answer grounding

Once useful evidence is retrieved:

- Keep the original user question distinct from rewritten search queries.
- Put evidence in a clearly delimited context section.
- Require the model to say when the evidence does not answer the question.
- Budget tokens for instructions, history, evidence, and output.
- Preserve source IDs and locations through every transformation.
- Render citations from trusted metadata in application code.
- Test whether each cited claim is actually supported.

See [Grounded Generation and Guardrails](12_Grounded_Generation_and_Guardrails.md).

## Step 5: Add evaluation and observability

Create a repeatable offline experiment workflow and capture privacy-aware production traces. Use deterministic checks where possible (retrieved IDs, schema validity, citation references), and judge-based or human review for semantic qualities. Review low scores and failures by query class. See [Ragas and LangSmith evaluation](13_RAG_Evaluation_Ragas_and_LangSmith.md).

## Step 6: Productionize incrementally

Before broad release:

- Establish authorization, data deletion, retention, and prompt-injection tests.
- Add timeouts, bounded retries, rate limits, and explicit failure behavior.
- Track freshness, p95 latency, error rates, token use, and cost.
- Version and canary prompt, model, index, and retrieval changes.
- Roll out gradually and retain a rollback path.
- Add source display, feedback, and clear no-answer UX.

The [industry-grade architecture](09_Industry_Grade_RAG_Architecture.md) and [production checklist](08_Production_Checklist.md) provide implementation concerns.

## Step 7: Add complexity only with evidence

Advanced options have real costs:

| Enhancement | Adds | Adopt when |
|---|---|---|
| LLM query rewriting / multi-query | Model latency, token cost, query-logging needs | Query ambiguity or vocabulary mismatch is measured |
| Domain-aware routing | Classifier/router and failure modes | Distinct corpora or retrieval policies are needed |
| Hybrid retrieval | Lexical index and fusion configuration | Exact terms and semantic concepts both matter |
| Reranking | Extra model/service latency | Relevant candidates exist but the ordering is poor |
| Contextual compression | Processing cost and possible evidence loss | Context is noisy or constrained after retrieval is adequate |
| Agentic multi-step retrieval | More tool calls, nondeterminism, and safety surface | Questions genuinely require iterative research |

For every added stage, define a success metric, a latency/cost budget, and a safe fallback.
