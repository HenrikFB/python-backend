"""
Basic Deep Agent Example

Run with:
    uv run python src/deep_agents/run_basic.py

Or with pip:
    python src/deep_agents/run_basic.py
"""

import os
from typing import Literal
from dotenv import load_dotenv

# Load environment variables
load_dotenv(".env.local")
load_dotenv()  # Fallback to .env

from tavily import TavilyClient
from deepagents import create_deep_agent

# Initialize Tavily client
tavily_client = TavilyClient(api_key=os.environ.get("TAVILY_API_KEY"))


def internet_search(
    query: str,
    max_results: int = 5,
    topic: Literal["general", "news", "finance"] = "general",
    include_raw_content: bool = False,
):
    """Run a web search using Tavily."""
    return tavily_client.search(
        query,
        max_results=max_results,
        include_raw_content=include_raw_content,
        topic=topic,
    )


# System prompt for the agent
SYSTEM_PROMPT = """You are an expert researcher. Your job is to conduct thorough research and provide helpful information.

You have access to an internet search tool as your primary means of gathering information.

## `internet_search`

Use this to run an internet search for a given query. You can specify:
- max_results: Number of results to return (default 5)
- topic: "general", "news", or "finance"
- include_raw_content: Whether to include full page content
"""

# Create the deep agent
agent = create_deep_agent(
    tools=[internet_search],
    system_prompt=SYSTEM_PROMPT
)


def main():
    print("\n" + "=" * 60)
    print("Deep Agent - Basic Example")
    print("=" * 60)
    print("\nType your question (or 'quit' to exit):\n")
    
    while True:
        user_input = input("\nYou: ").strip()
        
        if user_input.lower() in ["quit", "exit", "q"]:
            print("Goodbye!")
            break
        
        if not user_input:
            continue
        
        print("\nAgent is thinking...\n")
        
        try:
            result = agent.invoke({
                "messages": [{"role": "user", "content": user_input}]
            })
            
            # Print the agent's response
            response = result["messages"][-1].content
            print(f"\nAgent: {response}")
            
        except Exception as e:
            print(f"\nError: {e}")
            print("Make sure your API keys are set in .env.local")


if __name__ == "__main__":
    main()
