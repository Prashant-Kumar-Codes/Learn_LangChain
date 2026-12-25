# Indexing and Ingestion

Indexing transforms source data into searchable units. It is usually performed offline or when documents change, rather than for every question.

```text
Source -> Load/parse -> Clean -> Split -> Add metadata -> Embed -> Store
```

## 1. Load and parse

A loader extracts data into documents; a parser determines how source structure becomes text. Select both based on the source. For example, a born-digital PDF can use text extraction, while a scanned PDF may need OCR. A layout-aware parser may be necessary for tables, columns, or reading order.

Preserve metadata that will help with citations, filtering, and updates: stable document ID, source path/URL, page, heading, timestamp/version, and access attributes. Refer to [RAG Components](02_RAG_Components.md) for loader families and LangChain's loader interface.

## 2. Clean and normalize

Remove noise without changing meaning:

- Remove repeated headers, footers, navigation, and boilerplate when they are not useful.
- Normalize whitespace and represent tables in a readable form.
- Preserve code, punctuation, identifiers, and meaningful formatting.
- Deduplicate repeated material where appropriate.

Over-cleaning can delete the exact terms users search for. Keep a path back to the original source so extracted text can be checked.

## 3. Split into chunks

Chunking sets the retrieval unit. A good chunk contains enough context to interpret an idea, while staying focused enough to match a query. Choose the strategy based on content structure:

| Strategy | How it works | Good fit | Trade-off |
|---|---|---|---|
| Fixed character length | Cuts at a character limit, optionally overlapping | Quick baseline for plain text | Does not respect token count or meaning |
| Recursive separators | Tries paragraph, line, sentence, then smaller boundaries | General-purpose prose; practical default | A chunk may still split a concept |
| Token-aware | Enforces a tokenizer-based size | Strict model context or embedding limits | Tokenizer-specific and may split structure |
| Sentence/paragraph | Keeps sentence or paragraph boundaries | FAQ, articles, transcript segments | Units can be too short or too large |
| Structure-aware | Splits on headings, HTML elements, code syntax, or other document structure | Markdown, HTML, code, manuals | Requires clean structure; sections vary in size |
| Semantic | Uses similarity/topic changes between neighboring text to find boundaries | Long narrative material with topic shifts | More computation and additional tuning |
| Parent-child | Indexes small child passages but returns a larger parent section | Precise matching while retaining surrounding context | Requires storing and resolving parent documents |

Some pipelines combine strategies, for example splitting Markdown by headings and recursively splitting sections that exceed a token budget. Chunk overlap can recover context around a boundary, but excessive overlap creates duplicate results and index bloat.

There is no universally best size. Small chunks improve precision but may omit qualifiers; large chunks preserve context but can dilute relevance and consume prompt tokens. Tune size and overlap with real questions and retrieval evaluation.

### LangChain examples

Recursive splitting works well as a starting point for unstructured text:

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=120,
    add_start_index=True,
)
chunks = splitter.split_documents(documents)
```

For Markdown, split by headings first, then split unusually long sections if needed:

```python
from langchain_text_splitters import MarkdownHeaderTextSplitter

headers = [("#", "h1"), ("##", "h2"), ("###", "h3")]
splitter = MarkdownHeaderTextSplitter(headers_to_split_on=headers)
sections = splitter.split_text(markdown_text)
```

Splitter packages can be installed separately (for example, `langchain-text-splitters`). The exact `chunk_size` unit depends on the splitter; use a token-aware splitter when the constraint is model tokens rather than characters.

## 4. Add stable IDs and metadata

Metadata enables filtering, access control, source display, and lifecycle management. Keep a stable source/document ID and, when useful, a chunk ID and section/page. Do not rely on chunk text as the sole identifier: edits change text and may leave obsolete chunks behind.

For authorization-sensitive data, associate each chunk with trustworthy access metadata and apply authorization as part of retrieval. Do not expose documents first and attempt to hide them only in the UI.

## 5. Embed

An embedding model converts each chunk into a vector for dense semantic search. Select a model based on domain/language quality, privacy, latency, cost, vector dimensions, and deployment. Use a compatible model and configuration at query time. Re-embedding may be required when switching models or changing the embedding pipeline.

Embedding is not required for every retrieval design: sparse keyword search can operate on text without embeddings, and hybrid systems use both.

## 6. Store and maintain the index

The index may store the text itself or references to source content, plus vectors, metadata, and IDs. Plan how to:

- Add new documents and update changed documents.
- Delete removed documents and all their chunks.
- Avoid duplicates using stable IDs, hashes, or source versions.
- Rebuild/re-embed when parsing or embedding configuration changes.
- Back up, version, and monitor the index.

An incremental update should replace stale chunks, not simply append new versions. Test that deletion and permission changes take effect in search results.

## Example: minimal LangChain indexing path

This illustrates the component sequence. The loader, embedding provider, and vector-store integration may require optional packages and provider-specific credentials.

```python
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma

documents = TextLoader("handbook.txt", encoding="utf-8").load()
chunks = RecursiveCharacterTextSplitter(
    chunk_size=800, chunk_overlap=120
).split_documents(documents)

# embeddings is a configured LangChain Embeddings implementation.
store = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    collection_name="handbook",
    persist_directory="./chroma_db",
)
```

For a production corpus, also assign stable IDs, track source versions, handle deletions, and verify metadata and access filters. A successful `from_documents` call alone does not demonstrate that the resulting index is correct.
