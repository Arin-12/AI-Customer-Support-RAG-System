from pipeline.Rag_Pipeline import run_rag

def chat():
    print("="*50)
    print("🤖 AI Customer Support Assistant")
    print("Type 'exit' to quit")
    print("="*50)

    while True:
        query = input("\nYou: ").strip()

        if query.lower() in ["exit", "quit"]:
            print("\n👋 Goodbye!")
            break

        if not query:
            print("⚠️ Please enter a valid query.")
            continue

        try:
            response = run_rag(query)
            print("\nBot:", response)

        except Exception as e:
            print(f"\n❌ Error: {str(e)}")


if __name__ == "__main__":
    chat()