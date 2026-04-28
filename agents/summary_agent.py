from llama_index.llms.ollama import Ollama


class SummaryAgent:

    def __init__(self):

        self.llm = Ollama(
            model="llama3.2:1b",
            request_timeout=120.0
        )

    def summarize(self, text):

        prompt = f"""
        You are a study assistant.

        Summarize the following content clearly in English.

        Rules:
        - Use short paragraphs
        - Keep only important ideas
        - Make it easy for students to revise
        - Answer only in English

        Content:
        {text}
        """

        response = self.llm.complete(prompt)

        return str(response)