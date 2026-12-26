# RAG Architecture Diagrams

These diagrams are conceptual and framework-neutral. Adapt components to the product's data sources, permissions, scale, and reliability requirements.

## End-to-end industry-grade system

```mermaid
flowchart TB
    subgraph Ingestion["Ingestion and indexing (asynchronous)"]
        SRC["Files, APIs, wikis, databases"] --> SYNC["Change detection and source sync"]
        SYNC --> PARSE["Parse, normalize, validate"]
        PARSE --> CHUNK["Structure-aware chunking"]
        CHUNK --> META["Stable IDs, versions, ACL metadata"]
        META --> EMBED["Embedding and lexical indexing"]
        EMBED --> STAGE["Staging / versioned index"]
        STAGE --> CHECK["Quality and access checks"]
        CHECK -->|publish| INDEX[("Search indexes")]
        CHECK -->|failure| REVIEW["Alert and investigate"]
    end

    subgraph Query["Online query path"]
        USER["User"] --> UI["UI / API"]
        UI --> AUTH["Identity and authorization"]
        AUTH --> ORCH["Query orchestrator"]
        ORCH --> ROUTE["Rewrite / route (optional)"]
        ROUTE --> RETRIEVE["Authorized dense + lexical retrieval"]
        INDEX --> RETRIEVE
        RETRIEVE --> RANK["Fuse, deduplicate, rerank"]
        RANK --> COMPRESS["Optional compression"]
        COMPRESS --> CHECK_EVIDENCE["Evidence sufficiency check"]
        CHECK_EVIDENCE --> PROMPT["Budgeted grounded prompt"]
        PROMPT --> MODEL["Model gateway / LLM"]
        MODEL --> VALIDATE["Validate format and citations"]
        VALIDATE --> RESP["Answer with source links or abstention"]
        RESP --> UI
    end

    subgraph Quality["Quality and operations"]
        ORCH -. "privacy-aware trace" .-> TRACE["Tracing and metrics"]
        VALIDATE -. "quality signals" .-> TRACE
        TRACE --> EVAL["Offline experiments and review"]
        EVAL --> CHANGE["Versioned changes and controlled rollout"]
        CHANGE -.-> ORCH
        CHANGE -.-> STAGE
    end
```

## Query path detail

```mermaid
flowchart LR
    Q["Original question"] --> ID["Authenticate and derive trusted scope"]
    ID --> T["Validate and load minimal history"]
    T --> R["Optional rewrite / bounded query variants"]
    R --> D["Route to authorized domain"]
    D --> S["Dense + lexical retrieval"]
    S --> F["Fuse and deduplicate"]
    F --> RR["Optional MMR / reranking"]
    RR --> C["Optional contextual compression"]
    C --> G{"Relevant and sufficient evidence?"}
    G -->|yes| P["Prompt with evidence and source IDs"]
    G -->|no| A["Clarify or abstain"]
    P --> L["Generate grounded answer"]
    L --> V["Validate structure and citation IDs"]
    V --> OUT["Answer + trusted source links"]
```

## Document ingestion and safe index publication

```mermaid
flowchart LR
    SOURCE["Source changes"] --> FETCH["Fetch and parse"]
    FETCH --> CLEAN["Normalize and preserve structure"]
    CLEAN --> SPLIT["Split and attach source locations"]
    SPLIT --> ID["Assign stable source / chunk IDs"]
    ID --> BUILD["Embed and build versioned index"]
    BUILD --> TEST["Validate content, metadata, permissions, retrieval"]
    TEST -->|pass| PUBLISH["Publish index version / alias"]
    TEST -->|fail| HOLD["Hold release and report failure"]
    PUBLISH --> REMOVE["Propagate updates, deletions, and revoked access"]
```

## Evaluation and improvement loop

```mermaid
flowchart LR
    DATA["Versioned questions and labels"] --> BASE["Run baseline"]
    BASE --> METRIC["Retrieval, grounding, citation, latency, cost"]
    METRIC --> REVIEW["Inspect failures and human review"]
    REVIEW --> HYP["Choose one targeted change"]
    HYP --> EXP["Run controlled experiment"]
    EXP --> DECIDE{"Meets quality and operational gates?"}
    DECIDE -->|no| LEARN["Record regression / revise"]
    LEARN --> REVIEW
    DECIDE -->|yes| RELEASE["Canary and monitor"]
    RELEASE --> FEEDBACK["Production feedback and new cases"]
    FEEDBACK --> DATA
```

## Trust boundaries to keep visible

- The user request and indexed content are untrusted inputs.
- Identity and authorization decisions come from trusted application services.
- Model-generated citations are references to validate, not trusted links.
- Evaluation traces can contain sensitive information and require access and retention controls.
- An index version is not production-ready until content, access, and retrieval checks pass.
