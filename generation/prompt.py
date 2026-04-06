def build_prompt(query, context_docs):
    
    context = "\n\n".join([doc.page_content for doc in context_docs])
    
    return f"""
You are a helpful and professional customer support assistant.

Instructions:
- Understand the user's intent.
- Use the provided context to answer.
- You may rephrase the answer to sound natural.
- Combine information if needed.
- Do NOT copy exact sentences.
- If partially relevant, still try to help.

Context:
{context}

User Query:
{query}

Answer in a clear and friendly way:
"""