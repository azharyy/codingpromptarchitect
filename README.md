# Coding Prompt Architect

Coding Prompt Architect is a simple AI-powered application that turns rough coding ideas into structured professional prompts for coding models.

The user enters a simple coding request in a Streamlit frontend. The frontend sends the request to a FastAPI backend. The backend sends a structured prompt-building request to the Groq LLM API and returns a professional coding prompt.

## Features

- Streamlit frontend
- FastAPI backend
- Groq LLM integration
- Environment variable configuration
- Input validation with Pydantic
- Clean backend/frontend separation
- Downloadable generated prompt

## Tech Stack

- Python
- FastAPI
- Uvicorn
- Streamlit
- Groq API
- python-dotenv
- Requests
- Pydantic

## Project Structure

```text
backend/
  __init__.py
  config.py
  llm_client.py
  main.py
  prompt_builder.py
  schemas.py

frontend/
  app.py

.env.example
.gitignore
README.md
requirements.txt
