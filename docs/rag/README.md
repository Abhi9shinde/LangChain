# Retrieval-Augmented Generation (RAG)

Source file covered:

- [`RAG/Untitled4.ipynb`](../../RAG/Untitled4.ipynb)

## What RAG is

Retrieval-Augmented Generation combines search with generation:

```text
source documents -> split -> embed -> vector store
question -> retrieve relevant chunks -> add context to prompt -> model answer
```

Instead of asking a model to rely only on its training data, RAG retrieves
relevant source text at request time and instructs the model to answer from
that context. This is useful for private documents, changing information,
source-grounded answers, and reducing unsupported guesses.

## Notebook setup

- The first cells label the project as a YouTube chat application.
- The commented installation cells list transcript, LangChain, FAISS,
  tokenizer, dotenv, and Google integration dependencies.
- `google.colab.userdata.get("GOOGLE_API_KEY")` reads a Colab secret and puts
  it into the environment. In a local application, use `.env` instead and
  never commit the key.
- The imports provide:
  - `YouTubeTranscriptApi` for captions;
  - `RecursiveCharacterTextSplitter` for chunking;
  - Google embeddings and chat models;
  - FAISS for vector search;
  - `PromptTemplate` for grounded instructions;
  - `load_dotenv` for local environment variables.

## Step 1: indexing

### Fetch the transcript

- `video_id = "Gfr50f6ZBvo"` identifies the video without its full URL.
- `YouTubeTranscriptApi()` creates the transcript client.
- `.fetch(video_id, languages=["en"])` requests English captions.
- `" ".join(chunk.text for chunk in transcript_list)` flattens caption
  segments into one searchable string.
- `TranscriptsDisabled` is caught and reported when captions are unavailable.

The transcript is the source corpus. The current exception handler reports the
problem but leaves `transcript` undefined, so later cells cannot continue
after a disabled-transcript error; a production app should stop or return a
clear error at that point.

### Split text

- `RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)` creates
  chunks of about 1,000 characters with 200 characters repeated between
  neighbors.
- `create_documents([transcript])` returns LangChain `Document` objects.
- Overlap preserves context that would otherwise be lost at chunk boundaries.

Chunk size and overlap affect both retrieval quality and embedding/storage
cost. They should be tuned with representative questions.

### Embed and store

- `GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")` converts text
  chunks into vectors.
- `FAISS.from_documents(chunks[0:100], embeddings)` creates a FAISS index from
  the first 100 chunks.
- `vectorStore.add_documents(chunks[100:])` adds the remaining chunks.
- `index_to_docstore_id` exposes the mapping between vector index positions and
  stored documents for inspection.

This two-step construction demonstrates incremental indexing. For a simpler
implementation, pass all chunks to `FAISS.from_documents`.

## Step 2: retrieval

- `vectorStore.as_retriever(search_type="similarity", search_kwargs={"k": 4})`
  adapts FAISS to the standard retriever interface.
- `k=4` asks for the four most similar chunks.
- `retriever.invoke("What is deepmind")` embeds the question and returns
  relevant documents.

Retrieval quality should be inspected before generation. If the answer is
wrong, first check whether the correct evidence was retrieved.

## Step 3: augmentation

- The prompt defines the assistant behavior.
- `{context}` is the retrieved evidence.
- `{question}` is the user's question.
- “Answer ONLY from the provided transcript context” reduces unsupported
  answers.
- “If the context is insufficient, just say you don't know” defines an
  explicit fallback.
- `retriever.invoke(question)` retrieves evidence for the actual question.
- `"\n\n".join(doc.page_content for doc in retrieved_docs)` combines chunks
  into one context string.
- `prompt.invoke(...)` fills the template and creates the final prompt value.

The context can become too large, so retrieval count and chunk size must fit
the selected model's context window.

## Step 4: generation

- `ChatGoogleGenerativeAI(..., temperature=0.2)` creates a relatively
  deterministic answer model.
- `llm.invoke(final_prompt)` sends the grounded prompt.
- `answer.content` extracts the generated text.

The model is the final writer; it does not replace retrieval. The prompt and
retrieved context are what ground the answer.

## Building the chain

- `RunnableParallel` preserves the question while retrieving and formatting
  context.
- `RunnablePassthrough()` forwards the input question unchanged.
- `RunnableLambda(formatD)` converts retrieved `Document` objects into a
  string.
- `parallel_chain` produces:
  `{"question": original_question, "context": formatted_documents}`.
- `final_chain = parallel_chain | prompt | llm | StrOutputParser()` connects
  augmentation and generation into one reusable pipeline.
- `final_chain.invoke(question)` runs the complete RAG workflow.

The chain version is easier to reuse than manually managing every intermediate
value, while the earlier cells are valuable for learning and debugging.

## RAG checklist

- Ingest reliable source data.
- Split with appropriate size and overlap.
- Use compatible embeddings for indexing and querying.
- Store source metadata for citations.
- Inspect retrieved chunks.
- Instruct the model to stay within context.
- Handle missing transcripts, API failures, empty results, and long context.

