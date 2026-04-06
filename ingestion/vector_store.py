from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from ingestion.Embeddings import get_embeddings

def create_vector_store(chunks):
    embeddings = get_embeddings()
    
    documents = [
        Document(
            page_content=chunk["text"],
            metadata={"category": chunk["category"]}
        )
        for chunk in chunks
    ]
    
    vectorstore = FAISS.from_documents(
        documents=documents,
        embedding=embeddings
    )
    
    return vectorstore


def load_vector_store(path='faiss_index'):
    embeddings = get_embeddings()
    return FAISS.load_local(
        path,embeddings,
        allow_dangerous_deserialization=True
        )

def save_vector_store(vectorstore, path='faiss_index'):
    vectorstore.save_local(path)