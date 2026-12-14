# Day 20: AI Tools and Function Calling

A terminal assistant. Groq picks tools; Python checks and runs them.

## Tools
Calculator, Date, File Reader, Data Analyzer, Database, Weather, Web Search,
Email (drafts only) and Company Search (project practical, sample documents).

## Setup
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python setup_db.py

Create `.env` with `GROQ_API_KEY` and `TAVILY_API_KEY`. Never commit it.

## Run
    python main.py
    python -m tests.test_agent
    python run_matrix.py