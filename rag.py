import pandas as pd
from langchain_text_splitters import CharacterTextSplitter   # ✅ FIXED
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import OllamaEmbeddings

def load_rag():
    df = pd.read_csv("startup_funding.csv")
    df = df.fillna("Unknown")

    docs = df.astype(str).apply(lambda x: " | ".join(x), axis=1).tolist()

    splitter = CharacterTextSplitter(chunk_size=300, chunk_overlap=50)
    split_docs = splitter.create_documents(docs)

    embeddings = OllamaEmbeddings(model="llama3")

    db = FAISS.from_documents(split_docs, embeddings)
    return db

def retrieve_data(query):
    db = load_rag()
    docs = db.similarity_search(query, k=3)
    return "\n\n".join([doc.page_content for doc in docs])