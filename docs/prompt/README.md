# Prompts and conversations

Source files covered:

- [`Prompt/chatPromptTemplate.py`](../../Prompt/chatPromptTemplate.py)
- [`Prompt/prompt_generator.py`](../../Prompt/prompt_generator.py)
- [`Prompt/prompt_ui.py`](../../Prompt/prompt_ui.py)
- [`Prompt/chatBot/messages.py`](../../Prompt/chatBot/messages.py)
- [`Prompt/chatBot/chatBot.py`](../../Prompt/chatBot/chatBot.py)

## What a prompt is

A prompt is the instruction and context sent to a model. A prompt template
keeps stable instructions in one place while leaving named variables for
runtime input. This improves reuse, readability, and consistency.

## `chatPromptTemplate.py`

- Import `ChatPromptTemplate`.
- Build two role-labelled messages: a system message saying the model is a
  `{domain}` expert and a human message asking about `{topic}`.
- `invoke` fills both variables and returns a `ChatPromptValue`.
- `print` displays the generated messages. No model is called in this file.

The role distinction is important: system instructions establish behavior,
while human messages carry the request.

## `prompt_generator.py`

- `PromptTemplate` contains a multiline research-paper summarization prompt.
- `{paper_input}`, `{style_input}`, and `{length_input}` are runtime variables.
- The instructions request mathematical details, intuitive code snippets,
  analogies, and an explicit fallback when information is missing.
- `validate_template=True` checks that the declared variables match the
  placeholders.
- `template.save("template.json")` serializes the template for later reuse.

Persisting a prompt separates prompt authoring from application code. The
generated [`template.json`](../../template.json) records the template text,
variables, format, and validation setting.

## `prompt_ui.py`

- Imports Streamlit, dotenv, the Google chat model, and prompt helpers.
- `st.header` labels the page.
- Each `st.selectbox` collects a paper, explanation style, and length.
- `ChatGoogleGenerativeAI` configures the model.
- `load_prompt("template.json")` restores the saved template.
- The commented block demonstrates two separate `invoke` calls: one to create
  a prompt and one to call the model.
- The active button block composes `template | chatMode`, invokes it with the
  three selected values, and displays `result.text`.

This is beneficial because the UI gathers structured user choices while the
prompt remains reusable. The chain is created only after the button is
pressed, which is simple for a learning example.

## `messages.py`

- Import `SystemMessage`, `HumanMessage`, and `AIMessage`.
- Configure a Google chat model.
- Start `messages` with a system instruction and a human question.
- Invoke the model with the list of messages.
- Append the returned AI response to preserve the conversation transcript.
- Print the resulting list.

This demonstrates that conversation history is just an ordered list of
messages. The model sees the roles and content together.

## `chatBot.py`

- Configure the same Google chat model and initialize history with a system
  message.
- Repeatedly read `userInput` from the terminal.
- Append each input as a `HumanMessage`.
- If the lowercased input is `"exit"`, stop.
- Otherwise invoke the model with the entire history, append an
  `AIMessage`, and print the response.
- Print the final history after the loop.

The example demonstrates multi-turn memory without a database. Notice that the
exit message is appended before the exit check; move the check before the
append if the sentinel should not appear in history. A production chatbot
also needs input/error handling, token-history limits, and a safe way to
terminate provider calls.

