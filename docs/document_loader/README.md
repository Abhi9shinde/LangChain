# Document loaders

Source files covered:

- [`DocumentLoader/TextLoader/textLoader.py`](../../DocumentLoader/TextLoader/textLoader.py)
- [`DocumentLoader/TextLoader/cricket.txt`](../../DocumentLoader/TextLoader/cricket.txt)
- [`DocumentLoader/CsvLoader/csvLoader.py`](../../DocumentLoader/CsvLoader/csvLoader.py)
- [`DocumentLoader/PyPDFLoader/pyPDFLoader.py`](../../DocumentLoader/PyPDFLoader/pyPDFLoader.py)
- [`DocumentLoader/WebBasedLoader/webBasedLoader.py`](../../DocumentLoader/WebBasedLoader/webBasedLoader.py)

## What a document loader does

A document loader reads an external source and converts it into LangChain
`Document` objects. A `Document` normally contains `page_content` and
`metadata`. This common representation lets later stages—splitters, embedding
models, vector stores, and retrievers—work with files and websites in the
same way.

## `textLoader.py`

- Import `TextLoader`, `StrOutputParser`, `PromptTemplate`, dotenv, and the
  Google chat model.
- `load_dotenv()` loads the model credential from `.env`.
- Construct the chat model and a string parser.
- Create a prompt with the `{poem}` variable.
- `TextLoader("cricket.txt", encoding="utf8")` identifies the local text file
  and explicitly selects UTF-8 decoding.
- `loader.load()` returns a list of `Document` objects.
- `docs[0].page_content` extracts the poem text from the first document.
- `prompt | model | parser` creates a summary chain.
- `invoke` inserts the poem into the prompt, calls the model, and returns a
  string, which is printed.

The loader is useful because file reading and LLM processing remain separate.
The source is represented as a `Document` before it enters the chain.

## `cricket.txt`

This is the input text for the `TextLoader` example. It is intentionally long
enough to demonstrate that a document may later need splitting before it is
embedded or sent to a model. It is content, not executable code.

## `csvLoader.py`

- Import `CSVLoader` from the community integrations package.
- Configure it with `Social_Network_Ads.csv`.
- `load()` reads the CSV and creates one or more `Document` objects.
- `len(docs)` counts loaded documents.
- `docs[1]` prints the second document, including its content and metadata.

CSV loading is useful for tabular data, but the referenced CSV is not present
in this repository. Running the file therefore requires adding that input file
or changing the path. For large tables, decide whether one row per document
or grouped rows best suits the retrieval task.

## `pyPDFLoader.py`

- Import `PyPDFLoader`.
- Configure it with `dl-curriculum.pdf`.
- `load()` extracts PDF pages as documents, commonly one document per page.
- `docs[0]` prints the first page.

This is useful for PDF question answering and indexing. The referenced PDF is
not currently in the repository, and scanned/image-only PDFs may require OCR
before text can be retrieved.

## `webBasedLoader.py`

- Import `WebBaseLoader`, the Google model, prompt/parser classes, and dotenv.
- Load credentials and construct the model.
- The prompt accepts a question and scraped page text.
- `WebBaseLoader(url)` fetches and parses the Flipkart product page.
- `load()` returns page documents.
- The chain sends the question and `docs[0].page_content` to the model.
- The result is printed.

Web loading is useful for prototype research and website question answering.
The page can change, block automated requests, contain noisy navigation text,
or have terms that restrict scraping. The example's `"prodcut"` is a typo in
the question text but does not change the loader concept.

## Common loader workflow

```text
source -> loader.load() -> Document objects -> split -> embed/store -> retrieve
```

Loaders solve ingestion; they do not automatically chunk, embed, or retrieve
the content. Those are separate stages.

