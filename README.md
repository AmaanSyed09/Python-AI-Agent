# Python AI Agent

This is my first AI project: a beginner-friendly command-line research assistant built in Python. The agent takes a research question from the terminal, uses an LLM through LangChain, can call external tools like DuckDuckGo Search and Wikipedia, and formats the final answer into a structured response.

## Features

- Command-line interface that asks what topic you want to research.
- Uses `gpt-4o-mini` through `langchain-openai`.
- LangChain tool-calling agent setup.
- DuckDuckGo web search tool for finding current information.
- Wikipedia tool for encyclopedia-style background research.
- Custom file-saving tool that can append research output to `research_output.txt`.
- Structured output with Pydantic using this schema:
  - `topic`
  - `summary`
  - `sources`
  - `tool_used`
- Environment variable support with `python-dotenv`.
- Commented code to help beginners understand each part.
- Optional Anthropic/Claude setup is included as a commented example.

## Project Structure

```text
.
├── main.py              # Main AI agent program
├── tools.py             # Search, Wikipedia, and save-to-file tools
├── requirements.txt     # Python dependencies
├── README.md            # Project documentation
├── virenv/              # Local virtual environment
```

## How It Works

1. `main.py` loads environment variables from a `.env` file.
2. A Pydantic model called `ResearchResponse` defines the expected output format.
3. `ChatOpenAI` creates the LLM connection.
4. A LangChain prompt tells the agent to act as a research assistant.
5. The agent is given access to tools from `tools.py`.
6. The user enters a research question in the terminal.
7. The agent decides which tools to use and returns structured research output.

## Requirements

- Python 3.10 or newer
- An OpenAI API key
- Internet access for DuckDuckGo and Wikipedia tools

## Setup

Create and activate a virtual environment:

```bash
python -m venv virenv
source virenv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```bash
touch .env
```

Add your OpenAI API key to `.env`:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

Use your own API key for this project. Do not share your API key with anyone, and do not upload your `.env` file to GitHub.

## Run the Project

```bash
python main.py
```

When prompted, type a research question:

```text
what can i help you research ? : latest uses of AI agents in education
```

## Main Files

### `main.py`

This file contains the main AI agent logic:

- Loads environment variables.
- Defines the structured response format with Pydantic.
- Creates the OpenAI chat model.
- Builds the LangChain prompt.
- Registers the available tools.
- Runs the agent executor.
- Parses the final response into the expected structure.

### `tools.py`

This file defines the tools the agent can use:

- `DuckDuckGo_Search`: searches the web.
- `wikipedia_tool`: searches Wikipedia.
- `save_text_to_file`: saves research output to a text file with a timestamp.

## Dependencies

The project uses:

- `langchain`
- `langchain-community`
- `langchain-openai`
- `langchain-anthropic`
- `python-dotenv`
- `pydantic`
- `wikipedia`
- `duckduckgo-search`

## Notes

- The project currently uses `gpt-4o-mini`.
- The Anthropic/Claude setup is present as commented example code.
- Generated files like `__pycache__`, `virenv`, and `research_output.txt` should usually not be committed to Git.

## What I Learned

This project helped me learn the basics of:

- Building an AI agent in Python.
- Using LangChain agents and tools.
- Connecting an app to an LLM.
- Creating custom tools.
- Using web search and Wikipedia as agent tools.
- Structuring LLM output with Pydantic.
- Managing API keys with environment variables.

## Reference

Course tutorial: [Build an AI Agent from Scratch in Python](https://www.youtube.com/watch?v=bTMPwUgLZf0)
