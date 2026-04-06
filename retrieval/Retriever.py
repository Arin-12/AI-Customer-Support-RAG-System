from ingestion.vector_store import load_vector_store

vectorstore = load_vector_store()

def get_retriever():
    return vectorstore.as_retriever(
        
        search_type='similarity',
        search_kwargs = {"k": 5, "score_threshold": 0.5}
    )

def retrieve_docs(query):
    retriever = get_retriever()
    
    docs = retriever.invoke(query)
    
    return docs

#use this for better results (for Relevant Docs)
#search_type = "similarity_score_threshold"    