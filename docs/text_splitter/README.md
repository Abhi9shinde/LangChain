# Text splitters

Source files covered:

- [`TextSplitters/lengthBased.py`](../../TextSplitters/lengthBased.py)
- [`TextSplitters/textStructureBased.py`](../../TextSplitters/textStructureBased.py)
- [`TextSplitters/pythonCode.py`](../../TextSplitters/pythonCode.py)
- [`TextSplitters/semanticBased.py`](../../TextSplitters/semanticBased.py)

## Why split text?

Models and embedding systems work better when large sources are divided into
manageable chunks. Splitting improves retrieval precision, keeps prompts under
context limits, and lets a vector store return only relevant sections.

Important settings:

- `chunk_size`: approximate maximum size of a chunk.
- `chunk_overlap`: repeated context between neighboring chunks.
- Separators or semantic breakpoints: rules for where a chunk may end.

Splitting is a trade-off: chunks that are too small lose context, while chunks
that are too large reduce retrieval precision.

## `lengthBased.py`

- Load a PDF with `PyPDFLoader`.
- `CharacterTextSplitter(chunk_size=1000, chunk_overlap=0)` splits based on
  character length.
- `split_documents(docs)` preserves document objects and metadata while
  splitting their content.
- Printing the result shows the resulting chunks.

This is simple and predictable. It may cut sentences or concepts in the
middle, so it is best for straightforward content or as a baseline.

The referenced `dl-curriculum.pdf` is not present in the repository, so the
example needs that file to run.

## `textStructureBased.py`

- `RecursiveCharacterTextSplitter` tries a hierarchy of separators rather than
  cutting immediately at an arbitrary character.
- The sample describes space exploration in two paragraphs.
- `chunk_size=100` creates small chunks and `chunk_overlap=0` avoids repeated
  text.
- `split_text(text)` returns strings rather than `Document` objects.
- The script prints the count and all chunks.

Recursive splitting generally preserves natural boundaries better than a
single character cutoff. When metadata must be preserved, use a document
splitting method or attach the metadata to the resulting strings.

## `pythonCode.py`

- The sample contains a Python class and usage code.
- `Language.PYTHON` tells
  `RecursiveCharacterTextSplitter.from_language` to use Python-aware
  separators.
- `chunk_size=300` limits chunk size and `chunk_overlap=0` avoids duplication.
- `split_text` returns code chunks.
- The count and second chunk are printed.

Language-aware splitting is useful for code because it attempts to keep
classes, methods, and blocks together. The sample contains a malformed
`return self"` line; the splitter can still process the text, but the example
is not valid Python source for execution.

## `semanticBased.py`

- Load `.env` for embedding credentials.
- `SemanticChunker` receives `OpenAIEmbeddings`.
- `breakpoint_threshold_type="standard_deviation"` and amount `3` determine
  when semantic similarity changes enough to start a new chunk.
- `create_documents([sample])` embeds the sample and returns document chunks.
- The sample changes topics from farming to cricket to terrorism, making
  semantic boundaries easy to observe.

Semantic splitting uses meaning rather than only character positions. It can
produce more coherent retrieval units, but it requires embedding calls, costs
more, and depends on threshold tuning. The current example uses OpenAI
embeddings while other lessons use Google embeddings, so its credentials and
dependency are different.

## Choosing a splitter

| Splitter | Main boundary | Strength |
|---|---|---|
| Character | length/separators | simple baseline |
| Recursive | preferred separator hierarchy | better natural boundaries |
| Language-aware | programming-language structure | code retrieval |
| Semantic | embedding similarity | topic-coherent chunks |

