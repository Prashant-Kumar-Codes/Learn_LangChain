# RAG Evaluation with Ragas and LangSmith

Evaluation should tell the team whether a system finds the right evidence, answers from it, cites it correctly, and meets product constraints. Use Ragas and LangSmith as complementary tools; neither automatically proves production correctness.

## Build the evaluation set first

Create a stable dataset from real use cases and subject-matter review. Include:

- User question and relevant context/source IDs
- Reference answer or required answer facts where available
- Whether the correct behavior is to answer, clarify, or abstain
- Query category, language, domain, and permission scope
- Hard negatives, ambiguous cases, and multi-document questions

Remove or protect sensitive data before using a hosted evaluation service. Keep test cases versioned and document how labels were produced.

## What to measure

| Stage | Example measures |
|---|---|
| Retrieval | Recall@K, Precision@K, MRR, NDCG, relevant-context precision/recall |
| Generation | Answer correctness, relevance, completeness, faithfulness/groundedness |
| Citations | Reference validity and whether the cited text supports each claim |
| Product | No-answer quality, user feedback, task completion |
| Operations | Latency, error rate, tokens, cost, freshness lag |

RAG metrics may use a judge model or reference data, and metric definitions can differ by tool/version. Always inspect the metric's inputs, scoring direction, and assumptions before comparing numbers.

## Ragas

Ragas is a framework for evaluating RAG datasets and pipelines. Depending on the selected metric and version, it can assess dimensions such as:

- **Context precision:** whether retrieved context is relevant and usefully ranked.
- **Context recall:** whether context contains the information needed to answer.
- **Faithfulness:** whether answer claims are supported by the supplied context.
- **Answer relevancy:** whether the answer addresses the question.
- **Answer correctness:** whether the answer matches a reference answer, when one is available.

Some metrics require reference answers or reference contexts; others use an LLM judge or embeddings. Metric names, APIs, and required columns vary by Ragas release, so use the documentation matching the installed version.

Use Ragas to compare system configurations on a fixed dataset, diagnose retrieval versus generation issues, and identify examples for human review. Calibrate judge-based scores against expert labels; a high aggregate score can conceal a severe failure in one class.

## LangSmith

LangSmith supports tracing and evaluation workflows for LLM applications. Common uses include:

- Tracing the question, retrieval calls, model calls, latency, and errors for a run
- Inspecting which documents and prompts led to an answer
- Storing versioned datasets and running experiments against them
- Comparing outputs from prompts, models, or retrieval configurations
- Collecting annotation and feedback for selected production traces

Use traces to debug stage-level failures and experiments to compare controlled changes. Configure privacy, redaction, retention, and access settings before recording prompts, retrieved content, or user feedback.

## A practical experiment loop

1. Pin the evaluation dataset and current code/configuration version.
2. Run a baseline; save results and representative traces.
3. Change one subsystem, such as chunking, retrieval, prompt, or model.
4. Compare stage-level metrics, critical slices, latency, and cost.
5. Review regressions and judge outputs with domain experts.
6. Run security, authorization, and abstention cases separately.
7. Promote only when the change meets quality and operational thresholds.
8. Monitor the same failure categories after deployment.

Avoid selecting a system by a single judge score. Use deterministic checks where possible, human review for high-impact decisions, and online feedback as a complementary signal.

## Offline versus online

**Offline evaluation** is repeatable and useful for regressions, model selection, and controlled experiments. **Online monitoring** captures real distributions, changing data, and user outcomes, but feedback can be sparse or biased. Use both: offline tests gate releases; online signals reveal new cases to add to the dataset.

For the full production checklist, see [Production RAG Checklist](08_Production_Checklist.md).
