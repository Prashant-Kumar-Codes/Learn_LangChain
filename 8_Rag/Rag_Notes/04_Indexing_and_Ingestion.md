# Indexing and Ingestion

The indexing stage transforms source documents into searchable information.

## Pipeline overview

```text
Source
  -> Load
  -> Clean
  -> Split
  -> Enrich metadata
  -> Embed
  -> Store
```

## Document loading

Loading means extracting usable text from a source.

Consider:

- PDFs can contain columns, tables, headers, footers, or scanned text.
- HTML can contain navigation and ads that add noise.
- Database records may need conversion into readable text.
- OCR may be needed for scanned images.

Preserve source metadata whenever possible.

## Cleaning

Cleaning should remove material that harms retrieval without deleting meaningful content.

Examples:

- Remove repeated headers and footers.
- Normalize whitespace.
- Convert tables into a readable format.
- Remove navigation text from web pages.
- Preserve code blocks and technical symbols.

Cleaning must be tested because overly aggressive normalization can remove useful information.

## Chunking strategies

### Fixed-size chunks

Fixed-size chunks contain a target number of characters or tokens with optional overlap.

Pros:

- Simple
- Predictable

Cons:

- May split sentences or concepts

### Recursive chunks

Recursive splitting prefers natural boundaries such as paragraphs and sentences before cutting smaller pieces.

It is a practical default for unstructured text.

### Section-based chunks

Each heading or section becomes a chunk.

Pros:

- Preserves document structure

Cons:

- Section sizes can vary

### Semantic chunks

Semantic splitting identifies topic changes and creates chunks around meaningful sections.

Pros:

- Can preserve conceptual units

Cons:

- More expensive and complex

## Chunk size guidance

There is no universally optimal chunk size.

- Short chunks improve precise retrieval but may lack context.
- Large chunks preserve context but can dilute relevance and consume tokens.
- Overlap helps recover information near boundaries.

Tune chunk size using real questions and retrieval metrics.

## Embedding

Embedding is the conversion of chunks into vectors.

Choose an embedding model based on:

- Language support
- Domain relevance
- Vector dimensions
- Latency
- Privacy
- Local or hosted deployment
- Index cost

Do not silently switch embedding models after indexing; existing vectors may not be compatible with the new model.

## Vector store indexing

The vector store stores:

- Text or a reference to text
- Embedding vector
- Metadata
- Source ID

A production design should support:

- Incremental updates
- Duplicate detection
- Document deletion
- Re-indexing
- Versioning
- Access filtering

## Incremental ingestion

A knowledge base should not require rebuilding everything for every source change.

Track a document hash or version:

- New document -> add
- Changed document -> remove old chunks and add new chunks
- Deleted document -> remove all associated chunks
- Unchanged document -> skip

## Pre-retrieval metadata

Metadata can be used to filter results by:

- Department
- Date range
- Language
- User permissions
- Product
- Document type
- Region

Security filtering is especially important when users must not see documents outside their permissions.
