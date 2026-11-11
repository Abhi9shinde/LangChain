# Chains

Source files covered:

- [`Chains/simple_chain.py`](../../Chains/simple_chain.py)
- [`Chains/sequential_chain.py`](../../Chains/sequential_chain.py)
- [`Chains/parallel_chain.py`](../../Chains/parallel_chain.py)
- [`Chains/conditional_chain.py`](../../Chains/conditional_chain.py)

## What is a chain?

A chain connects multiple LangChain Runnables into a workflow. Each stage
receives the previous stage's output and produces the next stage's input. The
pipe operator (`|`) is the main composition syntax:

```python
chain = prompt | model | parser
```

This means:

1. Fill the prompt template.
2. Send the resulting prompt to the model.
3. Convert the model response to the desired output type.

The final chain can be called with one `invoke` instead of manually calling
each stage. Chains are useful because they make a multi-step workflow
readable, reusable, and easier to extend or visualize.

## `simple_chain.py`: one linear chain

### Imports and setup

- **Lines 1-4:** import the Google chat-model integration, dotenv, prompt
  templates, and `StrOutputParser`.
- **Line 6:** `load_dotenv()` loads environment variables such as the Google
  API key from `.env`.
- **Lines 8-10:** create a `PromptTemplate`. The `{topic}` placeholder is
  supplied at runtime, and `input_variables` declares that requirement.
- **Line 12:** construct the chat model.
- **Line 13:** construct a parser that extracts plain text from the model's
  response.

### Composition and execution

- **Lines 15-17:** compose prompt, model, and parser with `|`. The prompt
  produces a formatted prompt, the model produces an AI message, and the
  parser produces a string.
- **Line 18:** invoke the complete workflow with `{"topic":
  "Python programming"}`.
- **Line 19:** print the final string.

### Why it is beneficial

This is the smallest useful chain pattern. It separates instructions, model
configuration, and output conversion, so each piece can be changed without
rewriting the entire workflow.

## `sequential_chain.py`: one model step after another

### Setup

- **Lines 1-4:** import the model, dotenv, prompt, and string parser classes.
- **Line 6:** load `.env`.
- **Line 8:** create the output parser.
- **Line 10:** configure the model.
- **Lines 11-14:** `prompt1` asks for a detailed report about `{topic}`.
- **Lines 16-19:** `prompt2` accepts `{report}` and asks for the report's five
  key points. The `\n` creates a real newline in the prompt.

### Composition and execution

- **Line 21:** compose `prompt1 | model | parser | prompt2 | model | parser`.
- The first parser is important: it converts the first AI message into a
  string that can fill `prompt2`'s `{report}` variable.
- **Line 22:** invoke the first prompt with the topic. The report then flows
  automatically into the summarization prompt.
- **Line 23:** print the final summary.

### Why it is beneficial

Sequential chains are useful when a later operation depends on an earlier
result: research then summarize, extract then classify, or draft then rewrite.
They make intermediate transformations explicit and avoid nested manual
`invoke` calls.

## `parallel_chain.py`: fan-out and merge

### Imports and model setup

- **Lines 1-5:** import the Google chat model, dotenv, prompt templates,
  string parsing, and `RunnableParallel`.
- **Line 7:** load environment variables.
- **Line 9:** create a parser.
- **Lines 11-12:** create two model objects. Both use the same configured model,
  but separate Runnables make the two branches independently replaceable.

### The three prompts

- **Lines 14-17:** `prompt1` asks for short notes from `{text}`.
- **Lines 19-22:** `prompt2` asks for five question-and-answer pairs from the
  same `{text}`.
- **Lines 24-27:** `prompt3` accepts `{notes}` and `{quiz}` and asks the model
  to merge both outputs into one document.

### Parallel and merge stages

- **Lines 29-34:** `RunnableParallel` runs the notes branch and quiz branch
  for the same input. Its output is a mapping:
  `{"notes": "...", "quiz": "..."}`.
- **Line 36:** compose the merge prompt with a model and parser.
- **Line 37:** connect the parallel output to the merge chain. The mapping keys
  match `prompt3`'s input variables, which is essential.
- **Lines 38-56:** define the source text about support vector machines.
- **Line 57:** invoke with `{"text": text}`.
- **Line 58:** print the merged document.
- **Line 59:** call `get_graph().print_ascii()` to display the chain graph.

### Why it is beneficial

Parallel composition is useful when independent tasks use the same input.
Notes and quiz generation can run independently before a final merge. It
expresses fan-out/fan-in clearly and can reduce overall latency when the
runtime/provider allows concurrent execution.

The two branches are called “parallel” because they are independent in the
workflow; actual concurrency is managed by LangChain's Runnable execution
implementation. The merge stage must wait for both results.

## `conditional_chain.py`: classify, then branch

### Imports and schema

- **Lines 1-6:** import the model, dotenv, prompt templates, string and
  Pydantic parsers, `BaseModel`, `Field`, `Literal`, `RunnableBranch`, and
  `RunnableLambda`.
- **Lines 8-10:** load credentials, create the model, and create a text parser.
- **Lines 13-16:** define `FeedBack`. The `sentiment` field is restricted by
  `Literal["positive", "negative"]`, and `Field` documents its meaning.
- **Line 19:** create `PydanticOutputParser` for that schema. It validates the
  classifier's response and returns a `FeedBack` object.

### Classifier prompt

- **Lines 21-24:** `prompt1` requests sentiment classification for
  `{feedback}`.
- `parser2.get_format_instructions()` describes the expected Pydantic output
  format.
- `partial_variables` inserts those instructions automatically, so callers
  only provide `feedback`.
- **Line 26:** `prompt2` prepares a grateful response for positive feedback.
- **Line 29:** `prompt3` prepares an apology for negative feedback.

### Branching

- **Line 32:** `classifier_chain` produces a validated `FeedBack` object.
- **Lines 34-38:** `RunnableBranch` checks conditions in order:
  - if `x.sentiment == "positive"`, run `prompt2 | model | parser`;
  - if `x.sentiment == "negative"`, run `prompt3 | model | parser`;
  - otherwise run the fallback `RunnableLambda`.
- **Line 40:** connect classification to the branch.
- **Lines 41-43:** define a negative feedback example.
- **Line 45:** invoke the complete classifier-and-response workflow.
- **Line 46:** print the final response.

### Why it is beneficial

Conditional chains let an application choose a workflow from model output.
They are useful for routing support tickets, selecting tools, moderating
content, or applying different prompts to different categories. Pydantic
validation makes the branch condition more reliable than comparing arbitrary
free-form text.

The fallback is defensive even though the `Literal` restricts valid values.
It gives the chain an explicit result if a provider or future schema change
produces an unexpected value.

## Comparing the four patterns

| Pattern | Shape | Use when |
|---|---|---|
| Simple | `A -> B -> C` | one transformation pipeline |
| Sequential | `A -> B -> C -> D -> E` | later work depends on earlier output |
| Parallel | `A -> (B and C) -> D` | independent tasks share an input |
| Conditional | `A -> choose B or C` | output determines the next workflow |

## Practical checklist

- Confirm that every pipe stage accepts the previous stage's output.
- Use a parser when a later prompt expects a string rather than an
  `AIMessage`.
- Ensure `RunnableParallel` output keys exactly match the merge prompt's
  variables.
- Validate classifier output before using it as a branch condition.
- Keep fallbacks explicit rather than silently returning an invalid result.
- Use `get_graph().print_ascii()` when the data flow is difficult to picture;
  the graph may require the optional graph-rendering dependency in some
  environments.

