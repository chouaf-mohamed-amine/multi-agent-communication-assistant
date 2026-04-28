from llama_index.core import VectorStoreIndex, SimpleDirectoryReader
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.llms.ollama import Ollama


class RetrievalAgent:

    def __init__(self):

        # Load documents
        documents = SimpleDirectoryReader("data").load_data()

        # Embedding model
        embed_model = OllamaEmbedding(
            model_name="nomic-embed-text"
        )

        # Lightweight LLM
        llm = Ollama(
            model="llama3.2:1b",
            request_timeout=120.0
        )

        # Create vector index
        self.index = VectorStoreIndex.from_documents(
            documents,
            embed_model=embed_model
        )

        # Query engine
        self.query_engine = self.index.as_query_engine(
            llm=llm
        )

    def retrieve_information(self, question):

        response = self.query_engine.query(question)

        return str(response)