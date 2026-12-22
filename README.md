# OpenAI Agents SDK Study

A collection of Python examples for studying the OpenAI Agents SDK. Each numbered file explores a specific concept, from creating a basic agent to using tools, specialist agents, sessions, guardrails, and tracing. Several examples use semiconductor testing as a learning context.

## Setup

Run these commands from the project directory. Use Python 3.11 or later for this study environment.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -U openai-agents pydantic
```

Before running an example, **export your OpenAI API key** in the same terminal:

```bash
export OPENAI_API_KEY="your-openai-api-key"
```

The scripts read the key from the environment. They do not automatically load a `.env` file. Keep your actual API key private and out of version control. Running examples makes API requests and may incur charges.

## Run an example

Start with the basic agent:

```bash
python 1_agent.py
```

Run any other example by its filename:

```bash
python 2_agent_with_tool.py
python 3_specialist_agents.py
python 7_streaming.py
```

Some scripts specify model names directly through `model=` or `RunConfig(model=...)`. Change those values to models available to your API account if needed.

## Examples

| File | What it demonstrates |
| --- | --- |
| [1_agent.py](1_agent.py) | Creating agents, running prompts, and configuring models. |
| [2_agent_with_tool.py](2_agent_with_tool.py) | Exposing a Python function with `@function_tool`. |
| [3_specialist_agents.py](3_specialist_agents.py) | Routing semiconductor test questions to specialist agents through handoffs. |
| [4_structured_output.py](4_structured_output.py) | Extracting structured output with a Pydantic model. |
| [5_local_context.py](5_local_context.py) | Passing application context to tools with `RunContextWrapper`. |
| [6_session.py](6_session.py) | Sharing conversation history across turns with `SQLiteSession`. |
| [7_streaming.py](7_streaming.py) | Printing text incrementally as streaming events arrive. |
| [8_sandbox.py](8_sandbox.py) | Using filesystem, shell, and memory capabilities, then resuming sandbox state. |
| [9_orchestration.py](9_orchestration.py) | Defining handoffs and agents as tools. This file only defines agents; it does not run a prompt or print output. |
| [10_guardrails.py](10_guardrails.py) | Validating input and handling a guardrail tripwire. |
| [11_human_review.py](11_human_review.py) | Pausing for tool approval and resuming a run. The example automatically approves interruptions in code. |
| [12_integrations.py](12_integrations.py) | Connecting to a local filesystem MCP server; also includes a commented hosted MCP configuration. |
| [13_trace.py](13_trace.py) | Grouping multiple agent runs inside one trace. |

## Additional setup

### Sandbox example

`8_sandbox.py` uses `agents.sandbox` and `UnixLocalSandboxClient`. Your installed SDK must provide those APIs. The example runs shell commands locally and currently instructs the agent to use `/opt/homebrew/bin/python3`; update that path to match your Python installation before running it.

### MCP example

`12_integrations.py` requires Node.js and `npx`. It launches `@modelcontextprotocol/server-filesystem` through `npx` and gives it access to a `sample_files` directory relative to the project directory.

Create a sample file before running it:

```bash
mkdir -p sample_files
printf 'Hello from the MCP example.\n' > sample_files/hello.txt
python 12_integrations.py
```

## Study approach

Work through the numbered examples, read the agent instructions, and change one prompt, tool, or configuration at a time to observe the effect. These scripts are learning exercises, with simplified tools and workflows intended for experimentation.

## Reference

- [OpenAI Agents SDK documentation](https://developers.openai.com/api/docs/guides/agents/sdk)
