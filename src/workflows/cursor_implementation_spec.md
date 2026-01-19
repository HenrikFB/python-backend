# Company Research Agent - Implementation Specification
**For Cursor/Claude Opus 4 Implementation**

---

## Project Goal

Build an AI agent that **researches companies** and **generates personalized pilot project proposals** for 4-week internship cover letters during unemployment in Denmark.

**Core Philosophy:**
- **Reasoning over hardcoding** - LLM makes decisions, not if/else statements
- **Prompt-driven architecture** - Logic lives in prompts, easy to fine-tune
- **Modular & simple** - Clear responsibilities per node
- **Cost-effective** - Use free tools (Crawl4AI, DuckDuckGo), not expensive APIs

**Key Innovation:**
Dynamic multi-agent research with context isolation - simple companies get single research agent, complex multi-domain companies get multiple specialized research agents with supervisor coordination.

---

## High-Level Architecture

```
USER INPUT
  ├─ Job Description URL
  └─ Personal Style Notes (how I write cover letters)
       ↓
PARSE & EXTRACT
  ├─ Extract company URL from job description (LLM)
  ├─ Extract tech stack from job description
  └─ Initialize state
       ↓
RESEARCH ORCHESTRATOR (LLM Decision Point)
  ├─ Analyze company complexity
  └─ Decide: Single agent OR Multiple agents?
       ↓
       ├─────────────────┬─────────────────┐
       ↓                 ↓                 ↓
  SINGLE AGENT      MULTIPLE AGENTS   (Supervisor Pattern)
       ↓                 ↓
       ↓            ┌────┴─────┬─────┬─────┐
       ↓            ↓          ↓     ↓     ↓
       ↓          Agent1    Agent2  Agent3  Agent4
       ↓            ↓          ↓     ↓     ↓
       └────────────┴──────────┴─────┴─────┘
                    ↓
           SYNTHESIS & FILTERING
             (Compress, remove redundancy, filter relevance)
                    ↓
           DOMAIN ANALYSIS
             (Map to templates: energy/GIS, compliance, etc.)
                    ↓
           PROJECT IDEA GENERATOR
             (3 specific pilot project proposals)
                    ↓
           COVER LETTER GENERATOR
             (Pilot-project focused, not CV listing)
                    ↓
              FINAL OUTPUT
```

---

## Tech Stack

**Framework:** LangGraph (not DeepAgents - we need custom web search)

**Web Search:**
- DuckDuckGo API (free, no API key)
- Crawl4AI (free, open-source, LLM-ready output)

**LLM:**
- Default: OpenAI GPT-4o or GPT-4o-mini
- Configurable for other providers (Anthropic, etc.)

**Pattern:** 
- Supervisor-Worker (LangGraph Send API)
- Evaluator-Optimizer (for iteration)
- State management with TypedDict

---

## State Schema

```python
from typing import TypedDict, Literal, Annotated
import operator

class ResearchState(TypedDict):
    """Main state that flows through the graph"""
    
    # Input
    job_url: str
    job_description: str
    company_url: str
    company_name: str
    tech_stack: list[str]
    user_notes: str  # User's personal style/preferences
    
    # Research Orchestration
    research_approach: Literal["single", "multi"]
    research_tasks: list[dict]  # For multi-agent
    
    # Research Results (from agents)
    research_results: Annotated[list[dict], operator.add]  # Multiple agents write here
    
    # Synthesis
    synthesized_research: dict
    filtered_opportunities: list[dict]
    
    # Domain Analysis
    domain_type: str  # "energy_gis", "compliance", "security", etc.
    matched_template: str
    
    # Project Generation
    project_ideas: list[dict]
    
    # Final Output
    cover_letter: str
    metadata: dict  # iterations, costs, etc.
```

---

## Node Definitions (Pseudo-code)

### Node 1: Parse Input

```python
async def parse_input(state: ResearchState) -> dict:
    """
    Extract company info from job description
    
    Uses LLM to:
    1. Extract company name
    2. Find/infer company main URL
    3. Extract tech stack mentioned in job description
    4. Identify job role/focus
    """
    
    PROMPT = """
    Job Description: {job_description}
    
    Extract:
    1. Company name
    2. Company website URL (if mentioned, otherwise infer domain)
    3. Tech stack/technologies mentioned
    4. Job role type
    
    Return JSON: {company_name, company_url, tech_stack, role_type}
    """
    
    extracted = await llm.with_structured_output(CompanyInfo).invoke(PROMPT)
    
    # If URL not found, search for it
    if not extracted.company_url:
        search_result = await search_web(f"{extracted.company_name} official website")
        extracted.company_url = search_result[0]['url']
    
    return {
        "company_name": extracted.company_name,
        "company_url": extracted.company_url,
        "tech_stack": extracted.tech_stack
    }
```

### Node 2: Research Orchestrator (Decision Point)

```python
async def research_orchestrator(state: ResearchState) -> Command:
    """
    LLM decides: Single agent or multiple specialized agents?
    
    Decision based on:
    - Company complexity
    - Number of distinct domains/industries
    - Amount of information needed
    """
    
    # First, quick scan of homepage
    homepage_content = await crawl_single_page(state['company_url'])
    
    ORCHESTRATOR_PROMPT = """
    Company: {company_name}
    URL: {company_url}
    Homepage Summary: {homepage_content[:2000]}
    Job Role: {role_type}
    
    DECISION CRITERIA:
    
    Use SINGLE research agent if:
    - Company has 1-2 clear focus areas
    - Small/medium company
    - Simple, focused domain (e.g., local business, consulting firm)
    - Example: "Danish pizzeria" → single agent
    
    Use MULTIPLE research agents if:
    - Company operates in 3+ distinct domains
    - Large corporation with multiple divisions
    - Multi-industry focus
    - Example: "Semco Maritime (oil & gas + renewables + defense + digital)" → multi agents
    
    WHY MULTIPLE AGENTS:
    Context isolation. Researching "oil & gas" and "renewable energy" simultaneously
    causes context clash. Better to isolate each domain into separate research agent.
    
    Return JSON:
    {
      "approach": "single" | "multi",
      "reasoning": "...",
      "research_tasks": [
        {
          "agent_name": "...",
          "focus_area": "...",
          "search_targets": ["domain_tech", "career_pages", "cases", ...]
        }
      ]
    }
    """
    
    decision = await llm.with_structured_output(ResearchPlan).invoke(ORCHESTRATOR_PROMPT)
    
    if decision.approach == "single":
        return Command(goto="single_research_agent")
    else:
        return Command(
            update={"research_tasks": decision.research_tasks},
            goto="multi_research_supervisor"
        )
```

### Node 3a: Single Research Agent

```python
async def single_research_agent(state: ResearchState) -> dict:
    """
    Conducts comprehensive research on company
    Iterates until it has enough information
    """
    
    findings = {}
    max_iterations = 10
    
    for iteration in range(max_iterations):
        # Self-evaluation: Do I have enough info?
        EVAL_PROMPT = """
        Task: Research {company_name} for cover letter pilot project proposals
        
        Current Findings: {findings}
        
        Completion Criteria:
        ✓ Understand what they DO (services, solutions)
        ✓ Know their industry/domain
        ✓ Found 3+ specific projects/cases
        ✓ Identified technology opportunities
        ✓ Found automation/AI opportunities
        
        Do I have enough information?
        
        Return JSON: {"complete": bool, "missing": str, "next_search": str}
        """
        
        evaluation = await llm.invoke(EVAL_PROMPT)
        
        if evaluation.complete:
            break
        
        # Execute search based on what's missing
        search_results = await execute_search_strategy(
            query=evaluation.next_search,
            company_url=state['company_url'],
            company_name=state['company_name']
        )
        
        findings.update(search_results)
    
    return {
        "research_results": [{
            "agent": "single",
            "findings": findings,
            "iterations": iteration + 1
        }]
    }
```

### Node 3b: Multi-Agent Supervisor

```python
async def multi_research_supervisor(state: ResearchState) -> list[Send]:
    """
    Spawns multiple specialized research agents
    Each works on isolated sub-topic
    """
    
    # Use LangGraph Send API to spawn workers
    return [
        Send("research_worker", {
            "task": task,
            "company_url": state['company_url'],
            "company_name": state['company_name']
        })
        for task in state['research_tasks']
    ]
```

### Node 3c: Research Worker (for multi-agent)

```python
async def research_worker(state: WorkerState) -> dict:
    """
    Individual research agent focused on one sub-topic
    """
    
    task = state['task']
    findings = {}
    max_iterations = 8
    
    for iteration in range(max_iterations):
        # Focused evaluation for this sub-topic only
        WORKER_EVAL_PROMPT = """
        Sub-topic: {task.focus_area}
        Current Findings: {findings}
        
        Do I have enough information about {task.focus_area}?
        - Need 2+ specific examples
        - Understand their approach
        - Identified opportunities
        
        Return JSON: {"complete": bool, "next_search": str}
        """
        
        evaluation = await llm.invoke(WORKER_EVAL_PROMPT)
        
        if evaluation.complete:
            break
        
        # Search focused on this sub-topic only
        search_results = await execute_focused_search(
            query=evaluation.next_search,
            focus=task.focus_area,
            company_url=state['company_url']
        )
        
        findings.update(search_results)
    
    # Write to shared state (operator.add merges all workers)
    return {
        "research_results": [{
            "agent": task.agent_name,
            "focus": task.focus_area,
            "findings": findings,
            "iterations": iteration + 1
        }]
    }
```

### Node 4: Synthesis & Filtering

```python
async def synthesize_and_filter(state: ResearchState) -> dict:
    """
    Combines all research results
    Removes redundancy
    Filters for relevance to cover letter
    """
    
    all_research = state['research_results']
    
    SYNTHESIS_PROMPT = """
    Research from {len(all_research)} agent(s):
    {format_research_results(all_research)}
    
    Job Role: {state['role_type']}
    Tech Stack: {state['tech_stack']}
    
    SYNTHESIZE into coherent company profile:
    
    1. Core Business (What they actually DO)
    2. Industry & Domain
    3. Technology Approach
    4. Current Projects/Cases (specific examples)
    5. Opportunities for AI/Automation
    
    CRITICAL - Relevance Filtering:
    Only include information useful for pilot project proposals:
    ✅ Concrete pain points
    ✅ Manual processes
    ✅ Data-heavy workflows
    ✅ Repetitive tasks
    ✅ Integration opportunities
    
    ❌ Generic company values
    ❌ HR buzzwords
    ❌ Vague mission statements
    
    Remove redundancy if multiple agents found same information.
    
    Return JSON with structured company profile.
    """
    
    synthesis = await llm.with_structured_output(CompanyProfile).invoke(SYNTHESIS_PROMPT)
    
    return {
        "synthesized_research": synthesis,
        "filtered_opportunities": synthesis.opportunities
    }
```

### Node 5: Domain Analysis & Template Selection

```python
async def analyze_domain(state: ResearchState) -> dict:
    """
    Maps company to domain-specific template
    Determines which experience/examples to emphasize
    """
    
    DOMAIN_MAPPING_PROMPT = """
    Company Profile: {state['synthesized_research']}
    Job Tech Stack: {state['tech_stack']}
    
    SELECT DOMAIN TEMPLATE:
    
    ENERGY_GIS:
    If: energy, maritime, geographic, offshore, properties
    Emphasize: GIS experience (ArcGIS), IoT sensors, geospatial AI
    
    HARDWARE_IOT:
    If: hardware, manufacturing, production, machines, IoT
    Emphasize: Hardware background, IoT integration, edge computing
    
    SECURITY_DEVSECOPS:
    If: security, cybersecurity, infosec
    Emphasize: F# functional programming, DevSecOps, AppSec, local LLM
    
    COMPLIANCE_NIS2:
    If: compliance, regulatory, audit, ESG
    Emphasize: NIS2 course, compliance automation, Responsibly.ai example
    
    DOCUMENT_AUTOMATION:
    If: finance, audit, legal, public sector, municipalities
    Emphasize: Document extraction, Azure AI, automated classification
    
    AI_AUTOMATION:
    Default: General AI & automation projects
    
    Return JSON: {
      "domain_type": "...",
      "reasoning": "...",
      "emphasis_points": [...]
    }
    """
    
    domain_analysis = await llm.invoke(DOMAIN_MAPPING_PROMPT)
    
    return {
        "domain_type": domain_analysis.domain_type,
        "matched_template": domain_analysis.emphasis_points
    }
```

### Node 6: Project Idea Generator

```python
async def generate_project_ideas(state: ResearchState) -> dict:
    """
    Generates 3 specific pilot project proposals
    Each is 4-week, independent, with clear deliverables
    """
    
    PROJECT_GENERATOR_PROMPT = """
    Company: {state['company_name']}
    Domain: {state['domain_type']}
    Opportunities: {state['filtered_opportunities']}
    User Notes: {state['user_notes']}
    
    Generate 3 PILOT PROJECT proposals for 4-week internship during unemployment.
    
    CRITICAL RULES:
    1. Focus on PROJECTS I'll build, not experience I have
    2. Sound INTERESTING and solution-focused
    3. Independent work (no company resources needed)
    4. Specific deliverables: Demo video + report + backlog
    
    ALWAYS INCORPORATE (from user notes):
    - AI and agent-based workflows
    - Business process automation (n8n, RPA)
    - Document extraction (Azure AI, LlamaIndex/Landing AI)
    - Unstructured → structured data conversion
    - Graph databases for semantic search
    - Agent orchestration patterns (LangGraph)
    
    PROJECT TEMPLATE:
    
    "4-Week Pilot: [Catchy, Specific Title]
    
    Problem: [Specific company pain point from research]
    
    Solution Approach:
    Week 1: [Data collection, setup, research]
    Week 2: [Core development, POC]
    Week 3: [Integration, testing]
    Week 4: [Demo, documentation, backlog]
    
    Technology Stack:
    - [Specific tech matching their stack]
    - [AI/automation tools]
    - [Cloud/infrastructure]
    
    Deliverables:
    - Demo video showing [specific capability]
    - Report with [metrics/findings]
    - Prioritized backlog for production scaling
    
    Value: [Concrete benefit - time saved, accuracy improved, etc.]"
    
    TONE:
    🚀 Enthusiastic about solving their problems
    💡 Specific about technical approach
    🎯 Clear about value delivered
    
    NOT:
    ❌ Generic "AI solution"
    ❌ Vague "automation opportunity"
    ❌ Lists of technologies without purpose
    
    Generate 3 ranked project ideas.
    Return JSON with structured project proposals.
    """
    
    projects = await llm.with_structured_output(ProjectProposals).invoke(PROJECT_GENERATOR_PROMPT)
    
    return {"project_ideas": projects.proposals}
```

### Node 7: Cover Letter Generator

```python
async def generate_cover_letter(state: ResearchState) -> dict:
    """
    Final cover letter generation
    Integrates everything into cohesive letter
    """
    
    COVER_LETTER_PROMPT = """
    Company: {state['company_name']}
    Domain: {state['domain_type']}
    Research: {state['synthesized_research']}
    Projects: {state['project_ideas']}
    User Style: {state['user_notes']}
    
    Generate cover letter in Danish (or English if specified).
    
    STRUCTURE:
    
    1. OPENING (2-3 sentences)
       "Hej [Company],"
       - Express genuine interest
       - Reference specific company project/initiative from research
       - Hook them immediately
    
    2. PILOT PROJECT PROPOSAL (MAIN SECTION - 60% of letter)
       "Jeg vil også gerne foreslå et selvstændigt 4-ugers pilotprojekt – 
       uden behov for ressourcer fra jeres side (ledighedspraktik)."
       
       Present 2-3 projects:
       - Clear title
       - Specific problem from company
       - Concrete solution approach
       - Deliverables
       
    3. HOW THESE HELP (Benefits to Company)
       - Concrete value delivered
       - Match to their stated needs
       - Quick wins + long-term opportunities
    
    4. RELEVANT BACKGROUND (Brief - 10% of letter)
       - ONLY if directly relevant to proposed projects
       - Focus on HOW you can help
       - NO CV listing
       
       Examples:
       ✓ "Experience with Azure AI for document extraction (NyKapital project)"
       ✓ "Built RAG chatbot with semantic search (AMU JUUL project)"
       ✗ "I have 5 years experience in software development"
       ✗ "Skilled in Python, React, Node.js" (unless directly relevant)
    
    5. CLOSING
       "Jeg leverer en kort rapport med en demovideo og en prioriteret backlog, 
       der viser quick wins og langsigtede udviklingsmuligheder."
    
    TONE RULES:
    ✅ Professional but enthusiastic
    ✅ Specific examples from company research
    ✅ Focus on WHAT I'LL BUILD
    ✅ Solution-focused language
    
    ❌ Don't list experience like CV
    ❌ Don't be generic
    ❌ Don't use buzzwords without concrete examples
    ❌ Don't sound desperate
    
    CRITICAL: Sound interesting. Make them think "Wow, this person really 
    researched us and has specific ideas that could help."
    
    Generate full cover letter.
    """
    
    letter = await llm.invoke(COVER_LETTER_PROMPT)
    
    return {
        "cover_letter": letter.content,
        "metadata": {
            "research_agents_used": len(state['research_results']),
            "total_iterations": sum(r['iterations'] for r in state['research_results']),
            "domain_matched": state['domain_type']
        }
    }
```

---

## Web Search Implementation

### Search Strategy (6 Targets)

```python
async def execute_search_strategy(query: str, company_url: str, company_name: str) -> dict:
    """
    Executes comprehensive search across 6 target areas
    """
    
    search_targets = {
        "domain_tech": search_domain_and_tech,
        "tech_capabilities": search_tech_capabilities,
        "yc_startups": search_similar_startups,
        "career_pages": search_career_opportunities,
        "third_party_tools": search_integrations,
        "customer_service": search_customer_opportunities
    }
    
    results = {}
    
    for target_name, search_func in search_targets.items():
        try:
            results[target_name] = await search_func(query, company_url, company_name)
        except Exception as e:
            results[target_name] = {"error": str(e)}
    
    return results
```

### Search Target 1: Domain & State-of-Art Tech

```python
async def search_domain_and_tech(query: str, company_url: str, company_name: str) -> dict:
    """
    Search for company domain/industry and state-of-art technologies
    """
    
    # Step 1: DuckDuckGo search
    search_queries = [
        f"site:{company_url} about services solutions",
        f"{company_name} industry domain technology",
        f"{company_name} what they do"
    ]
    
    urls = []
    for q in search_queries:
        results = await duckduckgo_search(q, max_results=3)
        urls.extend([r['href'] for r in results])
    
    # Step 2: Crawl with Crawl4AI
    content = await crawl_urls_with_crawl4ai(urls)
    
    # Step 3: Extract with LLM
    EXTRACTION_PROMPT = """
    Company: {company_name}
    Content: {content}
    
    Extract:
    1. Industry/Domain (specific, not generic)
    2. What they do (services, solutions)
    3. State-of-art tech in this domain
    
    State-of-Art Examples (GOOD):
    ✅ Automation (n8n, RPA)
    ✅ AI Engineering (LlamaIndex, LangGraph)
    ✅ Forecasting, predictive analytics
    ✅ Geospatial AI (ArcGIS)
    ✅ Compliance tech (automated ESG reporting)
    ✅ Document intelligence (Azure AI)
    ✅ Graph databases (semantic search)
    
    ❌ NOT: Blockchain, crypto, generic buzzwords
    
    Return JSON.
    """
    
    extracted = await llm.invoke(EXTRACTION_PROMPT)
    
    return {
        "domain": extracted.domain,
        "services": extracted.services,
        "state_of_art_tech": extracted.state_of_art_tech
    }
```

### Search Target 4: Career Pages (Important for Automation Ideas)

```python
async def search_career_opportunities(query: str, company_url: str, company_name: str) -> dict:
    """
    Analyze career pages for automation opportunities
    """
    
    # Find career page
    career_urls = await duckduckgo_search(
        f"site:{company_url} careers jobs vacancies",
        max_results=5
    )
    
    # Crawl career pages
    career_content = await crawl_urls_with_crawl4ai([u['href'] for u in career_urls])
    
    # Analyze for automation opportunities
    CAREER_ANALYSIS_PROMPT = """
    Career Page Content: {career_content}
    
    Analyze job listings for AI/automation opportunities.
    
    LOOK FOR PATTERNS:
    - Manual/repetitive tasks
    - "Go through..." (images, documents, data)
    - "Review..." (contracts, applications)
    - "Coordinate..." (projects, schedules)
    - Data-heavy processes
    - Document/image processing
    
    TRANSFORM TO PROJECTS:
    
    Example:
    Job: "Student Construction QA - go through images from construction sites 
          and note wall types"
    
    → Project: "Automated Construction QA with Computer Vision
       - Azure AI Vision for image analysis
       - Automated wall type classification
       - Position tracking and reporting
       - 4-Week POC with accuracy metrics"
    
    Return JSON with opportunities and proposed projects.
    """
    
    opportunities = await llm.invoke(CAREER_ANALYSIS_PROMPT)
    
    return {
        "career_opportunities": opportunities.opportunities,
        "automation_projects": opportunities.projects
    }
```

### Crawl4AI Integration

```python
async def crawl_urls_with_crawl4ai(urls: list[str]) -> dict:
    """
    Crawl multiple URLs with Crawl4AI
    Returns LLM-ready markdown content
    """
    
    from crawl4ai import AsyncWebCrawler, CrawlerRunConfig
    
    results = {}
    
    async with AsyncWebCrawler() as crawler:
        for url in urls:
            try:
                result = await crawler.arun(
                    url=url,
                    config=CrawlerRunConfig(
                        cache_mode="enabled",
                        word_count_threshold=10,
                        # Return clean markdown
                        remove_overlay_elements=True
                    )
                )
                
                results[url] = {
                    "markdown": result.markdown,
                    "links": result.links[:20],  # Top 20 links
                    "title": result.title
                }
            except Exception as e:
                results[url] = {"error": str(e)}
    
    return results
```

---

## LangGraph Implementation Structure

```python
from langgraph.graph import StateGraph, START, END
from langgraph.types import Send, Command

# Build graph
workflow = StateGraph(ResearchState)

# Add all nodes
workflow.add_node("parse_input", parse_input)
workflow.add_node("research_orchestrator", research_orchestrator)
workflow.add_node("single_research_agent", single_research_agent)
workflow.add_node("multi_research_supervisor", multi_research_supervisor)
workflow.add_node("research_worker", research_worker)
workflow.add_node("synthesize_and_filter", synthesize_and_filter)
workflow.add_node("analyze_domain", analyze_domain)
workflow.add_node("generate_project_ideas", generate_project_ideas)
workflow.add_node("generate_cover_letter", generate_cover_letter)

# Define flow
workflow.add_edge(START, "parse_input")
workflow.add_edge("parse_input", "research_orchestrator")

# research_orchestrator uses Command to route
# It will dynamically go to either single_research_agent or multi_research_supervisor

# Single agent path
workflow.add_edge("single_research_agent", "synthesize_and_filter")

# Multi-agent path
# multi_research_supervisor spawns workers with Send API
# All workers automatically merge at synthesize_and_filter

workflow.add_edge("synthesize_and_filter", "analyze_domain")
workflow.add_edge("analyze_domain", "generate_project_ideas")
workflow.add_edge("generate_project_ideas", "generate_cover_letter")
workflow.add_edge("generate_cover_letter", END)

# Compile
app = workflow.compile()
```

---

## Key Prompts (Complete)

### USER_NOTES_TEMPLATE (User Input Field)

```
PERSONAL_NOTES = """
Writing Style:
- Always emphasize pilot projects, NOT experience
- Focus on AI automation and engineering solutions
- Sound interesting and solution-focused
- Professional but enthusiastic tone

Cover Letter Rules:
- 4-week internship during unemployment (ledighedspraktik)
- No company resources needed (selvstændigt arbejde)
- Always include: demo video + report + prioritized backlog

AI & Engineering Concepts to ALWAYS Include:
- AI and agent-based workflows (LangGraph, multi-agent)
- Business process automation (n8n, RPA)
- Document extraction (Azure AI, LlamaIndex, Landing AI)
- Unstructured → structured data conversion
- Graph databases for semantic search
- Agent orchestration and context engineering
- MCP and Agent2Agent protocols

Experience to Reference:
- AMU JUUL chatbot (RAG, semantic search, voice bot)
- NyKapital PDF extraction (menu-to-JSON processing)
- Aisel compliance project (Azure OpenAI)
- GIS experience at Dynatest
- F# functional programming for security
- NIS2 compliance course

Domain-Specific Emphasis:
- Energy/Maritime → GIS, IoT sensors, geospatial AI
- Hardware/IoT → Hardware background, edge computing
- Security → F# functional programming, DevSecOps, AppSec
- Compliance → NIS2, Responsibly.ai example (ESG automation)
- Documents/Finance → Document intelligence, Azure AI

Language:
- Danish for Danish companies
- English for international companies
"""
```

---

## Integration with Open Deep Research Patterns

**DON'T clone the repo. USE these patterns:**

1. **Supervisor-Worker Pattern**
   - Use LangGraph `Send` API
   - Multiple workers write to shared state with `operator.add`
   - Automatic merging at synthesis node

2. **Evaluator-Optimizer for Iteration**
   - Each research agent self-evaluates
   - Continues searching if incomplete
   - Max 8-10 iterations per agent

3. **Compression Strategy**
   - Synthesize node compresses all research
   - Filter for relevance
   - Remove redundancy

4. **Context Isolation**
   - Each research worker has own state
   - Focus on single sub-topic
   - Prevents context clash

---

## Project Structure

```
cover_letter_agent/
├── src/
│   ├── __init__.py
│   ├── graph.py              # Main LangGraph definition
│   ├── state.py              # State schemas
│   ├── nodes/
│   │   ├── __init__.py
│   │   ├── parse_input.py
│   │   ├── research_orchestrator.py
│   │   ├── research_agents.py
│   │   ├── synthesis.py
│   │   ├── domain_analysis.py
│   │   ├── project_generator.py
│   │   └── cover_letter_generator.py
│   ├── tools/
│   │   ├── __init__.py
│   │   ├── web_search.py     # DuckDuckGo integration
│   │   ├── crawl4ai_tools.py # Crawl4AI integration
│   │   └── search_strategies.py  # 6 search targets
│   └── prompts/
│       ├── __init__.py
│       ├── orchestrator.py   # Orchestrator prompts
│       ├── research.py       # Research agent prompts
│       ├── synthesis.py      # Synthesis prompts
│       ├── projects.py       # Project generation prompts
│       └── cover_letter.py   # Cover letter prompts
├── tests/
│   └── test_with_real_companies.py
├── examples/
│   ├── semco_maritime.py     # Complex multi-domain example
│   └── topas_explorer.py     # Simple single-domain example
├── requirements.txt
├── .env.example
└── README.md
```

---

## Key Dependencies

```txt
langgraph>=0.2.0
langchain>=0.3.0
langchain-openai>=0.2.0
crawl4ai>=0.4.0
duckduckgo-search>=6.0.0
playwright>=1.45.0  # For Crawl4AI
pydantic>=2.0.0
python-dotenv>=1.0.0
```

---

## Usage Example

```python
from cover_letter_agent import app

# Run the agent
result = await app.ainvoke({
    "job_url": "https://semcomaritime.career.emply.com/ad/...",
    "user_notes": PERSONAL_NOTES  # From template above
})

# Output
print(result["cover_letter"])
print(f"Research agents used: {result['metadata']['research_agents_used']}")
print(f"Total iterations: {result['metadata']['total_iterations']}")
```

---

## Success Criteria

**The system successfully:**

1. ✅ Extracts company info from job description URL
2. ✅ Decides single vs multi-agent research approach
3. ✅ Conducts thorough company research (iterating until complete)
4. ✅ Synthesizes findings and filters for relevance
5. ✅ Maps company to appropriate domain template
6. ✅ Generates 3 specific, relevant pilot project proposals
7. ✅ Produces cover letter that sounds interesting (not CV-like)
8. ✅ Integrates user's personal style and preferences
9. ✅ Uses free tools (Crawl4AI, DuckDuckGo) - cost-effective
10. ✅ Completes in 2-5 minutes per application

**Quality Indicators:**
- Research mentions specific company projects/cases
- Projects are concrete with clear deliverables
- Cover letter references actual company initiatives
- Sounds enthusiastic and solution-focused
- NOT generic (could only apply to this specific company)

---

## Implementation Notes for Cursor/Claude

**Architecture Decisions:**
- Use LangGraph, NOT DeepAgents (need custom web search)
- Supervisor-worker pattern for multi-agent
- Evaluator-optimizer for iteration
- State-based (not filesystem-based)

**Web Search:**
- DuckDuckGo for finding URLs (free)
- Crawl4AI for content extraction (free, LLM-ready)
- 6 specific search targets (domain, career pages, etc.)

**LLM Usage:**
- Research: GPT-4o-mini (cost-effective)
- Generation: GPT-4o (quality)
- All decisions: LLM reasoning (not hardcoded if/else)

**Prompt-Driven:**
- All logic in prompts, not Python
- Easy to fine-tune by editing prompt files
- Each node has clear prompt template

**Testing:**
- Test with real companies: Semco Maritime (complex), Topas Explorer (simple)
- Verify research quality and relevance
- Ensure cover letters sound interesting

---

## Final Notes

This is a **prompt-driven, modular architecture** where:
- Python orchestrates the flow
- LLMs make all decisions
- Prompts contain the logic
- Easy to fine-tune and improve

The multi-agent research pattern with context isolation is the key innovation - complex companies get multiple specialized researchers, simple companies get single agent. All controlled by LLM reasoning, not hardcoded rules.

Start building from this spec! 🚀