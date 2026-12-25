# RAG Components: A Framework-Neutral Guide

A RAG system is a pipeline, not a single database or LangChain feature. The same concepts apply whether components are built with LangChain, another framework, or custom code. LangChain provides interfaces and integrations that make it easier to connect them.

```text
Sources -> Load -> Clean -> Split -> Embed -> Store
                                             |
Question -> Transform -> Retrieve -> (Rerank/compress) -> Prompt -> LLM -> Answer
```

The first half is usually the **indexing/ingestion path** and runs when data changes. The second half is the **query path** and runs for each question.

## 1. Documents and loaders

A document is usually a text body plus metadata such as source, page, section, timestamp, or permissions. A **document loader** extracts or fetches data and converts it into that common representation. A loader does not necessarily clean, chunk, or understand the meaning of the content.

### Loader families

| Source or approach | Examples | Useful when | Watch for |
|---|---|---|---|
| Local files | TXT, Markdown, PDF, Word, CSV, JSON | Knowledge is stored as files | PDFs may have columns, tables, or scanned pages |
| Web and content systems | Web pages, sitemaps, wikis, cloud drives | Content is published or managed online | Navigation, boilerplate, permissions, and freshness |
| Databases and APIs | SQL rows, SaaS APIs, issue trackers | Data is structured or changes frequently | Pagination, rate limits, schema changes, access control |
| Multimodal sources | Images, audio, video, scanned documents | Meaning is in more than plain text | OCR/transcription may be required; preserve page/time references |
| Custom loaders | Application-specific source | No suitable integration exists | Define stable IDs, useful metadata, update and deletion behavior |

Loaders can also differ by **how** they read: eager loading returns all documents at once; lazy loading streams them; async loading supports concurrent I/O. Choose based on source size and throughput, not just file type. Parsing quality is a separate choice: a layout-aware PDF parser or OCR may be more important than the vector database.

### LangChain example

Install the relevant community/integration package for the source; integrations are not all included in `langchain` itself.

```python
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("handbook.pdf")
documents = loader.load()  # Document(page_content=..., metadata=...)
```

For a large source, use a loader's lazy/async method when available, for example `loader.lazy_load()`. Check the chosen loader's documentation because supported methods and output granularity vary.

## 2. Text splitters and chunking

An embedding is created for each indexed unit (often a chunk), so chunk boundaries directly affect what can be retrieved. See [Indexing and Ingestion](04_Indexing_and_Ingestion.md) for strategies, trade-offs, and tuning.

LangChain includes splitters for recursive character splitting, token-aware splitting, and structure-aware splitting. Select a splitter based on the source's structure; no universal chunk size works for every corpus.

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=120)
chunks = splitter.split_documents(documents)
```

`chunk_size` can mean characters or tokens depending on the splitter. Confirm its length measure; use token-aware splitting when strict model-token budgets matter.

## 3. Embeddings

An embedding model maps text to a numeric vector. Dense retrieval compares a query vector with stored vectors, which helps match paraphrases and related concepts. It is not the only search method: exact terms, IDs, and codes may work better with keyword search.

Use compatible embedding models and dimensions for documents and queries. Changing models generally means re-embedding the corpus. Consider language/domain fit, privacy, latency, cost, vector dimensions, and whether query/document encoding needs different instructions.

```python
# embeddings is a configured LangChain Embeddings implementation.
chunk_vectors = embeddings.embed_documents(
    [chunk.page_content for chunk in chunks]
)
query_vector = embeddings.embed_query("How can I update the handbook?")
```

The same compatible model/configuration must be used when indexing chunks and embedding queries. A vector-store integration can call these methods for you.

## 4. Vector stores

A **vector store** persists vectors with document text or references, IDs, and metadata, then exposes search operations. A **vector index** is the data structure/algorithm used to find neighbors; the store is the broader component that may also handle persistence, filtering, updates, and deletion. A vector store is not automatically a complete retriever or a RAG system.

### Common store choices

| Store family | Examples | Useful when |
|---|---|---|
| In-memory / local library | Exact search, FAISS | Experiments, small corpora, or an app-managed index |
| Embedded local database | Chroma | Local development and persistent single-machine projects |
| Relational database with vector extension | PostgreSQL + pgvector | Vectors should live beside relational data and SQL filters |
| Dedicated self-hosted service | Qdrant, Weaviate, Milvus | Need a vector-search service with operational control |
| Managed cloud service | Pinecone and hosted offerings | Want provider-managed scaling and availability |

Pick by operational needs as well as similarity quality: corpus size, update/delete behavior, metadata filters, hybrid search, access controls, backup, latency, cost, and deployment constraints. Exact search compares against every vector; approximate-nearest-neighbor (ANN) indexes trade some recall for speed at scale. The appropriate metric (cosine, dot product, or Euclidean distance) and vector normalization depend on the embedding model and store.

```python
from langchain_chroma import Chroma

store = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    collection_name="handbook",
    persist_directory="./chroma_db",
)
```

This is a Chroma integration example, not a requirement to use Chroma. Provider packages such as `langchain-chroma` may need separate installation. For sensitive data, enforce authorization at retrieval time; metadata filters must not be treated as a substitute for a sound access-control design.

## 5. Retrievers

A **retriever** accepts a query and returns relevant documents. It is a search policy/interface, not necessarily a vector database: it can call a vector store, keyword engine, database, API, or several of them. A retriever can transform a query, filter candidates, rerank, or compress text before returning it. See [Retrieval and Generation](05_Retrieval_and_Generation.md) for types, code, and use cases.

Examples include:

- Dense semantic similarity for paraphrases and concept lookup.
- Sparse keyword search for exact names, phrases, error codes, and identifiers.
- Hybrid search for queries that require both semantic and exact-term matching.
- Diversified search (MMR) to avoid returning several near-duplicate chunks.
- Reranking to improve ordering of a broad candidate set.
- Compression to keep only relevant passages or sentences from retrieved documents.
- Metadata-filtered, parent-document, multi-query, and query-decomposing retrieval for specialized needs.

## 6. Prompt, model, and citations

The prompt combines the question with selected evidence and instructions. The LLM generates an answer; it does not make retrieval correct by itself. Preserve source IDs and metadata through the pipeline so the application can display citations and audit which documents were used.

```python
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template(
    "Answer using only the context. If it is insufficient, say so.\n"
    "Context:\n{context}\n\nQuestion: {question}"
)
```

## Choosing a simple starting design

For a small, clean corpus, start with a reliable loader, structure-aware or recursive chunks, one compatible embedding model, a vector store, and top-k semantic search. Test with real questions. Add keyword/hybrid retrieval when exact terms are missed, reranking when the right result is present but ranked poorly, and compression when retrieved context is too long or noisy. Add complexity only when evaluation shows a need.
