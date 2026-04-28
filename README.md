# Multi-Agent Communication Learning Assistant

## Project Description

This project is a Multi-Agent AI Assistant designed to help students understand communication concepts using educational course documents.

The system uses:
- Retrieval-Augmented Generation (RAG)
- Multiple specialized AI agents
- Local Large Language Models (LLMs)
- Vector embeddings for semantic search

The assistant can:
- Answer questions
- Explain communication concepts
- Summarize lessons
- Improve educational responses
- Validate generated answers

---

# Project Architecture

The system follows a multi-agent workflow architecture.

## Agents

### 1. Retrieval Agent
Responsible for:
- Searching course documents
- Retrieving relevant information using RAG

### 2. Explanation Agent
Responsible for:
- Rewriting retrieved content
- Simplifying explanations
- Improving clarity

### 3. Summary Agent
Responsible for:
- Generating concise summaries
- Producing educational study notes

### 4. Validation Agent
Responsible for:
- Improving answer coherence
- Ensuring educational quality
- Producing the final polished response

---

# Workflow

User Question
↓
Retrieval Agent
↓
Explanation Agent
↓
Summary Agent
↓
Validation Agent
↓
Final Answer

---

# Technologies Used

- Python
- LlamaIndex
- Ollama
- RAG (Retrieval-Augmented Generation)
- Vector Embeddings
- Local LLMs

---

# Models Used

## LLM
- llama3.2:1b

## Embedding Model
- nomic-embed-text

---

# Project Structure

```text
research_assistant_project/
│
├── agents/
│   ├── retrieval_agent.py
│   ├── explanation_agent.py
│   ├── summary_agent.py
│   └── validation_agent.py
│
├── data/
│   ├── communication.txt
│   └── analyse_besoins.txt
│
├── orchestration/
│   └── workflow.py
│
├── rag/
│   └── rag_pipeline.py
│
├── raw_pdfs/
│   ├── communication.pdf
│   └── Analyse_des_besoins.pdf
│
├── scripts/
│   └── extract_pdfs.py
│
├── main.py
└── README.md
```

---

# Installation

## Install dependencies

```bash
pip install llama-index llama-index-llms-ollama llama-index-embeddings-ollama chromadb langchain pypdf
```

---

# Install Ollama

Download Ollama:
https://ollama.ai/

---

# Download Models

```bash
ollama pull llama3.2:1b
ollama pull nomic-embed-text
```

---

# Run the Application

```bash
python main.py
```

---

# Example Questions

- What is communication?
- Explain communication models
- What is internal communication?
- Summarize communication models

