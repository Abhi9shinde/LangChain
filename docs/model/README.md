# Models

Source files covered:

- [`Model/LLM/llm_demo.py`](../../Model/LLM/llm_demo.py)
- [`Model/ChatModel/chatModelGemini.py`](../../Model/ChatModel/chatModelGemini.py)
- [`Model/ChatModel/chatModelAnt.py`](../../Model/ChatModel/chatModelAnt.py)
- [`Model/ChatModel/chatModelHug.py`](../../Model/ChatModel/chatModelHug.py)
- [`Model/ChatModel/chatModelHug_local.py`](../../Model/ChatModel/chatModelHug_local.py)
- [`test2.py`](../../test2.py)

## Core idea

A model is the component that turns an input into a response. LangChain gives
different providers a similar `invoke` interface, so the rest of an
application can be built around a common model abstraction.

## `llm_demo.py`: a text LLM

```python
from langchain_google_genai import GoogleGenerativeAI  # line 1
from dotenv import load_dotenv                         # line 2
load_dotenv()                                          # line 4
llm = GoogleGenerativeAI(model="gemini-3.5-flash-lite") # line 6
result = llm.invoke("Write a poem ...")                # lines 7-9
print(result)                                          # line 10
```

- **Lines 1-2:** import the Google LLM integration and dotenv helper.
- **Line 4:** load provider credentials from environment variables.
- **Line 6:** configure a text-generation model.
- **Lines 7-9:** send a text prompt with `invoke`; the returned value is
  printed.
- **Line 10:** display the result. A text LLM commonly returns a string,
  although exact return behavior depends on the integration version.

This is useful for learning the smallest model call before introducing
messages, prompts, and parsers.

## Gemini and Anthropic chat models

[`chatModelGemini.py`](../../Model/ChatModel/chatModelGemini.py) and
[`chatModelAnt.py`](../../Model/ChatModel/chatModelAnt.py) follow the same
pattern:

1. Import a provider-specific chat-model class.
2. Load `.env`.
3. Construct the model with a provider model name.
4. Call `invoke` with a question.
5. Read the response text.

The Gemini file uses `ChatGoogleGenerativeAI` and prints `result.text`. The
Anthropic file uses `ChatAnthropic` and also prints `result.text`. In many
LangChain versions, chat responses are `AIMessage` objects whose portable
response field is `.content`; `.text` may be a convenience property or may
vary by integration. When writing reusable code, confirm the installed
integration's response type.

## `chatModelHug.py`: remote Hugging Face

- `HuggingFaceEndpoint` describes a hosted Hugging Face inference endpoint.
- `repo_id` identifies the hosted model.
- `task="text-generation"` selects the inference task.
- `ChatHuggingFace(llm=llm)` adapts the endpoint to LangChain's chat-model
  interface.
- `invoke` sends the question, and `.content` prints the chat response.

The endpoint normally needs `HUGGINGFACEHUB_API_TOKEN`. Keeping the token in
`.env` avoids putting a secret in code.

## `test2.py`: a complete Hugging Face endpoint example

- The multiline import gets `ChatHuggingFace` and `HuggingFaceEndpoint`.
- `load_dotenv()` loads `HUGGINGFACEHUB_API_TOKEN`.
- `HuggingFaceEndpoint(...)` configures the `openai/gpt-oss-120b` text model,
  task, output-token limit, and token.
- `ChatHuggingFace(llm=llm)` wraps that LLM as a chat model.
- `invoke` asks for India's capital and `result.content` prints the answer.

This shows that a provider's base LLM can be adapted to a chat interface.
`max_new_tokens` limits generated output and is different from the prompt
length.

## `chatModelHug_local.py`: local model setup

- Import `ChatHuggingFace`, `HuggingFacePipeline`, and dotenv.
- `HuggingFacePipeline.from_model_id(...)` downloads/loads
  `TinyLlama/TinyLlama-1.1B-Chat-v1.0` and creates a local text-generation
  pipeline.
- `pipeline_kwargs={"max_new_tokens": 100}` limits generation.
- `ChatHuggingFace(llm=llm)` adapts the local pipeline to a chat model.

The script stops after construction. There is no `invoke`, so it does not yet
generate a response. Local inference avoids a hosted API call but requires
model download, disk space, memory, and compatible ML dependencies.

## Why model abstraction is beneficial

The common `invoke` shape lets prompts and chains be reused while swapping
providers. The trade-off is that authentication, model names, supported
features, and response convenience properties remain provider-specific and
must be checked.

