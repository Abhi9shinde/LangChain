# Retrievers

Source files covered:

- [`Retriever/Data Source Based/VectorStore.py`](../../Retriever/Data%20Source%20Based/VectorStore.py)
- [`Retriever/Data Source Based/WikipediaRetriever.py`](../../Retriever/Data%20Source%20Based/WikipediaRetriever.py)
- [`Retriever/Search Strategy Based/MMR.py`](../../Retriever/Search%20Strategy%20Based/MMR.py)
- [`Retriever/Search Strategy Based/ContextualCompression.py`](../../Retriever/Search%20Strategy%20Based/ContextualCompression.py)
- [`Retriever/Search Strategy Based/MultiQueryRetriever.py`](../../Retriever/Search%20Strategy%20Based/MultiQueryRetriever.py)

## What is a retriever?

A retriever accepts a query and returns relevant `Document` objects. It is the
retrieval part of a retrieval-augmented generation (RAG) workflow:

```text
documents -> embeddings/vector store -> retriever -> relevant context -> model
```

Retrievers hide the search mechanism behind a common `invoke(query)` interface.
They do not automatically write the final answer; a model must consume the
retrieved context.

The examples are Colab-style experiments. They retrieve or display results but
do not include a final question-answering chain.

## Data-source retrievers

### `Data Source Based/VectorStore.py`

- Create four `Document` objects about LangChain, Chroma, embeddings, and
  OpenAI, then store them in `documents`.
- Configure Google embeddings.
- `Chroma.from_documents(...)` embeds the documents and creates a collection.
- `as_retriever(search_kwargs={"k": 3})` converts the vector store into a
  retriever returning three results.
- `invoke("What is Chroma used for?")` performs similarity search.
- The final expression exposes the results.

This is the standard vector-store-to-retriever path. `k` controls how many
documents are returned.

### `Data Source Based/WikipediaRetriever.py`

- Set the Google API key from Colab `userdata`.
- Import `WikipediaRetriever`.
- Configure two English results with `top_k_results=2` and `lang="en"`.
- Invoke it with a geopolitical-history query.

This retriever searches an external knowledge source rather than a local
vector store. It requires the Wikipedia/community integration and network
access; results can change over time.

## Search-strategy retrievers

### `MMR.py`: diversity-aware retrieval

- Create sample documents and embed them into Chroma.
- `as_retriever(search_type="mmr", search_kwargs={"k": 3, "lambda_mult": 1})`
  enables maximal marginal relevance.
- MMR balances query relevance against similarity between selected results,
  reducing near-duplicate context.
- `lambda_mult` controls that balance. A value closer to relevance favors
  similarity; a value closer to diversity favors variety. Verify exact
  provider semantics for the installed version.
- Invoke with `"What is Langchain?"`.

The sample uses `lambda_mult=1`, which strongly favors relevance in common
LangChain implementations and may provide less diversity than a middle value.

### `ContextualCompression.py`: retrieve then compress

- Create documents containing mixed topics and metadata.
- Build a FAISS vector store from the documents and Google embeddings.
- Convert it into a base retriever with `k=5`.
- Create a Google chat model and `LLMChainExtractor` compressor.
- `ContextualCompressionRetriever` first retrieves candidates, then asks the
  compressor LLM to keep only query-relevant content.
- Invoke it with `"What is photosynthesis?"`.

Compression is useful when source documents are noisy or contain multiple
topics. It adds an LLM call, latency, and cost, and it can accidentally omit
important context if the compressor prompt/model is poor.

### `MultiQueryRetriever.py`: expand one query

- Create health, technology, science, and sports documents.
- Store them in Chroma with Google embeddings.
- Configure an MMR retriever and a standard similarity retriever.
- Build `MultiQueryRetriever.from_llm(...)` with a base retriever and a Google
  chat model.
- Invoke the similarity retriever and multi-query retriever for the same
  question.

Multi-query retrieval asks the LLM to generate alternative formulations of a
question, retrieves for those formulations, and combines results. It can find
documents missed by one wording, but it introduces model calls and possible
query drift.

## Vector store versus retriever

- A **vector store** owns embeddings, storage, and similarity-search methods.
- A **retriever** is the query-facing abstraction that returns documents.
- `vectorstore.as_retriever(...)` adapts a store into a retriever.
- A retriever can also wrap Wikipedia, compression, or multi-query logic.

## Practical RAG checklist

- Load and split source documents before embedding large sources.
- Use the same embedding family for indexed documents and queries.
- Keep source/page metadata for citations and debugging.
- Tune `k`, chunk size, overlap, and search strategy with representative
  questions.
- Inspect retrieved documents before blaming the generation model.
- Keep API keys outside source files; the Colab examples use `userdata`, while
  this repository's local scripts use `.env`.

