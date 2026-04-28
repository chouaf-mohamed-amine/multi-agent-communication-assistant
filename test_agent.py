from agents.retrieval_agent import RetrievalAgent

# Create agent
agent = RetrievalAgent()

print("=== Communication Learning Assistant ===")
print("Type 'exit' to quit.\n")

while True:

    # User input
    question = input("Ask a question: ")

    # Exit condition
    if question.lower() == "exit":
        print("Goodbye!")
        break

    # Get response
    response = agent.retrieve_information(question)

    # Print answer
    print("\nANSWER:")
    print(response)
    print("\n" + "-"*50 + "\n")