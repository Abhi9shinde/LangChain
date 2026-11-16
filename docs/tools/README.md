# Tools

Source files covered:

- [`Tools/builtIn/main.py`](../../Tools/builtIn/main.py)
- [`Tools/Custom%20Tools/main.py`](../../Tools/Custom%20Tools/main.py)
- [`Tools/toolkit/main.py`](../../Tools/toolkit/main.py)

## What a tool is

A tool is a callable operation exposed through a schema that an LLM can
choose to request. The tool performs deterministic work or accesses an
external system; the model decides when it is useful, but the application
controls execution and should validate inputs and outputs.

## Built-in tools: `Tools/builtIn/main.py`

### DuckDuckGo example

- The commented import loads `DuckDuckGoSearchRun`.
- `DuckDuckGoSearchRun()` creates a web-search tool.
- `.invoke("What is the capital of France?")` runs a search.
- The result is printed.

### Shell example

- The commented import loads `ShellTool`.
- `ShellTool()` creates a tool that can execute shell commands.
- `.invoke("echo Hello, World!")` runs a command.

These are convenient integrations, but they have security implications. Search
tools access the network, and shell tools can execute commands. Use allowlists,
permissions, sandboxing, and human approval before exposing powerful tools to
an untrusted model or user.

## Custom tools: `Tools/Custom Tools/main.py`

### `@tool` decorator

- The commented `@tool` decorator converts `multiply(a, b)` into a LangChain
  tool.
- Type annotations become part of the input schema.
- The docstring becomes the tool description shown to the model.
- `.invoke({"a": 3, "b": 4})` executes it.
- `.name`, `.description`, and `.args` expose its generated metadata.

### `StructuredTool` and Pydantic

- `MultiplyInput(BaseModel)` declares validated `a` and `b` fields.
- `Field` adds required-field metadata and descriptions.
- `StructuredTool.from_function` wraps a normal function with an explicit
  name, description, and Pydantic `args_schema`.
- This is useful when the input contract needs stronger validation or richer
  field documentation than simple annotations provide.

### `BaseTool`

- `MultiplyTool(BaseTool)` defines tool metadata as class attributes.
- `args_schema` points to `MultiplyInput`.
- `_run` implements the actual operation.
- Instantiating `MultiplyTool` creates the tool.
- `.invoke` validates input and calls `_run`.

The three styles demonstrate a progression from concise declaration to full
customization. The active example uses `BaseTool`; the other approaches are
commented learning examples.

## Toolkit: `Tools/toolkit/main.py`

- The `@tool` decorator creates `add` and `multiply`.
- `MathToolkit.get_tools` returns both tools as a group.
- `toolkit.get_tools()` retrieves the collection.
- The loop prints each tool's name and description.

A toolkit is useful for organizing related capabilities and passing a selected
set of tools to a model or agent. Grouping also makes permissions easier to
review than exposing every tool globally.

## Tool design principles

- Give every tool a precise name and docstring.
- Use type annotations or a Pydantic schema.
- Validate external input.
- Set timeouts for network calls.
- Return structured, predictable results.
- Avoid exposing unrestricted shell or filesystem access.
- Log failures explicitly and do not silently return success-shaped data.

