from llama_index.llms.ollama import Ollama


class ExplanationAgent:

    def __init__(self):

        self.llm = Ollama(
            model="llama3.2:1b",
            request_timeout=120.0
        )

    def explain(self, retrieved_text):

        prompt = f"""
            You are an educational assistant.

            Your task is to rewrite the following answer clearly and ONLY in English.

            Rules:
            - NEVER answer in French
            - Use simple educational English
            - Make explanations clear for students
            - Keep the important information
            - Do not mention the original language

            Answer to rewrite:
            {retrieved_text}
            """

        response = self.llm.complete(prompt)

        return str(response)