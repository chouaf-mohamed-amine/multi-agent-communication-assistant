from llama_index.llms.ollama import Ollama
from langchain_core.prompts import PromptTemplate


class SummaryAgent:

    def __init__(self):

        self.llm = Ollama(
            model="llama3.2:1b",
            request_timeout=120.0
        )

        # LangChain Prompt Template
        self.prompt_template = PromptTemplate(
            input_variables=["text"],
            template="""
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
        )

    def summarize(self, text):

        # Generate prompt using LangChain
        prompt = self.prompt_template.format(
            text=text
        )

        response = self.llm.complete(prompt)

        return str(response)