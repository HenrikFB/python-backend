How would you like to make a Researcher + Writer agents app but using previously data/cases? 


So for the Researcher agents i need to iterative searching previously data.

So i am focus on:

User create knowlege base with x-y-z names that later can be assigned and used. It can be cover letters or cases or something else. 

_____________
But what do you suggest of building for analyses the upload to the "knowlegde base"?

1)
LLamaIndex has really good also for visual understanding of uploads and doing a lot of RAG. Bus does it make sense using LLamaIndex for b2c? It is maybe too expensive? also with worser/cheaper parsing for pdfs? Or does I just need to using pdf to text? Lamaindex has also agents frameworks. 


2)Should i just stick with langgraph and built it by myself? They have a lot of data. 
https://docs.langchain.com/oss/python/langgraph/agentic-rag
https://docs.langchain.com/oss/python/langchain/multi-agent/router-knowledge-base
https://docs.langchain.com/oss/python/langchain/rag 
https://docs.langchain.com/oss/python/langchain/knowledge-base 
https://docs.langchain.com/oss/python/langchain/retrieval 
https://docs.langchain.com/oss/python/langchain/rag#rag-chains 

3) IMPORTANT RESEARCH:
Can I mix and match between frameworks and tools and technolgoies? there is a lot of langgraph stuff on overall architecture? But again LLamaIndex has cool demos and in someway it is just about information retrieval right? So framework is not so important because the overall architeture can actually be pretty simple as long i can built steps with prompts + tools/searching. 

4) When it mostly about information retrieval/RAG: So what about alternatives?
-elasticsearch
-weaviate i had heard are serious and can be very advanced?
-pinecone
-qdrant. 

5) Below youtube video sounds cool architecture because of it generate questions for each chunks?

https://www.youtube.com/watch?v=7G9q_5q82hY

Learn how to benchmark embedding models on your own data in this course for beginners.

In this course, you will learn:
The limitations of extracting text from PDF files with Python libraries and to solve that with the help of VLMs (Vision Language Models).
How to divide the extracted text into chunks that preserve context.
Generation questions for each chunk using LLMs (Large Language Models).
Use embedding models to create vector representations of the chunks and questions.
Use both open source and proprietary embedding models.
Use llama.cpp to run models in the GGUF format locally on your machine.
Perform the benchmarking of different embedding models using various metrics and statistical tests with the help of ranx.
Plot the vector representations to visualize if clusters are being formed.
Understand how to interpret the p-value that a statistical test provides.
And much more!

You can find the slides, notebook, and scripts in this GitHub repository:  
https://github.com/ImadSaddik/Benchma...

The dataset is available here:  
https://huggingface.co/datasets/ImadS...

⭐️ Course Contents ⭐️  
(0:00:00) About the course
(0:06:05) Introduction  
(0:17:58) Extracting text from PDF documents  
(1:01:08) Divide text into coherent chunks  
(1:23:10) Generate question-answer pairs from text chunks
(1:38:48) Embed text chunks and questions  
(2:17:06) Statistical tests and metrics  
(3:12:01) Expanding the dataset and adding more languages  
(3:45:24) Conclusion


_______
Future features
______
I can upload etc. a job description and a cover letter (maybe link two "knowlegde base if that what i call it in my databaseschema") as reseacher and writer. It will then automatic make the reasoning system prompt for how to do it. So i have an UI for also improving my prompts for my researcher and writers. Maybe i can upload multiple and it see the relationship.






