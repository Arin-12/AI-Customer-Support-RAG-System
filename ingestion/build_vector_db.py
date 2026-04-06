from ingestion.Data_Loader import load_and_prepare_data
from ingestion.Data_Chunking import chunk_documents
from ingestion.vector_store import create_vector_store, save_vector_store

# Step 1: Load
docs = load_and_prepare_data('Data/Customer_Support_Data_Set.csv')

# Step 2: Chunk
chunks = chunk_documents(docs)

# Step 3: Create vector DB
vectorstore = create_vector_store(chunks)

# Step 4: Save
save_vector_store(vectorstore)

print("✅ Vector DB created and saved!")