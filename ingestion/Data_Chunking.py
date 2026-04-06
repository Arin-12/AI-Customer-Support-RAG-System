from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_documents(docs, chunk_size=200, chunk_overlap=50):
    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    
    chunks = []
    
    for doc in docs:
        split_texts = splitter.split_text(doc["text"])
        
        for chunk in split_texts:
            chunks.append({
                "text": chunk,
                "category": doc["category"]
            })
    
    return chunks


    
    