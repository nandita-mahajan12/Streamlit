import streamlit as st
from pypdf import PdfReader

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from transformers import pipeline

st.title("PDF Chat App")

# Upload PDF
uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])

# Extract text
def extract_text(file):
    reader = PdfReader(file)
    return " ".join(page.extract_text() for page in reader.pages)

if uploaded_file:
    text = extract_text(uploaded_file)

    # Split text
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = splitter.split_text(text)

    # Store in ChromaDB
    embeddings = HuggingFaceEmbeddings()
    db = Chroma.from_texts(
        texts=chunks,
        embedding=embeddings
    )

    # Question answering
    question = st.text_input("Ask a question from the document")

    if question:
        docs = db.similarity_search(question, k=2)

        qa = pipeline("question-answering")
        answer = qa(
            question=question,
            context=docs[0].page_content
        )

        st.subheader("Answer")
        st.write(answer["answer"])
