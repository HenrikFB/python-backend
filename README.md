# AI Engineering Playground

Experimenting with LangChain deep agents, multi-agent workflows, and company research.

## Setup

### Option 1: UV (Recommended - faster)

```bash
# Install UV (one-time)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Create venv and install dependencies
uv sync

# Run scripts
uv run python src/deep_agents/run_basic.py
```

### Option 2: pip

```bash
# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run scripts
python src/deep_agents/run_basic.py
```

## Environment Variables

1. Copy `.env.example` to `.env.local`
2. Fill in your API keys
3. Rename to `.env` or the scripts will load `.env.local`

## Project Structure

```
src/
├── deep_agents/           # Deep Agents experiments
│   ├── run_basic.py       # Basic quickstart example
│   └── run_researcher.py  # Research agent for job descriptions
│
├── workflows/             # Multi-agents / Sequential chains
│   └── run_chain.py       # Placeholder for later
│
└── open_research/         # Reference to LangChain open_deep_research
    └── README.md
```

## How to Run

| Script | Description |
|--------|-------------|
| `src/deep_agents/run_basic.py` | Basic deep agent - asks a simple question |
| `src/deep_agents/run_researcher.py` | Input your job description, get company research |
| `src/workflows/run_chain.py` | Placeholder for workflow experiments |

## Links

- [Deep Agents Quickstart](https://docs.langchain.com/oss/python/deepagents/quickstart)
- [Deep Agents from Scratch](https://github.com/langchain-ai/deep-agents-from-scratch)
- [Open Deep Research](https://github.com/langchain-ai/open_deep_research)
