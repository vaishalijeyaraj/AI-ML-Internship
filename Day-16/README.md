# Basic RAG: chunk size analysis

A small Retrieval-Augmented Generation (RAG) system that answers questions about an employee handbook, and compares chunk sizes of 200, 500 and 1000 characters.

## Features
- Chunking with 10% overlap
- Semantic search with ChromaDB, compared with FAISS
- Answers grounded in retrieved text, with "I don't know" for missing information
- Retrieval metrics (Hit@3, MRR, Precision@3) and manual answer scoring

## Stack
Python, Jupyter (VS Code), sentence-transformers (all-MiniLM-L6-v2), ChromaDB, FAISS, Groq (openai/gpt-oss-20b), pandas

## Architecture
- Indexing: document → clean → chunk → embed → vector database
- Query: question → embed → retrieve top 3 → build context → LLM → answer

## Installation
1. `python -m venv .venv` and activate it
2. `pip install ipykernel sentence-transformers chromadb faiss-cpu groq python-dotenv pandas`
3. Create a `.env` file containing `GROQ_API_KEY=your_key`

## Usage
Place the cleaned handbook (`public_counsel_employee_handbook_RAG.txt`) and `test_questions.json` beside `rag-basics.ipynb`, then run the cells in order. Score `evaluation_table.csv` by hand before running Stage 8.

## Result
1000 characters performed best on these tests; 500 gave nearly the same quality with about half the context. See `comparison_report.md`.
