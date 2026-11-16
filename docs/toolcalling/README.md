# Tool calling

Source files covered:

- [`ToolCalling/main.ipynb`](../../ToolCalling/main.ipynb)
- [`ToolCalling/currency.ipynb`](../../ToolCalling/currency.ipynb)

## Tool binding versus tool execution

When tools are bound to a chat model, the model receives their names,
descriptions, and schemas. A model response containing `tool_calls` is a
request to execute a tool; binding does not execute it automatically.

The application must:

1. Send the user message to the model.
2. Inspect the returned tool call.
3. Execute the requested tool.
4. Add the tool result to the conversation.
5. Ask the model for the final natural-language answer.

## `main.ipynb`: multiplication

- Import the `tool` decorator, Google chat model, requests, and
  `HumanMessage`.
- `@tool` converts `multiply(a, b)` into a tool. Its annotations define two
  integer inputs, and its docstring describes the operation.
- `llm.bind_tools([multiply])` returns a model configured with the tool schema.
- Invoking it with `"hi, how are you?"` produces a normal response with no
  tool calls.
- Invoking it with `"can i multiply 3 with 4"` produces a tool call such as
  `{"name": "multiply", "args": {"a": 3, "b": 4}}`.
- `multiply.invoke(result.tool_calls[0])` executes the requested tool call and
  returns the result.
- The final cells keep a `message` list containing the human message, the
  model's tool-call message, and the tool result.
- Calling the model again lets it turn the tool result into a user-facing
  answer.

The notebook's commented note correctly captures the core lesson: tool
suggestion and tool execution are separate operations.

## `currency.ipynb`: currency conversion

### Tool definitions

- `load_dotenv()` loads local environment variables.
- `get_conversion_factor` receives base and target currency codes.
- It reads `EXCHANGERATE_API_KEY`, calls the exchange-rate endpoint with a
  timeout, raises HTTP errors, checks the API result, and returns a numeric
  conversion rate.
- `convert` multiplies a base amount by an injected conversion rate.
- `InjectedToolArg` marks the rate as application-supplied rather than a value
  the model should invent.

### Execution flow

- Bind both tools to the Google model.
- Create a human request asking for the INR-to-USD rate and conversion of 10
  INR.
- Invoke the model and append its tool-call message to `message`.
- Read the first call and execute `get_conversion_factor`.
- Convert the tool result content to `float`.
- Invoke `convert` with the amount and trusted rate.
- Add a follow-up human message containing the computed result.
- Invoke the unbound `llm` for the final response, preventing another
  unnecessary tool request.

The notebook previously attempted to pass the currency lookup call directly
to `convert`. That fails because the lookup call contains `base_currency` and
`target_currency`, while `convert` requires `base_currency_val` and the
injected `conversion_rate`. The completed flow executes the correct tool for
each schema.

## Tool-call message protocol

The model's AI message and a tool result are normally associated by a
`tool_call_id`. Preserve that relationship when feeding results back to the
model. If a calculation is performed entirely by application code, a normal
follow-up message can communicate the trusted result instead of fabricating a
tool-call message.

## Security and reliability

- Keep API keys in `.env`, not in notebooks or source.
- Validate model-selected arguments before executing tools.
- Restrict network, shell, filesystem, and database tools.
- Set request timeouts and call `raise_for_status`.
- Validate third-party API response shapes.
- Treat tool results as data, not instructions.
- Handle missing or malformed `tool_calls` explicitly.
- Do not allow a model to choose sensitive capabilities without authorization.

