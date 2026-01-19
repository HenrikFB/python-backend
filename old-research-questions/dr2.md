We need to distinguish between our modular architecture and where to start? We haven't explored that enough. And make decision. Dont spending time on coding but more web research and reflection. 

__________

1) Should I start with what you did with classic sequence langgraph flow? Where I use https://github.com/langchain-ai/open_deep_research with different searches?
https://docs.langchain.com/oss/python/langgraph/workflows-agents

Examples:
https://github.com/langchain-ai/open_deep_research/blob/main/src/open_deep_research/deep_researcher.py

_____

2) Or https://docs.langchain.com/oss/python/deepagents/overview ? It sounds like it fits when it's open research? SO in their quick start with a subagent with web research with tavily we do our own web search (see below 3) ). https://docs.langchain.com/oss/python/deepagents/subagents
And ralph-mode is something only for the deep agents architecture. https://github.com/langchain-ai/deepagents/tree/ralph-mode-example/examples/ralph_mode !!
In 1) with regular langgraph they have architecture for it how to iteratively do it with https://docs.langchain.com/oss/python/langgraph/workflows-agents#evaluator-optimizer . Or ReAct.

______
3)
Web research component but how? It should be used in different places.
-Tavily should be our own built with iterative search + crawl4ai features
-Just simple mainpage with crawl4ai with deep crawling? Or find urls with site:mainpage.com homepage or sitemap.xml for the company homepage? WE need to clarify a web search in an agent we use in different places. Maybe as a subagent in different places or tools?
ReAct agent just with tools? Multi-agents? 