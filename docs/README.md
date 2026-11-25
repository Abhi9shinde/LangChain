# LangChain learning notes

Start with [`langchain.md`](./langchain.md) for the big picture, then read
the topic notes in this order:

1. [`model/`](./model/README.md) - LLMs, chat models, remote endpoints, and
   local Hugging Face inference.
2. [`prompt/`](./prompt/README.md) - prompt templates, persisted prompts,
   Streamlit input, and message history.
3. [`output_parser/`](./output_parser/README.md) - converting model responses
   into text or JSON.
4. [`structured_output/`](./structured_output/README.md) - JSON schemas,
   `TypedDict`, Pydantic, and validation.
5. [`chains/`](./chains/README.md) - linear, sequential, parallel, and
   conditional workflows.
6. [`document_loader/`](./document_loader/README.md) - loading text, CSV, PDF,
   and web content into LangChain documents.
7. [`runnables/`](./runnables/README.md) - sequences, parallel execution,
   passthrough values, lambdas, and Runnable composition.
8. [`text_splitter/`](./text_splitter/README.md) - character, recursive,
   language-aware, and semantic chunking.
9. [`vector_store/`](./vector_store/README.md) - embeddings and Chroma
   persistence.
10. [`retriever/`](./retriever/README.md) - vector, Wikipedia, MMR,
    contextual-compression, and multi-query retrieval.
11. [`rag/`](./rag/README.md) - transcript indexing, retrieval, augmentation,
    and grounded generation.
12. [`tools/`](./tools/README.md) - built-in tools, custom tools, schemas, and
    toolkits.
13. [`toolcalling/`](./toolcalling/README.md) - model tool-call requests,
    execution, and final responses.
14. [`ai_agents/`](./ai_agents/README.md) - agent construction, tools, orchestration,
    and multi-stage research workflows.

The notes link back to every lesson source in the repository. They explain
what each file demonstrates, what its important lines do, why the technique is
useful, and where the current learning example has a caveat.
