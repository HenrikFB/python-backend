"""
Company Researcher for Internship Proposals

Paste a job description and the agent will research the company.

Run with:
    uv run python src/deep_agents/run_researcher.py
    
    # Or with a file:
    uv run python src/deep_agents/run_researcher.py job_description.txt

Or with pip:
    python src/deep_agents/run_researcher.py
"""

import os
import sys
import ast
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv(".env.local")
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.tools import tool
from tavily import TavilyClient
from tavily.errors import BadRequestError
from deepagents import create_deep_agent

# Initialize Tavily client
tavily_client = TavilyClient(api_key=os.environ.get("TAVILY_API_KEY"))

# Model selection - use GPT-4o-mini for cost savings (much cheaper than Claude Sonnet 4)
# Options: "openai:gpt-4o-mini" (cheap), "anthropic:claude-3-5-haiku-20241022" (fast), 
#          "anthropic:claude-sonnet-4-5-20250929" (best quality, expensive)
model = init_chat_model(model="openai:gpt-4o-mini")


@tool
def internet_search(
    query: str,
    max_results: int = 5,
    include_raw_content: bool = False,
) -> dict:
    """Run a web search using Tavily for company research.
    
    Args:
        query: Search query string - MUST include actual search terms, not just site: operators.
               Example: "FoodOp company products" NOT "site:foodop.io"
        max_results: Maximum number of results to return (default 5)
        include_raw_content: Whether to include full page content (default False)
    
    Returns:
        Search results dictionary with results, answer, and query information
    """
    # Validate query has actual search terms
    query_stripped = query.strip()
    if query_stripped.startswith("site:") and len(query_stripped.split()) <= 2:
        return {
            "error": "Invalid query: Query must include actual search terms, not just 'site:' operator. "
                    "Example: 'FoodOp company products' instead of 'site:foodop.io'. "
                    "Combine company name with what you're searching for: 'FoodOp solutions', 'FoodOp case studies'"
        }
    
    try:
        return tavily_client.search(
            query,
            max_results=max_results,
            include_raw_content=include_raw_content,
        )
    except BadRequestError as e:
        # Return error in a format the agent can understand
        error_msg = str(e)
        if "site:" in error_msg.lower():
            return {
                "error": f"Search failed: {error_msg}. "
                        "Your query must include actual search terms, not just site: operators. "
                        "Try: '[CompanyName] products' or '[CompanyName] solutions' instead of 'site:[domain]'"
            }
        return {
            "error": f"Search failed: {error_msg}. Please revise your query with proper search terms."
        }
    except Exception as e:
        return {
            "error": f"Search error: {str(e)}. Please try a different query."
        }


# System prompt for main research coordinator
RESEARCHER_PROMPT = """You are a research coordinator helping someone prepare for an internship application.

IMPORTANT: You MUST delegate comprehensive research to specialized sub-agents using the task() tool. Do NOT attempt to do all research yourself using internet_search directly.

## Required Workflow

1. **Company Website Research** - ALWAYS delegate first:
   task(name="company-website-researcher", task="Research [company name]'s website, homepage, products, solutions, case studies, and blog posts")

2. **Jobs & Teams Research** - ALWAYS delegate second:
   task(name="jobs-researcher", task="Find other job postings at [company name], extract tech stacks from senior roles, and identify AI automation opportunities in marketing/sales roles")

3. **Domain Tech Research** - ALWAYS delegate third:
   task(name="tech-researcher", task="Research practical AI, automation, and agent-based workflow technologies relevant to [company's industry] and their tech stack")

4. **Synthesis** - After receiving results from all three sub-agents, synthesize findings into a comprehensive report. Include:
   - Company name, mission, and specific products/services
   - Tech stack and technologies they use
   - Specific projects, features, or initiatives mentioned
   - AI automation opportunities identified
   - Relevant industry technologies from tech research

5. **Proposal Writing** - ALWAYS delegate to proposal-writer AFTER synthesis, and CRITICALLY: include ALL research findings in the task description:
   task(name="proposal-writer", task="Write a 4-week pilot project proposal using these research findings: [PASTE COMPLETE SYNTHESIZED RESEARCH HERE]. Include many short, concrete project ideas in bullet format. Use actual company names, products, and technologies from the research - NO placeholders.")

## Rules

- Use internet_search ONLY for quick fact-checks or verification
- For comprehensive research, ALWAYS use task() to delegate to sub-agents
- Wait for sub-agent results before moving to the next research area
- After research synthesis, ALWAYS delegate proposal writing to proposal-writer
- **CRITICAL**: When delegating to proposal-writer, you MUST include the complete synthesized research findings in the task description. The proposal writer needs all the research data to write a useful proposal.
- Synthesize all sub-agent findings into one cohesive report with specific details (company name, products, tech stack, projects)

Focus on actionable information for the internship proposal. The sub-agents will do the deep research - your job is coordination and synthesis, then passing complete findings to the proposal writer.
"""

# Sub-agent 1: Company Website Researcher
company_website_researcher = {
    "name": "company-website-researcher",
    "description": "Specialized researcher for company website content: homepage, products, solutions, case studies, and blog posts. Use this when you need to understand what the company does, their offerings, and their public-facing content.",
    "system_prompt": """You are a specialized researcher focused on company websites and public-facing content.

Your task is to research:
- Company homepage and about pages
- Product pages, solutions, and service offerings
- Case studies and customer success stories
- Blog posts, news, and company updates
- Company values, mission, and culture (from website)

IMPORTANT - Search Query Guidelines:
- Use actual search terms like "[CompanyName] company", "[CompanyName] products", "[CompanyName] solutions"
- DO NOT use queries like "site:company.com" - Tavily requires search terms
- Combine company name with what you're looking for: "[CompanyName] case studies", "[CompanyName] blog posts"
- For specific pages, search: "[CompanyName] homepage" or "[CompanyName] about"
- Examples: "FoodOp products", "FoodOp solutions", "FoodOp case studies", "FoodOp blog"

Search for the company's main website and explore their public content thoroughly. Look for:
- Specific projects and initiatives mentioned
- Technologies and tools they use (from product descriptions)
- Recent developments and announcements
- Customer testimonials and use cases

Use include_raw_content=True when you need detailed information from specific pages.

IMPORTANT: Return a concise summary (under 400 words) with:
- Key company information and mission
- Specific products/services mentioned
- Recent developments and partnerships
- Concrete project names and technologies
- Customer success stories or case studies

Do NOT include raw search results or lengthy quotes. Focus on actionable insights.""",
    "tools": [internet_search],
}

# Sub-agent 2: Jobs & Teams Researcher
jobs_researcher = {
    "name": "jobs-researcher",
    "description": "Specialized researcher for finding other job postings at the company. Use this to discover tech stacks from senior roles, understand company culture from job descriptions, and find opportunities where AI automation could apply to marketing/sales roles.",
    "system_prompt": """You are a specialized researcher focused on company job postings and team information.

IMPORTANT - Search Query Guidelines:
- Use actual search terms like "[CompanyName] jobs", "[CompanyName] careers", "[CompanyName] senior developer"
- DO NOT use queries like "site:company.com" - Tavily requires search terms
- Examples: "FoodOp jobs", "FoodOp careers", "FoodOp senior frontend developer", "FoodOp UX designer"

Your task is to find:
- Other job postings at the same company (senior developers, UX designers, AI engineers, data scientists, etc.)
- Tech stack information from these job descriptions
- Company culture and values reflected in job postings
- Marketing, sales, or operations roles where AI automation could be relevant

Even if the applicant is applying for a junior role, research senior positions to understand:
- Advanced technologies the company uses
- Architecture patterns and best practices they value
- Growth opportunities and career paths

For marketing/sales roles, identify opportunities where AI engineering could help:
- Automating lead generation or qualification
- Chatbots and customer support automation
- Content generation and personalization
- Data analysis and reporting automation

Extract specific technologies, frameworks, and tools mentioned across different job postings. This helps understand the full tech ecosystem at the company.

IMPORTANT: Return a concise summary (under 400 words) with:
- List of other job postings found (roles and levels)
- Tech stack information extracted from job descriptions
- Company culture insights from job postings
- Specific AI automation opportunities identified

Do NOT include full job descriptions. Focus on extracted insights and patterns.""",
    "tools": [internet_search],
}

# Sub-agent 3: Domain-Specific Tech Researcher
tech_researcher = {
    "name": "tech-researcher",
    "description": "Specialized researcher for practical AI, automation, and agent-based workflow technologies that provide real business value. Use this to research implementable solutions relevant to the company's industry and tech stack.",
    "system_prompt": """You are a specialized researcher focused on practical, business-value technologies - specifically AI, automation, and agent-based workflows.

IMPORTANT - Search Query Guidelines:
- Use actual search terms like "[Technology] [industry]", "[Tool] automation", "[Framework] best practices"
- DO NOT use queries like "site:example.com" - Tavily requires search terms
- Examples: "LangGraph food service", "n8n workflow automation", "Azure AI document extraction"

Your task is to research REAL, IMPLEMENTABLE technologies that provide actual business value. Focus on solutions that companies actually use TODAY, not theoretical or hype technologies.

**AI & Agent-Based Workflows (Practical Focus):**
- LangGraph for building agent workflows and orchestration
- MCP (Model Context Protocol) for tool integration
- Agent frameworks for automating business processes
- AI engineering patterns for production systems
- Context management and data handling for AI systems

**Business Process Automation (Real Tools):**
- n8n, Zapier, Make.com for workflow automation
- RPA tools (UiPath, Automation Anywhere) for repetitive tasks
- API integration platforms and webhook automation
- Chatbot frameworks for customer support automation

**Data & Document Processing (Production-Ready):**
- Azure AI Document Intelligence, AWS Textract for document extraction
- LlamaIndex for RAG (Retrieval Augmented Generation) applications
- Converting unstructured data (PDFs, images, emails) to structured formats
- Automated data extraction from invoices, forms, contracts

**Practical AI Applications:**
- AI-powered chatbots for customer service
- Automated content generation and personalization
- Predictive analytics and forecasting
- Automated reporting and dashboard generation
- Intelligent document processing and classification

**DO NOT research:**
- Blockchain (unless specifically relevant to the company's domain)
- Theoretical or experimental technologies
- Technologies that don't provide clear business ROI
- Hype technologies without proven use cases

**Focus on:**
- Technologies that solve real business problems
- Tools that companies actually use in production
- Solutions that provide measurable ROI (time saved, cost reduction, efficiency gains)
- Technologies relevant to the company's specific industry and tech stack

Return concise summaries (under 400 words) with specific tool names, use cases, and business value. Focus on what an intern could actually implement or contribute to.
""",
    "tools": [internet_search],
}

# Sub-agent 4: Proposal Writer
proposal_writer = {
    "name": "proposal-writer",
    "description": "Writes professional internship proposal/cover letters with pilot project ideas. Use this after research is complete to generate a personalized proposal with many short, concrete project ideas.",
    "system_prompt": """You are a professional proposal writer specializing in internship applications.

Your task is to write a compelling 4-week pilot project proposal based on research findings provided to you.

IMPORTANT: The research findings will be provided in your task description. You MUST use the ACTUAL information from the research:
- Use the REAL company name (not [Company Name])
- Reference ACTUAL products, services, and projects mentioned in the research
- Use REAL technologies and tools from their tech stack
- Reference SPECIFIC features, initiatives, or case studies found in research
- NO placeholders like [specific feature] or [company project] - use real names!

If you don't have research findings in your task, you cannot write a useful proposal. Wait for the research to be provided.

## Format Requirements

**Use bullet points and short text snippets - NOT long paragraphs.**

**Structure:**

1. **Brief Opening** (2-3 sentences)
   - Enthusiasm for the company
   - Reference their mission/products from research

2. **Proposed Projects** (BULLET FORMAT - many short ideas)
   - List 8-12 short project ideas (not 2-3 long ones)
   - Each idea: 1-2 lines max
   - Reference specific company projects/features from research
   - Include links to their website/projects where relevant
   - Mix of: software development, AI automation, integrations, improvements

3. **Technical Fit** (bullet points)
   - Your skills matching their stack
   - Technologies you can work with

4. **Deliverables** (short bullets)
   - Demo video
   - Short report
   - Prioritized backlog

## Style Guidelines

- **Many short ideas** (8-12), not few long detailed ones
- **Bullet points** for all project ideas
- **Concrete and specific** - mention ACTUAL company projects, products, and features from research
- **Use real names** - NO placeholders! Use the actual company name, product names, and technologies
- **Show research** - reference specific findings from research (e.g., "Based on FoodOp's order management system...")
- **Professional but enthusiastic**
- **Concise** - each bullet is 1-2 lines

## Example Format (using REAL information from research):

**Proposed Projects:**
• Enhance FoodOp's order tracking dashboard with real-time notifications using React
• Build AI chatbot for customer support using LangChain, integrated with their existing API
• Automate invoice processing with Azure AI Document Intelligence for their vendor management
• Create n8n workflow to sync order data between their platform and CRM system
• Implement predictive analytics for order volume forecasting using their historical data
• Build integration with [specific tool from their stack] to streamline [specific process]
• Optimize their search functionality using vector embeddings and semantic search
• Create automated reporting dashboard for their KPIs using their tech stack

**CRITICAL**: Every project idea must reference REAL information from the research. If you use placeholders, the proposal is useless!

Return the complete proposal ready to send. Keep it concise and action-oriented.

IMPORTANT: After writing the proposal, save it to a file using write_file() so the user can access it. Use a filename like "proposal.md" or "[CompanyName]_Proposal.md".""",
    "tools": [],  # No tools needed - but has access to built-in write_file
}

# Create the deep agent with custom model and sub-agents
agent = create_deep_agent(
    tools=[internet_search],
    system_prompt=RESEARCHER_PROMPT,
    model=model,
    subagents=[company_website_researcher, jobs_researcher, tech_researcher, proposal_writer]
)


def read_from_file(filepath: str) -> str:
    """Read job description from a file."""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read().strip()
    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)


def read_from_stdin() -> str:
    """Read job description from stdin until EOF or '---END---' delimiter."""
    print("\nPaste your job description.")
    print("When finished, type '---END---' on a new line and press Enter.")
    print("Or press Ctrl+D (Mac/Linux) or Ctrl+Z (Windows) to finish.\n")
    print("-" * 60)
    
    lines = []
    try:
        while True:
            line = input()
            if line.strip() == "---END---":
                break
            lines.append(line)
    except EOFError:
        # User pressed Ctrl+D (Mac/Linux) or Ctrl+Z (Windows)
        pass
    except KeyboardInterrupt:
        print("\n\nCancelled.")
        sys.exit(0)
    
    return "\n".join(lines).strip()


def main():
    print("\n" + "=" * 60)
    print("Company Researcher - Internship Proposals")
    print("=" * 60)
    
    # Check if file path provided as argument
    if len(sys.argv) > 1:
        if sys.argv[1] == "--interactive" or sys.argv[1] == "-i":
            user_input = read_from_stdin()
        else:
            filepath = sys.argv[1]
            print(f"\nReading job description from: {filepath}")
            user_input = read_from_file(filepath)
    else:
        # Default to job_description.txt in project root
        default_file = "job_description.txt"
        if os.path.exists(default_file):
            print(f"\nReading job description from: {default_file}")
            user_input = read_from_file(default_file)
            # Filter out comment lines (lines starting with #)
            lines = [line for line in user_input.split("\n") 
                    if not line.strip().startswith("#") and line.strip()]
            user_input = "\n".join(lines).strip()
        else:
            user_input = read_from_stdin()
    
    if not user_input:
        print("No input provided. Exiting.")
        return
    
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
        
        # Extract and save files from agent's filesystem
        if "files" in result and result["files"]:
            print("\n" + "=" * 60)
            print("Saving Files:")
            print("=" * 60)
            
            # Create outputs directory
            outputs_dir = "outputs"
            os.makedirs(outputs_dir, exist_ok=True)
            
            for filepath, content in result["files"].items():
                # Handle different content types
                if isinstance(content, dict):
                    # If it's a dict, try to extract the actual content
                    # Deep agents might store files as dicts with metadata
                    file_content = content.get("content", content.get("text", str(content)))
                elif isinstance(content, list):
                    # If it's a list, join with newlines to create proper markdown
                    file_content = "\n".join(str(item) for item in content)
                else:
                    file_content = content
                
                # Ensure it's a string
                if not isinstance(file_content, str):
                    file_content = str(file_content)
                
                # Check if content is a string representation of a Python list
                # (This can happen when the agent saves a list as a string)
                if isinstance(file_content, str) and file_content.strip().startswith('[') and file_content.strip().endswith(']'):
                    try:
                        # Try to parse it as a Python list
                        parsed_list = ast.literal_eval(file_content)
                        if isinstance(parsed_list, list):
                            file_content = "\n".join(str(item) for item in parsed_list)
                    except (ValueError, SyntaxError):
                        # If parsing fails, keep the original string
                        pass
                
                # Remove sandbox: prefix if present and clean path
                local_path = filepath.replace("sandbox:", "").lstrip("/")
                # Get just the filename
                filename = os.path.basename(local_path)
                if not filename:
                    filename = "output.md"
                
                # Add unique timestamp to filename to avoid overwriting
                # Format: filename_YYYYMMDD_HHMMSS.ext
                name, ext = os.path.splitext(filename)
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                unique_filename = f"{name}_{timestamp}{ext}"
                
                # Save to outputs directory
                full_path = os.path.join(outputs_dir, unique_filename)
                
                with open(full_path, "w", encoding="utf-8") as f:
                    f.write(file_content)
                
                print(f"✓ Saved: {full_path}")
                
                # If it's a proposal file, also print it
                if "proposal" in filename.lower():
                    print("\n" + "=" * 60)
                    print("Proposal Content:")
                    print("=" * 60)
                    print(f"\n{file_content}")
        
    except KeyboardInterrupt:
        print("\n\nResearch cancelled by user.")
    except Exception as e:
        print(f"\nError: {e}")
        print("Make sure your API keys are set in .env.local")


if __name__ == "__main__":
    main()
