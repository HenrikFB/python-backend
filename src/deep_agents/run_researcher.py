"""
Company Researcher for Internship Proposals

Paste a job description and the agent will research the company.

Run with:
    uv run python src/deep_agents/run_researcher.py

Or with pip:
    python src/deep_agents/run_researcher.py
"""

import os
from typing import Literal
from dotenv import load_dotenv

# Load environment variables
load_dotenv(".env.local")
load_dotenv()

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


# System prompt for company research
RESEARCHER_PROMPT = """You are a research assistant helping someone prepare for an internship application.

Given a job description or company information, your task is to:
1. Research the company thoroughly
2. Find their website, products, services, and recent projects
3. Identify opportunities where the applicant could contribute
4. Look for specific projects or initiatives mentioned on their website

You have access to an internet search tool. Use it to gather relevant information.

## `internet_search`

Use this to search for company information. You can specify:
- max_results: Number of results (default 5)
- topic: "general", "news", or "finance"
- include_raw_content: Whether to include full page content (useful for detailed research)

Be thorough but concise. Focus on actionable insights for the internship proposal.
"""

# Create the deep agent
agent = create_deep_agent(
    tools=[internet_search],
    system_prompt=RESEARCHER_PROMPT
)


def main():
    print("\n" + "=" * 60)
    print("Company Researcher - Internship Proposals")
    print("=" * 60)
    print("\nPaste a job description or company URL.")
    print("The agent will research the company for your proposal.")
    print("\nType 'quit' to exit.\n")
    print("-" * 60)
    
    while True:
        print("\nPaste your job description (press Enter twice when done):")
        
        lines = []
        while True:
            line = input()
            if line.lower() in ["quit", "exit", "q"]:
                print("Goodbye!")
                return
            if line == "" and lines and lines[-1] == "":
                break
            lines.append(line)
        
        user_input = "\n".join(lines).strip()
        
        if not user_input:
            continue
        
        print("\n" + "=" * 60)
        print("Researching... (this may take a moment)")
        print("=" * 60 + "\n")
        
        try:
            result = agent.invoke({
                "messages": [{
                    "role": "user", 
                    "content": f"Research this company for my internship proposal:\n\n{user_input}"
                }]
            })
            
            # Print the agent's response
            response = result["messages"][-1].content
            print("\n" + "=" * 60)
            print("Research Results:")
            print("=" * 60)
            print(f"\n{response}")
            
        except Exception as e:
            print(f"\nError: {e}")
            print("Make sure your API keys are set in .env.local")


if __name__ == "__main__":
    main()
