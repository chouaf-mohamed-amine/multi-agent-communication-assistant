from agents.retrieval_agent import RetrievalAgent
from agents.explanation_agent import ExplanationAgent
from agents.summary_agent import SummaryAgent
from agents.validation_agent import ValidationAgent

class CommunicationAssistantWorkflow:

    def __init__(self):

        # Create agents
        self.retrieval_agent = RetrievalAgent()
        self.explanation_agent = ExplanationAgent()
        self.summary_agent = SummaryAgent()
        self.validation_agent = ValidationAgent()

    def process_question(self, question):

        print("\n[Retrieval Agent] Searching documents...\n")

        # Step 1: Retrieval
        retrieved_answer = self.retrieval_agent.retrieve_information(
            question
        )

        print("[Explanation Agent] Improving answer...\n")

        # Step 2: Explanation
        explained_answer = self.explanation_agent.explain(
            retrieved_answer
        )

        print("[Summary Agent] Creating summary...\n")

        # Step 3: Summary
        final_answer = self.summary_agent.summarize(
            explained_answer
        )

        print("[Validation Agent] Validating summary...\n")

        # Step 4: Validation
        validated_answer = self.validation_agent.validate(
            final_answer
        )

        return validated_answer