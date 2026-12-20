import os
import streamlit as st
from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from data import DOCS

load_dotenv()


def _get_groq_api_key() -> str:
    key = os.getenv("GROQ_API_KEY")
    if not key and hasattr(st, "secrets"):
        key = st.secrets.get("GROQ_API_KEY")
    if not key:
        raise ValueError("GROQ_API_KEY is missing. Add it to Streamlit Secrets or .env.")
    return key


@st.cache_resource(show_spinner="Building vector store...")
def get_retriever():
    docs = DOCS()
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    vector_store = FAISS.from_documents(docs, embeddings)
    return vector_store.as_retriever(search_kwargs={"k": 3})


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

prompt = ChatPromptTemplate.from_template(template)


def create_response(question: str) -> str:
    retriever = get_retriever()
    docs = retriever.invoke(question)
    context = "\n".join(doc.page_content for doc in docs)

    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        api_key=_get_groq_api_key(),
        temperature=0.0,
    )

    chain = prompt | llm
    result = chain.invoke({"context": context, "question": question})
    return result.content