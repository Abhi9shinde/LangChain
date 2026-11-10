# Output parsers

Source files covered:

- [`OutputParsers/stroutputParser.py`](../../OutputParsers/stroutputParser.py)
- [`OutputParsers/jsonoutputParser.py`](../../OutputParsers/jsonoutputParser.py)

An output parser converts a model response into a form the application can
use. Models naturally produce text; parsers make the next chain step
predictable.

## `StrOutputParser`

The example first shows a commented two-prompt implementation, then the
active chained version.

### Commented approach

- Create a Hugging Face endpoint and wrap it with `ChatHuggingFace`.
- Create `template1` for a detailed report with `{topic}`.
- Invoke `template1`, send its result to the model, and put the report into
  `template2` through `{text}`.
- Invoke the model a second time to obtain a summary.

This works conceptually but requires manually managing each intermediate
value.

### Active approach

- Import `ChatOpenAI`, dotenv, `PromptTemplate`, and `StrOutputParser`.
- Load environment variables and construct `ChatOpenAI()`.
- `template1` asks for a detailed report.
- `template2` asks for a five-line summary and accepts the first result.
- `StrOutputParser()` extracts plain text from the model's message.
- `template1 | model | parser | template2 | model | parser` composes the
  complete report-then-summary workflow.
- `chain.invoke({"topic": "black hole"})` supplies the first template's input.
- `print(result)` displays the final string.

The pipe composition is beneficial because it removes boilerplate and makes
the data flow explicit. The strings use `/n` in `template2`; a newline escape
should be `\n`, so the current prompt contains a literal slash-n sequence.

## `JsonOutputParser`

- Construct a Hugging Face endpoint and chat wrapper.
- `JsonOutputParser()` creates a parser that can produce JSON-compatible data.
- The prompt has `{topic}` plus `{format_instruction}`.
- `parser.get_format_instructions()` generates instructions describing the
  expected JSON format.
- `partial_variables` injects those instructions automatically, so callers
  only provide `topic`.
- `template | model | parser` creates a prompt/model/parser chain.
- `invoke` requests five facts about a black hole.
- The parser output should already be the parsed value. The final
  `parser.parse(result.content)` parses the raw message again and may fail or
  be redundant depending on the integration. Prefer `print(result)` after
  verifying the parser's return type.

## Parser versus validation

Parsing checks/decodes a response format. It does not automatically guarantee
that every field has the business meaning your application needs. For stronger
contracts, use a schema such as Pydantic with structured output and handle
validation errors explicitly.

