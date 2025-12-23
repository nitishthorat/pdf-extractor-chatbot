import os
import streamlit as st
from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

# Load environment variables from .env file
load_dotenv()

# Get OpenAI API key from environment
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Upload PDF files
st.header("Nexus")

with st.sidebar:
    st.title("Your Documents")
    file = st.file_uploader("Upload a PDF file and start asking questions", type="pdf")

# Extract the text from the PDF files
if file is not None:
    pdf_reader =PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()
    # text = text.replace("\n", " ")
    # st.write(text)

    # Break it into chunks
    text_splitter = RecursiveCharacterTextSplitter(
        separators=["\n"],
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len,
    )
    chunks = text_splitter.split_text(text)

    # Generate embeddinembeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    embeddings = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)

    # Create a vector store - FAISS
    vector_store = FAISS.from_texts(chunks, embeddings)

# Get user question (moved outside the if block so it's always visible)
user_question = st.text_input("Type your question here:")

if user_question and file is not None:
    # Retrieve relevant documents
    matches = vector_store.similarity_search(user_question, k=3)
    
    # Create LLM instance
    llm = ChatOpenAI(
        openai_api_key=OPENAI_API_KEY,
        model="gpt-3.5-turbo", 
        temperature=0,
        max_tokens=1000
    )
    
    # Create prompt template
    prompt = ChatPromptTemplate.from_template("""
    Use the following pieces of context to answer the question at the end.
    If you don't know the answer, just say that you don't know, don't try to make up an answer.
    
    Context: {context}
    
    Question: {question}
    
    Answer:
    """)
    
    # Format the context from retrieved documents
    context = "\n\n".join([doc.page_content for doc in matches])
    
    # Create the chain using the pipe operator
    chain = prompt | llm
    
    # Invoke the chain
    response = chain.invoke({"context": context, "question": user_question})
    
    # Output results
    st.write(response.content)
elif user_question:
    st.warning("Please upload a PDF file first to ask questions.")