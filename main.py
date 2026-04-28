from orchestration.workflow import CommunicationAssistantWorkflow

# Create workflow
assistant = CommunicationAssistantWorkflow()

print("=== Multi-Agent Communication Assistant ===")
print("Type 'exit' to quit.\n")

while True:

    # User input
    question = input("Ask a question: ")

    # Exit
    if question.lower() == "exit":
        print("Goodbye!")
        break

    # Process through workflow
    answer = assistant.process_question(question)

    # Display final answer
    print("\nFINAL ANSWER:\n")
    print(answer)

    print("\n" + "="*60 + "\n")