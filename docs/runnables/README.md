# Runnables

Source files covered:

- [`Runnables/runnableSequence.py`](../../Runnables/runnableSequence.py)
- [`Runnables/runnableParallel.py`](../../Runnables/runnableParallel.py)
- [`Runnables/runnablePassThrough.py`](../../Runnables/runnablePassThrough.py)
- [`Runnables/runnableLambda.py`](../../Runnables/runnableLambda.py)
- [`Runnables/runnableBranch.py`](../../Runnables/runnableBranch.py)

## What is a Runnable?

A Runnable is a LangChain component with a standard execution interface such
as `invoke`. Prompts, models, parsers, and composition helpers can therefore
be connected consistently. The pipe operator is convenient syntax for creating
sequences, while explicit Runnable classes make the workflow structure clear.

## `runnableSequence.py`

- Import the model, dotenv, prompt/parser classes, and `RunnableSequence`.
- Load environment variables.
- Build a prompt that accepts `{topic}`.
- Construct a Google chat model and `StrOutputParser`.
- `RunnableSequence(prompt, model, parser)` runs the three stages in order.
- `invoke({"topic": "Python programming"})` executes the sequence and prints
  the final string.

This is equivalent to `prompt | model | parser`. The explicit class is useful
when teaching or constructing a sequence programmatically.

## `runnableParallel.py`

- Build two prompt/model/parser sequences: one for a tweet and one for a
  LinkedIn post.
- `RunnableParallel({"tweet": ..., "linkedin": ...})` runs both branches with
  the same input mapping.
- `invoke({"topic": "AI"})` returns a mapping with `tweet` and `linkedin`.

Parallel execution is useful when outputs are independent. The dictionary
keys become the output contract, so consumers should use those exact names.

## `runnablePassThrough.py`

- Create a joke-generation sequence.
- `RunnableParallel` creates two outputs:
  - `"joke": RunnablePassthrough()` forwards the generated joke unchanged.
  - `"explanation": RunnableSequence(...)` sends the same joke into an
    explanation prompt.
- The final sequence first generates a joke and then fans that string out to
  both branches.

`RunnablePassthrough` is useful when one input must be preserved while another
branch transforms it. Without it, the original value would not be included in
the final mapping.

## `runnableLambda.py`

- `wordCount(text)` returns the number of whitespace-separated words.
- `RunnableSequence` creates a joke generator.
- `RunnableParallel` preserves the joke and applies `RunnableLambda(wordCount)`
  to the same output.
- The final sequence invokes the joke generator, then returns a mapping with
  the generated joke and its word count.

`RunnableLambda` adapts ordinary Python functions into Runnable components.
The function must accept the value produced by the previous stage and return
the value expected by the next stage.

## `runnableBranch.py`

- Construct a prompt, model, and parser for a one-line joke.
- `RunnableSequence` creates the linear joke chain.
- `RunnableBranch` is not used here; this file demonstrates a sequence that
  invokes the joke chain and prints the result.

The filename suggests branching, but the current source uses
`RunnableSequence`, not `RunnableBranch`. This is a useful reminder to learn
from the executable code rather than the filename.

## Runnable design rules

- Know the input and output type of every stage.
- Add `StrOutputParser` when a later prompt expects text.
- Use `RunnableParallel` only for independent branches.
- Use `RunnablePassthrough` to retain an input alongside transformed output.
- Wrap small deterministic Python transformations with `RunnableLambda`.
- Use `RunnableSequence` or `|` for ordered dependencies.

