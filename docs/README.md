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

The notes link back to every lesson source in the repository. They explain
what each file demonstrates, what its important lines do, why the technique is
useful, and where the current learning example has a caveat.
