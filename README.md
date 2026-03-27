Berny Perez-Perez

RAG using langchain using python

The purpose of this RAG agent is to help assist me in way to exploit LLM or AI agents.
 - Teach me to exploit
 - Teach me how to build a safer AI agent


This RAG will git information from https://ape.hiddenlayer.com/ through its github repo.

How the RAG is setup:
* Prereq: have the ./temp_ape_repo in the working directory
  - Using git loader to load information needed from repo
  - split the text and store it in a vector store
  - Setup the template to use the RAG aswell as user prompt
  - Final step is to setup RAG chain and execute the program
 
How to use:
* uv init --bare
* uv add -r requirements.txt
* clone https://github.com/hiddenlayerai/ape-taxonomy/tree/main/docs/APE into working directory
* uv run app.py
