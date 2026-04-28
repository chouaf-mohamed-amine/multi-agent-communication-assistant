from llama_index.llms.ollama import Ollama
from langchain_core.prompts import PromptTemplate


class ValidationAgent:

    def __init__(self):

        self.llm = Ollama(
            model="llama3.2:1b",
            request_timeout=120.0
        )

        # LangChain Prompt Template
        self.prompt_template = PromptTemplate(
            input_variables=["answer"],
            template="""
You are a quality control assistant.

Your task is to improve the following educational answer.

Rules:
- Return ONLY the improved final answer
- Do NOT critique the answer
- Do NOT explain what you changed
- Use clear and professional English
- Keep the answer concise and educational
- Improve clarity and coherence

Answer:
{answer}
"""
        )

    def validate(self, answer):

        # Generate prompt using LangChain
        prompt = self.prompt_template.format(
            answer=answer
        )

        response = self.llm.complete(prompt)

        return str(response)