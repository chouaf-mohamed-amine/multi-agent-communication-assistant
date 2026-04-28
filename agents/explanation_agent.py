from llama_index.llms.ollama import Ollama
from langchain_core.prompts import PromptTemplate


class ExplanationAgent:

    def __init__(self):

        self.llm = Ollama(
            model="llama3.2:1b",
            request_timeout=120.0
        )

        # LangChain prompt template
        self.prompt_template = PromptTemplate(
            input_variables=["retrieved_text"],
            template="""
You are an educational assistant.

Your task is to rewrite the following answer clearly and ONLY in English.

Rules:
- NEVER answer in French
- Use simple educational English
- Make explanations clear for students
- Keep important information

Answer:
{retrieved_text}
"""
        )

    def explain(self, retrieved_text):

        # Generate prompt using LangChain
        prompt = self.prompt_template.format(
            retrieved_text=retrieved_text
        )

        response = self.llm.complete(prompt)

        return str(response)