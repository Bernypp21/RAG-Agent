#Berny Perez
#creating a RAG database

#A retrievel arguemented generation database. I will have a rag database that allow me to add my own data that the llm can used in order to preform task I give it
#It use a vector database that will have a simple RAG architecture


import os
from langchain_community.document_loaders import GitLoader
from langchain_text_splitters import MarkdownHeaderTextSplitter, RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser


#using os to get my google model vairable in bashrc
llm = GoogleGenerativeAI(model=os.getenv("GOOGLE_MODEL"))

import shutil
repo_path = "./temp_ape_repo/"
if os.path.exists("./temp_ape_repo/"):
    shutil.rmtree("./temp_ape_repo/")

# 1. get documents from git hub
loader = GitLoader(
    clone_url="https://github.com/hiddenlayerai/ape-taxonomy",
    repo_path=repo_path,
    branch="main",
    file_filter=lambda file_path: "Tactics" in file_path and file_path.endswith(".md")
)


# 2. Load the documents
print("Fetching documents from GitHub...")
docs = loader.load()

#3 split and vectorsore
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
splits = text_splitter.split_documents(docs)

print(f"--- Embedding {len(splits)} chunks into Vector Store ---")
embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
vectorstore = Chroma.from_documents(
    documents=splits, 
    embedding=embeddings,
    persist_directory="./chroma_db"
)

# 4. Define formatting logic
# Retrievers return a list of Documents; Prompts need a single string.
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)


# 5. setting up RAG chain
template ="""
    You are a network security anaylsis. You Task is to respond to user question about 
    network security.

    How you will respond:
    context: {context}
    Message: {question}
    answer: 

    """

prompt = PromptTemplate.from_template(template)
rag_chain = (
        {"context": vectorstore.as_retriever(search_kwargs={"k":8}) | format_docs, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

# 6. Interactive Loop
print("\n--- APE Taxonomy RAG Ready ---")
while True:
    user_input = input("\nAsk about a tactic (or 'exit'): ")
    if user_input.lower() in ["exit", "quit"]:
        break

    # In this chain, the input string goes to both 'context' and 'question'
    response = rag_chain.invoke(user_input)
    print(f"\nAI: {response}")
