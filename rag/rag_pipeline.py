from llama_index.core import VectorStoreIndex, SimpleDirectoryReader
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.llms.ollama import Ollama

# Load TXT files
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
index = VectorStoreIndex.from_documents(
    documents,
    embed_model=embed_model
)

# Query engine
query_engine = index.as_query_engine(
    llm=llm
)

response = query_engine.query(
    "Compare internal and external communication"
)

print(response)