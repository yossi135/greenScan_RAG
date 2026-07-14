from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from data import DOCS
load_dotenv()

docs=DOCS()
embeddings = OpenAIEmbeddings(model="text-embedding-3-small", openai_api_key=os.getenv("OPENAI_API_KEY"))
VectorStore = FAISS.from_documents(docs , embeddings)
retriever = VectorStore.as_retriever(search_kwargs={"k": 3})


llm=ChatOpenAI(model="gpt-4o", temperature=0, openai_api_key=os.getenv("OPENAI_API_KEY"))

template = """
    You are an expert agricultural engineer. 
    Based on the following scientific context, provide a detailed report about the plant disease:
    
    Context: {context}
    Disease Name: {question}
    
    The report should include:
    1. Disease Description.
    2. Symptoms.
    3. Recommended Treatment and Control measures.
    
    Answer in a professional and easy-to-understand way for farmers.
    """

prompt=ChatPromptTemplate.from_template(template)
def create_response(question):
  docs=retriever.invoke(question)
  context="\n".join([doc.page_content for doc in docs])
  chain = prompt | llm

  result=chain.invoke({'context':context,'question':question})
  return result.content
