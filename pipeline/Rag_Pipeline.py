from retrieval.Retriever import retrieve_docs
from generation.prompt import build_prompt
from generation.llm import call_llm
  

# def run_rag(query):
    
#     docs = retrieve_docs(query)
    
#     if not docs:
#         return "I'm not sure about that. Let me connect you to a support agent."
    
#     prompt = build_prompt(query, docs)
    
#     response = call_llm(prompt)
    
#     return response
  
def run_rag(query):
    
    docs = retrieve_docs(query)
    
    print("🔍 Retrieved Docs:")
    for d in docs:
        print("-", d.page_content.replace("\n", " ")[:100])
    
    prompt = build_prompt(query, docs)
    
    response = call_llm(prompt)
    
    return response


# def run_rag(query):
    
#     docs = retrieve_docs(query)
    
#     prompt = build_prompt(query, docs)
    
#     response = call_llm(prompt)
    
#     return response