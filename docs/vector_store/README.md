# Vector stores

Source file covered:

- [`vectorStore/store.py`](../../vectorStore/store.py)

## What a vector store does

A vector store keeps embeddings for documents and supports similarity search.
An embedding converts text into a numeric vector where semantically similar
text should be near one another. A query is embedded using the same model, and
the store returns nearby documents.

## `store.py` line by line

- Import `GoogleGenerativeAIEmbeddings`, `Chroma`, and LangChain's `Document`.
- Create five `Document` objects. Each has player information in
  `page_content` and a team label in `metadata`.
- Put the documents into the `docs` list.
- Configure `GoogleGenerativeAIEmbeddings` with the Gemini embedding model.
- Construct a persistent Chroma store with that embedding function, the
  `chromaDB` directory, and the `ipl_players` collection name.
- `add_documents(docs)` embeds and stores all five documents.

The example focuses on ingestion. It does not yet create a retriever or run a
query; the next step would be `vectorStore.as_retriever()` followed by
`retriever.invoke("...")`.

## Why metadata matters

The `team` metadata does not determine semantic similarity, but it can later
support filtering, display, citations, or application logic. Keep source,
page, and document identifiers in metadata when building a real index.

## Persistence and reruns

`persist_directory="chromaDB"` asks Chroma to keep data on disk. Re-running
the script may add duplicate documents depending on collection behavior and
document IDs. In production, choose stable IDs and an explicit upsert/update
strategy.

The script requires Google credentials, the Chroma integration, and a model
name supported by the installed integration. A vector store is not a model:
it stores/searches representations, while an LLM generates answers.

