# LangChain study guide

This folder is a recap of the examples in this repository. The examples use
LangChain's Python ecosystem and several model providers. They are learning
experiments rather than one single application, so each script usually
demonstrates one idea and can be run independently.

## What LangChain is

LangChain is a framework for building applications around language models. It
provides common interfaces for models, prompts, messages, output parsers,
structured output, and composition. The benefit is that application code can
describe a workflow in reusable pieces instead of putting provider-specific
API calls throughout the application.

A typical flow is:

```text
user input -> prompt/template -> model -> output parser -> application result
```

In this repository, the pipe operator (`|`) composes these stages into a
Runnable chain:

```python
chain = template | model | parser
result = chain.invoke({"topic": "black hole"})
```

The value produced by one stage becomes the input to the next stage. A prompt
template produces a prompt value, the model produces an AI message, and a
parser converts that message into a string, JSON-like object, or validated
Python object.

## LLMs and chat models

An **LLM** traditionally accepts text and returns text. A **chat model** accepts
one or more role-based messages and returns an AI message. Modern providers
often expose chat models even when the underlying model is a text-generation
model.

- [`Model/LLM/llm_demo.py`](../Model/LLM/llm_demo.py) demonstrates a text-style
  Google model.
- [`Model/ChatModel/chatModelGemini.py`](../Model/ChatModel/chatModelGemini.py)
  and [`Model/ChatModel/chatModelAnt.py`](../Model/ChatModel/chatModelAnt.py)
  demonstrate provider-specific chat models.
- [`Model/ChatModel/chatModelHug.py`](../Model/ChatModel/chatModelHug.py) wraps
  a Hugging Face endpoint as a chat model.
- [`Model/ChatModel/chatModelHug_local.py`](../Model/ChatModel/chatModelHug_local.py)
  loads a local Hugging Face pipeline before wrapping it.

The exact model names and response attributes are provider/version dependent.
The source examples use names such as `gemini-3.5-flash-lite` and
`claude-3.0`; check the provider's current model catalog before running them.

## Installation and secrets

[`requirements.txt`](../requirements.txt) groups the dependencies:

- `langchain` and `langchain-core`: framework and foundational Runnable,
  message, prompt, and parser abstractions.
- Provider integrations: OpenAI, Anthropic, Google, Groq, and Hugging Face.
- `python-dotenv`: loads values from `.env`.
- `transformers`, `huggingface-hub`, and `numpy`: local/remote Hugging Face
  support and ML utilities.

The scripts call `load_dotenv()`, which reads environment variables from `.env`.
API keys should stay in `.env` and must never be written into source code or
committed. The repository's `.gitignore` excludes `.env` and `venv`.

## The repository's learning progression

1. [`test.py`](../test.py) checks that the LangChain package is installed.
2. The model examples call providers directly.
3. Prompt examples separate reusable instructions from model calls.
4. Output-parser examples convert free-form model responses.
5. Structured-output examples request a predictable schema.
6. [`Prompt/chatBot/chatBot.py`](../Prompt/chatBot/chatBot.py) keeps a
   conversation history using system, human, and AI messages.
7. [`Chains/`](../Chains/) combines prompts, models, parsers, and routing into
   reusable workflows.
8. [`DocumentLoader/`](../DocumentLoader/) turns files and web pages into
   LangChain `Document` objects.
9. [`TextSplitters/`](../TextSplitters/) divides large documents into useful
   retrieval chunks.
10. [`vectorStore/`](../vectorStore/) stores embeddings for similarity search.
11. [`Retriever/`](../Retriever/) retrieves relevant context using different
    data sources and search strategies.
12. [`RAG/`](../RAG/) combines retrieval with prompt augmentation and model
    generation.
13. [`Tools/`](../Tools/) exposes callable capabilities with schemas.
14. [`ToolCalling/`](../ToolCalling/) shows how models request tools and how
    applications execute them.
15. [`Project/Multi-Agent-AI-Research-System/`](../Project/Multi-Agent-AI-Research-System/)
    combines search and reader agents with writer and critic chains.

[`test2.py`](../test2.py) is the end-to-end Hugging Face endpoint example
described in the model notes. [`template.json`](../template.json) is the
serialized prompt used by the Streamlit example. The small
[`.vscode/settings.json`](../.vscode/settings.json) setting makes the Python
terminal load environment values from the `.env` file.

## Important concepts

### `invoke`

`invoke` runs a Runnable once. Its input must match the preceding component's
expected type. For example, a `PromptTemplate` expects a mapping containing
its variables, while a chat model can accept a string or messages.

### Messages

Messages carry both content and role. `SystemMessage` sets behavior,
`HumanMessage` represents user input, and `AIMessage` represents model output.
Keeping messages explicitly makes multi-turn context inspectable and allows a
model to distinguish instructions from user content.

### Composition

The expression `a | b | c` is declarative composition. It is easier to extend
than manually nesting calls and makes each transformation visible. A chain
should be checked for compatible input/output types; a parser is often needed
between a model and a prompt that expects a string.

### Free text, parsed JSON, and structured output

- Free text is flexible but requires application-side interpretation.
- `JsonOutputParser` asks for JSON and parses the response.
- `with_structured_output(...)` asks the model/provider integration to produce
  data matching a schema.
- A Pydantic schema adds runtime validation; a `TypedDict` primarily documents
  the expected dictionary shape and does not validate values at runtime.

## Study checklist

- Can you identify the input and output type of every stage in a chain?
- Can you explain why a prompt template is preferable to string
  concatenation?
- Can you distinguish a chat model's `AIMessage` from its `.content`?
- Can you explain why JSON instructions and schema validation are different?
- Can you identify which examples require an API key and which load a local
  model?
- Can you spot validation errors before sending a request to a provider?

## Source-specific caveats to remember

- [`Structured_Output/pydanticDemo.py`](../Structured_Output/pydanticDemo.py)
  supplies `cgpa=18.5` even though the field requires a value below `10.0`;
  it is intentionally useful for seeing validation fail.
- [`Prompt/chatBot/chatBot.py`](../Prompt/chatBot/chatBot.py) appends the
  `"exit"` message before checking for exit, so the sentinel becomes part of
  the history and no model call is made for it.
- [`OutputParsers/jsonoutputParser.py`](../OutputParsers/jsonoutputParser.py)
  should parse the parser's returned value directly; parsing
  `result.content` again is provider-dependent and can be incorrect.
- [`Prompt/chatPromptTemplate.py`](../Prompt/chatPromptTemplate.py) prints a
  `ChatPromptValue`; printing it is not the same as invoking a model.
- [`Model/ChatModel/chatModelHug_local.py`](../Model/ChatModel/chatModelHug_local.py)
  constructs a model but does not invoke it, so it demonstrates setup only.
