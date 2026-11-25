# AI agents

Source files covered:

- [`Project/Multi-Agent-AI-Research-System/pipeline.py`](../../Project/Multi-Agent-AI-Research-System/pipeline.py)
- [`Project/Multi-Agent-AI-Research-System/agents.py`](../../Project/Multi-Agent-AI-Research-System/agents.py)
- [`Project/Multi-Agent-AI-Research-System/tool.py`](../../Project/Multi-Agent-AI-Research-System/tool.py)

## What an AI agent is

An AI agent combines a language model with instructions and tools. The model
can decide which tool call is useful, the application executes the tool, and
the model may use the result to continue. This differs from a simple prompt:
a simple prompt creates one response, while an agent can inspect data, perform
actions, and repeat until it reaches a result.

A LangChain agent is useful when the model must make a data-dependent decision.
It is less suitable for fixed sequences with predictable stages; a normal
Runnable chain is easier to test and control in that case.

## Project architecture

The project implements a multi-agent research pipeline:

```text
topic
  -> search agent -> recent web results
  -> reader agent -> scraped source text
  -> writer chain -> structured report
  -> critic chain -> review and feedback
  -> state dictionary
```

There are two agents and two chains:

- **Search agent:** chooses and executes the web-search tool.
- **Reader agent:** chooses and executes the URL scraping tool.
- **Writer chain:** transforms search and scrape evidence into a report.
- **Critic chain:** evaluates the generated report.

This is a fixed orchestration pipeline. The agents handle tool-assisted tasks,
but `pipeline.py` controls their order.

## `tool.py`: external capabilities

### Imports and setup

- `@tool` imports LangChain's tool decorator.
- `requests` performs HTTP requests for URL scraping.
- `BeautifulSoup` extracts text from HTML.
- `TavilyClient` performs web search.
- `load_dotenv()` loads API credentials from `.env`.
- `os.getenv("TAVILY_API_KEY")` supplies the Tavily key.
- `rich.print` is imported but not used in this file.

`TAVILY_API_KEY` must exist in the environment for a real search. Without it,
Tavily client construction or search invocation will fail.

### `web_search`

- `@tool` turns the function into a LangChain tool.
- `query: str` becomes the tool's input schema.
- The docstring tells the model what the tool does.
- `tavily_client.search(query, max_results=5)` requests five search results.
- The loop reads title, URL, and content from each result.
- Only the first 300 characters of each snippet are included.
- Results are separated with a visual `\n----\n` divider.
- Errors are returned as text beginning with `"Error during web search:"`.

This tool has a bounded result count and compact snippets, which keeps the
search response manageable. The snippet length is a display/transport limit;
the reader agent is intended to retrieve deeper source content afterward.

### `scrape_url`

- `url: str` is the URL argument exposed to the model.
- The docstring explains that it retrieves and cleans page text.
- `requests.get(url, timeout=8, ...)` makes the HTTP request.
- The timeout prevents an indefinitely blocked scrape.
- `BeautifulSoup(resp.text, "html.parser")` parses the HTML.
- Script, style, navigation, and footer elements are removed.
- `get_text(separator=" ", strip=True)` converts remaining HTML text into
  clean whitespace-separated text.
- `[:3000]` limits the returned content.
- Errors are returned as a descriptive string.

The code does not call `response.raise_for_status()`, so an HTTP 404 or 500
response can still be parsed as HTML rather than raised as an error. A future
production version should check the status before parsing and validate that
the URL is allowed.

## `agents.py`: model and component construction

### Shared model and imports

- `create_agent` builds a LangChain agent with a model and tools.
- `ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")` creates the shared
  model used throughout the project.
- `ChatPromptTemplate` defines structured writer and critic prompts.
- `StrOutputParser` extracts plain text from the writer and critic model
  responses.
- `load_dotenv()` loads API keys.
- `os` is imported but not used in this file.
- `web_search` and `scrape_url` are imported from `tool.py`.

Using one model object is convenient, but running several stages also means
several model calls and associated latency/cost.

### Search agent

`build_search_agent()` calls:

```python
create_agent(model=llm, tools=[web_search])
```

This creates an agent that can decide whether to call `web_search` and can
read the tool's returned titles, URLs, and snippets. The orchestrator supplies
the specific research request in `pipeline.py`.

### Reader agent

`build_reader_agent()` creates an agent with only `scrape_url`.

Giving an agent a narrow tool set makes its purpose clear: the reader should
identify a relevant URL and scrape it, rather than searching independently.

### Writer chain

`writer_prompt` contains:

- A system message assigning the expert research-writer role.
- A human message with the topic and gathered research.
- A requested structure: introduction, at least three findings, conclusion,
  and sources.

The chain:

```python
writer_prompt | llm | StrOutputParser()
```

first fills the template, then calls the model, then converts the AI response
to a string. `StrOutputParser` is necessary because the downstream critic
expects the report as text.

The prompt asks for URLs found in the research. It does not independently
verify that those URLs exist or that claims in the report are accurate.

### Critic chain

`critic_prompt` gives the model a strict review role and exact output format:

```text
Score: X/10
Strengths:
- ...
Areas to Improve:
- ...
One line verdict:
...
```

`critic_chain` pipes the prompt through the model and parser. The critic only
returns feedback in this project; it does not revise the report or send a
second writer pass.

## `pipeline.py`: orchestration

### Entry function

`run_research_pipeline(topic: str) -> dict` receives a topic and returns a
dictionary containing intermediate and final artifacts.

`state = {}` is a simple in-memory state store. It is local to one pipeline
run and contains no persistence or database.

### Step 1: search

- Print section headers.
- Build the search agent.
- Invoke it with a `"messages"` list containing a tuple:
  `("user", request)`.
- The tuple is converted into a human message by the agent framework.
- Ask for recent, reliable, detailed information.
- Read the final message with `search_results["messages"][-1].content`.
- Store it in `state["search_results"]`.
- Print the stored result.

The `-1` message is assumed to be the final agent response. That assumes the
agent invocation's message list places the final answer last.

### Step 2: reader

- Build a separate reader agent.
- Ask it to choose a relevant URL from the search result and scrape it.
- Only the first 800 characters of search results are included in the reader
  prompt.
- Invoke the reader and store the final message content as
  `state["scraped_content"]`.
- Print the scraped text.

Limiting search output to 800 characters controls prompt size but may hide
URLs and details needed for source selection. A production version could pass
structured search results or preserve source metadata.

### Step 3: writer

- Combine search results and scraped content into one research string.
- Invoke `writer_chain` with `{topic, research}`.
- Store the plain-text report in `state["report"]`.
- Print the report.

The writer sees search snippets and up to 3000 scraped characters, not
necessarily all source content. It should cite or distinguish evidence based
on what it actually received.

### Step 4: critic

- Invoke `critic_chain` with the report.
- Store the plain-text feedback in `state["feedback"]`.
- Print the critic result.
- Return the complete state dictionary.

The critic is a quality gate, but there is no loop that sends its feedback
back to the writer. Extending the project would require a revision stage or
loop with a stopping condition.

### Script entry point

```python
if __name__ == "__main__":
```

ensures the final prompt runs only when `pipeline.py` is executed directly,
not when it is imported. `input()` asks for a topic, then starts the pipeline.

## State flow

| Key | Producer | Type | Purpose |
|---|---|---|---|
| `search_results` | Search agent | text | Recent web evidence and URLs |
| `scraped_content` | Reader agent | text | Deeper content from one chosen source |
| `report` | Writer chain | text | Structured research report |
| `feedback` | Critic chain | text | Score, strengths, issues, verdict |

The state is a plain dictionary, so it is easy to inspect but does not add
automatic validation, retries, logging, or persistence.

## Agent versus chain behavior

| Component | Adaptive | Fixed sequence |
|---|---|---|
| Search agent | Chooses tool use | No |
| Reader agent | Chooses scraping target | No |
| Writer chain | No | Yes |
| Critic chain | No | Yes |

This hybrid design uses agents only where tool decisions are needed and chains
where prompts and fixed transformations are enough.

## Benefits

- Separates search, extraction, writing, and review responsibilities.
- Keeps tool definitions in one module.
- Reuses one model for the agents and chains.
- Produces intermediate artifacts useful for debugging.
- Makes the orchestration order visible in `pipeline.py`.

## Caveats and improvements

- There is no automatic writer revision based on critic feedback.
- Search and scrape tools return text even on failure.
- Scraping should use `raise_for_status()` and URL restrictions.
- Search, scrape, model, and agent calls need retries and structured error
  handling for reliable production use.
- Search and scraped evidence are truncated.
- The current project has no source verification or citation link validation.
- API secrets must remain in `.env` or another secret manager.
- Printing the full state is useful for learning but may expose sensitive
  source content in real applications.

