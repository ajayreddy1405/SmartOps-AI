<<<<<<< HEAD
# SmartOps AI – Business Intelligence Assistant

## Project Overview

SmartOps AI is an AI-powered Business Intelligence Assistant that helps users interact with company documents, perform calculations, and analyze sales data using natural language.

It combines Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), vector databases, Python tools, and REST APIs.

## Key Features

- AI chatbot powered by Google Gemini.
- Conversational memory using Streamlit session state.
- TXT document upload and text extraction.
- RAG-based document question answering.
- Text embeddings using Gemini Embedding API.
- Vector storage and retrieval using ChromaDB.
- Calculator tool for mathematical operations.
- CSV sales analysis using Pandas.
- Gemini function calling for tool selection.
- Input validation and tool permission checks.
- FastAPI backend with REST endpoints.
- Error handling for API and tool execution.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | Chatbot user interface |
| Google Gemini | LLM and tool calling |
| Gemini Embeddings | Text embeddings |
| ChromaDB | Vector database |
| Pandas | Sales data analysis |
| FastAPI | REST API backend |
| Pydantic | Request validation |
| Uvicorn | API server |

## Architecture

User → Streamlit UI → Gemini AI → RAG / Tool Calling → ChromaDB / Python Tools → Gemini Response → User

FastAPI exposes backend functionality through REST endpoints.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Check backend status |
| POST | `/calculate` | Perform calculations |
| GET | `/sales` | Analyze sales data |
| POST | `/search-document` | Retrieve document information |
| POST | `/ask` | Generate answers using RAG and Gemini |

## Project Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd enterprise-ai-assistant
```

### 2. Create virtual environment

```bash
python -m venv .venv
```

### 3. Activate environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API key

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

Never upload your actual API key.

### 6. Run Streamlit application

```bash
streamlit run app.py
```

### 7. Run FastAPI backend

```bash
uvicorn api:app --reload
```

API documentation:

`http://127.0.0.1:8000/docs`

## Example Use Cases

- Ask questions about employee policies.
- Calculate mathematical expressions.
- Identify the highest-revenue product.
- Retrieve information from uploaded documents.
- Generate natural-language answers using retrieved context.

## Security

- User input validation.
- Tool allowlisting and argument validation.
- Restricted calculator operations.
- Basic prompt-injection handling.
- API secrets stored in environment variables.

## Project Status

Working AI assistant MVP. Further improvements can include authentication, advanced evaluation, rate limiting, and cloud deployment.
=======
# SmartOps-AI
AI-powered Business Intelligence Assistant using Gemini, RAG, ChromaDB and FastAPI.
>>>>>>> f467d3ecf34c70240c20aa66d7d005c1da238d9d
