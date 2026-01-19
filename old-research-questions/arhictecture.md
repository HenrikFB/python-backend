How would you built a agent step/component/part that doing company web research? So maybe like a free/cheap tavily, my own deep research, and firecrawl? I prefer pay as you go or cheap if possible and not plans. Otherwise i need to fallback after freetier. 

In my use case it is about cover letter generation.
Right now I have a system prompts(understanding earliere cover letter prompts) for generate the structure from the job descriptions. But i am thinking about extending it with a new app where i using web search as researcher.
Normal i propose a 4 week pilot project as an internship we can do as danish when we dont have a job. 

-ReAct agents where it iterative just using tools?
-Multiple agents
-open research: not tavily but our own built https://github.com/langchain-ai/open_deep_research 

____
What and when to using these tools?
A:For url to LLM ready data crawl4ai? https://docs.crawl4ai.com/advanced/multi-url-crawling/
B:Findings url?
- And https://docs.crawl4ai.com/core/deep-crawling/ 
- Iterative using google/duckduck for:
A: using google custom search/duckduck with "site:x-website" and get a list of urls? In tavily i can get raw content from reuslts? Is that also possible here? with custom search google or duckduck?
B:When we are on mainpage we can see footer and header with links? Deep crawling? https://docs.crawl4ai.com/core/deep-crawling/ 
C:Finding sitemap.xml and robot.txt?


____
Context engineering/handling and isolate data? You know for my research and url/data handling.

Sequence with sub agents/parrel flows that make a relevant output ?
-https://docs.langchain.com/oss/python/langgraph/thinking-in-langgraph
-https://docs.langchain.com/oss/python/langchain/multi-agent 
-https://docs.langchain.com/oss/python/langgraph/workflows-agents
-https://docs.langchain.com/oss/python/langgraph/use-subgraphs 
-https://docs.langchain.com/oss/python/langchain/context-engineering 

Deep agents? https://docs.langchain.com/oss/python/deepagents/overviewI get a lot of data? And I can save raw html from crawl4ai as file? So I can go back?


https://github.com/langchain-ai/open_deep_research (Without tavily but our own component)

NOTE: https://docs.crawl4ai.com/core/deep-crawling/?
"In this tutorial, you'll learn:

How to set up a Basic Deep Crawler with BFS strategy
Understanding the difference between streamed and non-streamed output
Implementing filters and scorers to target specific content
Creating advanced filtering chains for sophisticated crawls
Using BestFirstCrawling for intelligent exploration prioritization"

_____
Examples below. There are sometimes screenshots but for your automation it should be like text or both. Crawl4AI can also save screenshots. But focus on text and cool pilot project proposal. Quotes come from the job description


______
Hi Semco Maritime,

I would also like to propose an independent 4-week pilot project – without requiring any resources from your side(internship during unemployment).

Projects I can complete independently:
Software development with .NET(also native) + frontend, Azure cloud-native, microservices, and event-driven
“secure coding practices and compliance standards”:
Functional programming(F#) for safety with many variables and factors 
Compliance(see last page course - NIS2)
DevSecOps and AppSec
Your biggest problem 🚀😇 - “Enjoys challenges and is motivated by solving complex problems”
Designing or maintaining scalable software systems - “building full-stack applications that are scalable, secure, and cloud-native”
Make features generic
Interfaces, strategy, adapter, and factory pattern
Dont repeat yourself(DRY)
Integrations, APIs, and data models - “Support integration development using API-first principles and event-driven patterns”
Adapter pattern and automate testing in production.
Retry policy.
Small scripts for API integrations and automations.
Automate designs/project structure, DevOps, and CI/CD with code editor AI rules - “AI-driven enhancements”
https://semcomaritime.career.emply.com/ad/digital-project-manager-it/4kit33 
Energy sector:
IoT and cloud computing are computer science subjects, 
and hardware is part of my education 
https://semcomaritime.career.emply.com/ad/hardware-engineer-el-konstruktor/zz8mh9 
GIS and SDKs(see experience at Dynatest in CV)
https://semcomaritime.career.emply.com/ad/sitemanager-onshore-offshore-m-f-x/7d3q00 
https://architecture.arcgis.com/en/overview/introduction-to-arcgis/geospatial-ai.html


AI and Automation projects:
Drafting/preliminary analysis with multi-agents/workflows: Researcher, Writer, and Critique
https://www.semcomaritime.com/cases 
Helping 🔥🚀:
https://semcomaritime.career.emply.com/vacancies 
Like https://semcomaritime.career.emply.com/ad/project-coordinator-telecommunication/oz8oij 
Finance: https://www.semcomaritime.com/hubfs/Aarsrapport%20UK%202024.pdf 
Chatbots to internal knowlegde base
https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-how-to-create-knowledge-base?tabs=rbac&pivots=python 

Specific use case and technologies:
https://www.semcomaritime.com/renewables
https://www.semcomaritime.com/oilgas
https://www.semcomaritime.com/new-energies  
https://www.semcomaritime.com/defence 
AI - and agent-based workflows: AI engineering, context/data handling, orchestration flows, and analysis execution.
Business process automation with n8n or RPA.
Document extraction: Azure AI, LlamaIndex/Landing AI (agentic extraction).
Conversion of unstructured data to structured data across formats: images, documents, spreadsheets, databases, etc.
Graph databases: optimization of semantic search and improved data understanding.
Optimizing project ROI:
Protocols such as MCP and Agent2Agent (A2A) to avoid duplicate work and promote modular development.
LangGraph configuration: “It shows the progression from hardcoded agents to flexible, configurable systems.”
https://github.com/victorm-lc/assistants-demo

I will deliver a short report with a demo video and a prioritized backlog showing quick wins and long-term development opportunities.
_________
Hej Topas Explorer Group,

Udover den daglige arbejdspraksis som Produktansvarlig kommer jeg i min fritid til at bruge tid på problemerne/løsningerne, fordi jeg finder det spændende. Jeg vil også være intereseret i at lave en no-brainer tilbud til jer, hvor jeg kan også hjælpe med/overføres:
https://topasexplorergroup0.hr-on.com/show-job/295581&locale=da_DK
Duelighedbevis og VHF radiobevis
https://topasexplorergroup0.hr-on.com/show-job/297944&locale=da_DK
Se AI/automatisering sektionen 
https://topasexplorergroup0.hr-on.com/show-job/295616&locale=da_DK 
Tidligere praktiske job

Jeg vil også gerne foreslå et selvstændigt 4-ugers pilotprojekt – uden behov for ressourcer fra jeres side(ledigheds praktik).  

Projekter til produktansvarlig:
Levere skærmoptagelser istedet for mundtlig overføre informationer hele tiden 
Brugeren kan altid gå tilbage
Automatisk transskription
Automatisk klikke-steps ud fra video fra f.eks https://scribe.com
“Udtræk af data til partnere” : 
De kan selv chatte eller automatisere rapport generering/data udtrækning/Business Intelligence. 
Opret intern knowlegde base + forbedringer automatisk
Opdatere automatisk overordnet dokumenter:
Automatisere brugere feedback + egne noter
Analysere kvalitative data med LLM automatisk
Opdatere evt. forskellige prompts automatisk.

Software projekter jeg kan lave selvstændigt i praktik:
Softwareudvikling med  .
Næste feature/projekt/undersøgelse:
https://topasexplorergroup.com 
https://topasexplorergroup.com/group-overview/ 
ROI analyse: Moderne tech stack vs. MCB.dk(/FotoAgent)/Umbraco (view-source:https://www.greenlandbytopas.com/ )
Evt: No-Code (Webflow + CMS)
Eller: Custom Code (Next.js + Headless CMS)
Se nedenstående sektion med AI og automatisering
Design og vedligeholdelse af skalerbare softwaresystemer - “Du har gerne erfaring - og forståelse for softwareudvikling”
Gør features generiske
Interfaces, strategy, adapter, og factory patterns
Don't repeat yourself (DRY)
Automatisere designs/projektstruktur, DevOps, og CI/CD med code editor AI rules 
Integrationer, API’er, og datamodeller -  “ Udtræk af data til partnere”
Adapter pattern og automatisere test i produktionen.
Retry policy.
Små scripts til API integrationer og automatiseringer.

Generelle AI og automatisering projekt ideer: 

1) Chat og udkast til rejseforslag(internt eller kundevendt):
Kan chatte/naturlig sprog på de enkelte hjemmesider f.ekshttps://www.topas.dk/search.html : 
Lave dydbegående research/undersøgelse til behov:
Kunden skriver sine begrænsninger eller hvad vedkommende vil opnå.
Måske dele op i Grønland og Vietnam.  Men hvis man spørger ud fra begrænsninger som sæson eller priser skal det være dem begge. 
Også undersøge partner hoteller: https://hoteldiskobay.com/om-hotel-diskobay/hoteller-i-groenland/


2) Opsætte/automatisere/hjælpe/lave udkast/foranalyse https://topasexplorergroup.com/career/:
Praktikantstilling: Performance Marketing hos Topas Explorer Group
Praktikantstilling: Content Marketing Specialist hos Topas Explorer Group
Community Manager hos Topas Explorer Group
Kundeservicemedarbejder i Disko Line A/S Ilulissat
Økonomimedarbejder med erfaring

3) Specifikke teknologier og use case - https://topasexplorergroup.com  
AI- og agent-baserede workflows: AI engineering, kontekst-/datahåndtering, orkestreringsflows og analyseudførelse.
Forretningsautomatisering med n8n eller RPA.
Dokumentekstraktion: Azure AI, LlamaIndex/Landing AI (agentic extraction).
Konvertering af ustrukturerede data til strukturerede data på tværs af formater: billeder, dokumenter, regneark, databaser m.m.
Grafdatabaser: optimering af semantisk søgning og bedre forståelse af data.
Optimere projekt ROI:
Protokoller som MCP og Agent2Agent(A2A) så man ikke duplikere sit arbejde og laver det modulært.
LangGraph configuration- ”. It shows the progression from hardcoded agents to flexible, configurable systems.” https://github.com/victorm-lc/assistants-demo

_________

Hi Mercive,

I would also like to propose an independent 4-week pilot project – without requiring any resources from your side(internship during unemployment).

Projects I can complete independently:
Software development with Remix.js/Next.js, Node.js, Google Cloud Platform, and Rust/Angular(another job)
Improve https://mercive.dk/services 🔥
Next https://mercive.dk/cases 🚀
Multi-modal RAG or Computer vision/document analysis:
Designing or maintaining scalable software systems - “Craft code that meets our internal standards for style, maintainability, security, and best practices for a high-scale web environment” 
Make features generic
Interfaces, strategy, adapter, and factory pattern
Dont repeat yourself(DRY)
Integrations, APIs, and data models - “Shopify”
Adapter pattern and automate testing in production.
Retry policy.
Small scripts for API integrations and automations.
Automate designs/project structure, DevOps, and CI/CD with code editor AI rules - “project quality, performance, and scalability that have a broad impact across the team”

AI and Automation projects:
1) Drafting/preliminary analysis with multi-agents/workflows: Researcher, Writer, and Critique
Helping 🔥🚀:
https://mercive.dk/position-brand-and-content-manager 
https://mercive.dk/position-google-ads-specialist
https://mercive.dk/position-paid-some-specialist 
Ideas:
https://docs.langchain.com/oss/python/deepagents/overview  
RAG 2.0(chat) with own knowledgde base
Scraping
Workflows 
2) Chatbots to internal knowlegde base(find similiar https://mercive.dk/cases)
Find similiar case
Company research:
Scraping
3) General projects:
AI - and agent-based workflows: AI engineering, context/data handling, orchestration flows, and analysis execution.
Business process automation with n8n or RPA.
Document extraction: Azure AI, LlamaIndex/Landing AI (agentic extraction).
Conversion of unstructured data to structured data across formats: images, documents, spreadsheets, databases, etc.
Graph databases: optimization of semantic search and improved data understanding.
Optimizing project ROI:
Protocols such as MCP and Agent2Agent (A2A) to avoid duplicate work and promote modular development.
LangGraph configuration: “It shows the progression from hardcoded agents to flexible, configurable systems.”
https://github.com/victorm-lc/assistants-demo

I will deliver a short report with a demo video and a prioritized backlog showing quick wins and long-term development opportunities.


________
Consideration
_______
A:
Remember the web search is about what the company is doing and not tech stack. Like services and solution and industry and domain and cases. The tech stack comes from the job descriptions. 

SO the input should maybe be : job description + company url. Or if it is a LLM it can see the company name from the job descriptions and then finding the mainpage url - Would be cooler.

I want to find out the company so i can do these below examples. See like responsibly example they do a lot of AI and web search for automating the complianc for the customer. 



B: When to just have one research node? and when to spawn/using multiple sub research workflows with difference tasks? https://github.com/langchain-ai/open_deep_research And https://github.com/langchain-ai/deepagents?


IMPORTANT C: We should maybe be really good to be able to isolate task and finding relevance before sending it further down to other agents or in the flows. https://docs.langchain.com/oss/python/langgraph/workflows-agents   and https://docs.langchain.com/oss/python/deepagents/subagents 




______________


- Carriere pages for where i can find maybe AI and engineering ides: marketing, finance, audit, and project management, or domain specific position like student position with law.
Example: Student Construction QA - “go through images from construction sites and note different information such as position, wall types etc” => computer vision idea




____
Cover letter structur:

IF energy, properties, geographic domain => using the GIS sentence

If  hardware production or machines or iot then my iot and hardware

If secturity=> DevSeOops, local LLM, App sec

if compliance => my compliance cover letter examples



____
AI & Engineering concepts you ALWATS SHOULD FIND INSPIRATION from:

AI - and agent-based workflows: AI engineering, context/data handling, orchestration flows, and analysis execution.
Business process automation with n8n or RPA.
Document extraction: Azure AI, LlamaIndex/Landing AI (agentic extraction).
Conversion of unstructured data to structured data across formats: images, documents, spreadsheets, databases, etc.
Graph databases: optimization of semantic search and improved data understanding.
Optimizing project ROI:
Protocols such as MCP and Agent2Agent (A2A) to avoid duplicate work and promote modular development.
LangGraph configuration: “It shows the progression from hardcoded agents to flexible, configurable systems.”
https://github.com/victorm-lc/assistants-demo

I will deliver a short report with a demo video and a prioritized backlog showing quick wins and long-term development opportunities.

Relevant AI and Project Experience - “user-centric software used by professionals worldwide”

Experience 1: (9-10 weeks) Chatbot project at AMU JUUL:
RAG, semantic and hybrid search, information retrieval, Supabase, and Weaviate
OpenAI APIs, OpenAI Agent SDKs, ElevenLabs, and Twilio
When a course is found, the chatbot dynamically renders a course UI
Voice bot: Speech-to-text + Text-to-speech
Architecture reflection: OpenAI Voice Agent Architecture
I’ve built many POCs — this one takes a day or two, fetching from public endpoints into Supabase:
Supabase Hybrid Search (Course + FAQ)
OpenAI Chat Completions
Query expansion for follow-up questions
UX: Streaming responses + skeleton loaders

Experience 2: PDF/menu-to-JSON processing for NyKapital:
I’m developing a solution for NyKapital that extracts categories, product numbers, and price groups from pizzeria menus (PDFs/images) and delivers structured JSON for their POS system
Considered LangChain/LangGraph, reinforcement learning, multi-agent setups, and context engineering — but chose a simple, reliable solution with options for spin-offs like auto-branding and content generation based on product data
Findings and demo videos:
Loom video 1
Loom video 2
The focus is on third-party APIs and testing in their playground — full code and tests here:
Google Drive Link
Read the README file — updated recently:
Takes images and PDFs from the input folder
Gets Markdown via Llama Parse
If PDF → converts to image (due to OpenAI API)
Calls ChatGPT-5-thinking with:
a. Markdown + image + prompt
b. High reasoning — slower, but accuracy is more important than speed for this use case
Experience 3: Other & Personal Projects:
Deep learning from the Department of Computer Science (Aarhus University)
Continuous self-study and experimentation
Independent AI project ideas - https://github.com/HenrikFB/email-app 

Experience 4: Aisel Project:
Compliance with Azure OpenAI
Conversational AI

Product Development
I’m used to developing products together with users — I hold a Master’s degree in IT Product Development
I use ethnographic methods to understand complex, unfamiliar domains
My uni projects are listed under the “Projects” section on my LinkedIn profile.




___
Responsibly Example . Using a lot of scraping and AI for compliance reporting!!!


1) Supplier OSINT Ingestion → ESG Signal Extraction
Goal: Auto-collect and parse supplier evidence (websites, PDFs, registries) into risks, violations,
and positive actions.
Outcome: Domain → crawl → parse → dedupe → supplier mapping demo; precision/recall
baseline, citation-ready evidence store.
2) LLM Due Diligence Copilot (Scorecards & Summaries)
Goal: Generate supplier risk briefs & scorecard drafts with sources; answer analyst questions
with grounded citations.
Outcome: Copilot UI + 2–3 scorecard templates; claim-level citations, prompt/eval harness, redteam
tests for reliability.
Tech & Execution Notes:
Parsing: Unstructured.io, Landing.AI, LLMIndex, Azure AI.
Mapping: Context engineering, functional programming, agents.
IR/Search: pgvector for semantics, metadata filters, GraphRAG routing; citation storage.
Quality: eval sets, prompt guards, bias/claims checks; human-in-the-loop approvals.

____
Document, Audit, finance, files, public sector/municipalities examples 

Hej Sønderborg kommune,
Jeg vil gerne foreslå et selvstændigt 4-ugers pilotprojekt – uden behov for ressourcer fra
jeres side.
Projekter jeg kan udforske selvstændigt:
SQL Dashboard: Automatiser indsættelse/ændringer og evt. med kvalitative data fra
forskellige formatter. + interaktive rapporter/visualisering med semantisk søgning.
Power platform, Visio, og SQL: jeres næste projekt eller største problem.
Automatisk indlæsning af sags-bilag: Henter nye, LLM klassificerer emne,
gemmer/opdatere, og ruter til rigtigt team/SQL.
Borgervendt chatbot: Guidet spørgeflow, der hjælper borgere med at forstå og indsamle
relevante bilag.
Generativ resume-generator: LLM laver korte, strukturerede resuméer af lange tekster.
Auto-generering af afgørelses/rapport: Kombination af RPA-skabeloner og LLMtekstproduktion
med jurist i loop.

_____

IMPORTANT KEEP IT SIMPLE with specific prompts and cover letter generation and what to search!!!!!
 focus on overall modulary architecture beucase i going to fine tune it with prompts later and reasoning. 
 Research more about multiple research agents node/steps? And how to interegate it into the overall workflows.
 MAYBE YOU CAN MAKE an input field with my notes? like a variable in the prompts? Otherwise i just do it when i start to prompting it to specific my way of making cover letters. 

https://github.com/langchain-ai/open_deep_research

-multiple research and final steps.



Deep research:

-https://docs.langchain.com/oss/python/deepagents/subagents

here they have research and internet as subagents. But we should not using tavily but crawl4ai or searching iterative the web for urls. 



-https://github.com/langchain-ai/deepagents/tree/master/examples/ralph_mode with iteration until the task is finished.




1) Remember i prefer i reasoning and prompting instead of heuristic and hardcoding in the steps/nodes/python-code. And it is very much about pilot project prososal for sound interesting. Not like experience. 



2) Focus on difference search with:

-domains/industry and state of art technologies examples(NOT weird stuff as blockchain but more automation,  llamaindex, or AI Engineering, forecasting, ArcGIS geospatial AI ). IF health then there are also Azure Health or compliance. 



2) How the tech stack can be do what they want to do:

-Security: if .NET then F#(or in java so functional programming concepts in java https://www.baeldung.com/java-functional-programming), Azure DevSecOps. 

-Design patterns => make feature generic in the programming language

-Generel AI => Automation and AI engineering

-AI in coding => editor rules for project strcture, Code reviews with LLM, 



3) Find like a ycombinator or sequial capital tech startup there doing the same thing and see the solutions. or like the coolest thing in the industry. 


4) Carrieres pages for automation ideas

5) Important: I have examples where they are using third party tools. Like https://www.clay.com/ for automation outbound. There are super many ideas for automation and AI Engieneering.  They also sometimes has an integration website url. 

AI & Engineering concepts you ALWATS SHOULD FIND INSPIRATION from:

AI - and agent-based workflows: AI engineering, context/data handling, orchestration flows, and analysis execution.
Business process automation with n8n or RPA.
Document extraction: Azure AI, LlamaIndex/Landing AI (agentic extraction).
Conversion of unstructured data to structured data across formats: images, documents, spreadsheets, databases, etc.
Graph databases: optimization of semantic search and improved data understanding.
Optimizing project ROI:
Protocols such as MCP and Agent2Agent (A2A) to avoid duplicate work and promote modular development.
LangGraph configuration: “It shows the progression from hardcoded agents to flexible, configurable systems.”
https://github.com/victorm-lc/assistants-demo

6) Also also customer service/contact-us page/how is works-page for proposal a chatbot or deep agents for them. 