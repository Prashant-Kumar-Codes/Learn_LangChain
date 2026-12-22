# RAG Components

A RAG system has two major stages:

1. **Offline indexing stage** — prepares the knowledge base.
2. **Online query stage** — retrieves and generates an answer.

## 1. Data sources

Data sources can include:

- PDFs
- Text and Markdown files
- Websites
- Databases
- APIs
- Images or scanned documents
- Word, HTML, or CSV files
- Chat transcripts

Source metadata should be retained where possible:

- Title
- Author
- URL or file path
- Section heading
- Page number
- Creation or update date
- Document owner or access category

## 2. Document loader

A **document loader** reads source data and converts it into structured documents with content and metadata.

Example LangChain loading:

```python
from langchain_community.document_loaders import TextLoader

loader = TextLoader("data/nature.txt")
docs = loader.load()
```

## 3. Text splitter

Large documents must be divided into chunks because embedding models and LLM context windows have limits.

A chunk should be:

- Small enough to embed and pass to a model
- Large enough to preserve meaning
- Split without unnecessarily losing structure

Common splitting strategies include:

- Recursive character splitting
- Token-based splitting
- Section or heading-based splitting
- Sentence or paragraph splitting
- Semantic splitting

Relevant chunk size and overlap are dataset-dependent.

## 4. Embedding model

An **embedding model** converts text into numeric vectors representing semantic meaning.

Similar meanings usually produce vectors that are close together in vector space.

Example properties:

- `"A dog is running"` and `"A canine is moving"` should be semantically close.
- `"A dog is running"` and `"The stock market declined"` should be less close.

The indexing and query embeddings must normally come from compatible models.

## 5. Vector store

A **vector store** stores embeddings and associated metadata and supports similarity search.

Examples include:

- FAISS
- Chroma
- Pinecone
- Weaviate
- Qdrant
- Milvus
- PGVector

Search is commonly based on cosine similarity or a distance metric.

## 6. Retriever

The **retriever** searches the knowledge base for relevant context.

Retrieval methods include:

- Dense vector retrieval
- Sparse keyword retrieval
- Hybrid retrieval
- Metadata filtering
- Re-ranking
- Query rewriting
- Multi-query retrieval

A retriever should return the top relevant chunks, not simply the top equal-sized pieces.

## 7. Prompt builder

The prompt builder combines:

- The system instructions
- The user's question
- Retrieved context
- Conversation history
- Citations or source-formatting instructions

Good prompt structure reduces unsupported answers and makes source use explicit.

## 8. LLM

The **LLM** generates a response using the question and retrieved context.

Important controls include:

- Temperature
- Maximum output length
- System behavior
- Context window usage
- Tool or citation requirements

## 9. Optional post-processing

A production RAG system may also include:

- Re-ranking
- Source citation
- Answer verification
- Confidence estimation
- Content filtering
- Guardrails
- Conversation memory
- Fallback behavior

## Component responsibility summary

| Component | Main responsibility |
|---|---|
| Loader | Convert sources into documents |
| Splitter | Create usable chunks |
| Embedding model | Represent text semantically |
| Vector store | Store and search vectors |
| Retriever | Find relevant context |
| Prompt builder | Assemble model input |
| LLM | Generate the answer |
| Evaluation | Measure system quality |
