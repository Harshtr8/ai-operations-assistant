# AI Operations Assistant

This project is part of a **GenAI Internship Technical Assignment**.  
It is a **multi-agent, API-driven GenAI system** that accepts a natural-language task, plans execution steps using an LLM, executes real third-party APIs, and returns a verified end-to-end result.

The system is designed to be **simple to run locally**, **easy to evaluate via README**, and **robust against external API failures**.

---

## Overview

The AI Operations Assistant follows a **Planner → Executor → Verifier** architecture:

- **Planner Agent** uses an LLM (Gemini) to convert user intent into a structured execution plan  
- **Executor Agent** calls real third-party APIs based on the plan  
- **Verifier Agent** validates outputs and returns a clean structured response  

The application is exposed via a **FastAPI interface** and runs locally with a single command.

---

## Features

- Natural-language task input
- Multi-agent architecture with clear separation of responsibilities
- LLM-driven planning with structured JSON output
- Integration with real third-party APIs
- Graceful handling of empty or partial API responses
- Local execution using a single command
- OpenAPI / Swagger documentation for easy testing

---

## Example Task

```json
{
  "task": "Get weather in Delhi and AI news in India"
}
```

### Example Response

```json
{
  "status": "success",
  "results": [
    {
      "city": "Delhi",
      "temperature": 19.05,
      "condition": "haze"
    },
    {
      "query": "artificial intelligence",
      "articles": [
        {
          "title": "AI concerns pummel European software stocks",
          "source": "CNA"
        }
      ]
    }
  ]
}
```

---

## Project Structure

```
ai_ops_assistant/
│
├── app.py                # FastAPI application entry point
│
├── agents/
│   ├── planner.py        # LLM-based task planning
│   ├── executor.py       # Executes tools/APIs
│   └── verifier.py       # Validation and response assembly
│
├── tools/
│   ├── weather_tool.py   # OpenWeatherMap API integration
│   └── news_tool.py      # NewsAPI integration
│
├── llm/
│   └── gemini_client.py  # Gemini LLM wrapper
│
├── requirements.txt
├── .env.example
└── README.md
```

---

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <repository-url>
cd ai_ops_assistant
```

---

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate:

Windows
```powershell
.\venv\Scripts\Activate.ps1
```

Mac / Linux
```bash
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
OPENWEATHER_API_KEY=your_openweather_api_key
NEWS_API_KEY=your_newsapi_key
```

`.env.example` is provided for reference.

---

### 5. Run the Project Locally

```bash
uvicorn app:app --reload
```

The application will be available at:

```
http://127.0.0.1:8000
```

Swagger UI:
```
http://127.0.0.1:8000/docs
```

---

## Architecture Explanation

### Planner Agent
- Uses Gemini LLM
- Converts natural-language tasks into structured JSON plans
- Determines which tools to call and with what inputs
- Includes fallback logic for malformed LLM output

### Executor Agent
- Executes the plan step by step
- Calls real third-party APIs
- Collects intermediate results

### Verifier Agent
- Validates execution outputs
- Handles partial or empty responses gracefully
- Produces the final response returned to the user

---

## Integrated APIs

- **Google Gemini API** – LLM-based planning and reasoning
- **OpenWeatherMap API** – Real-time weather data
- **NewsAPI** – Recent news articles based on query topics

---

## API Endpoints

### Health Check

```
GET /
```

Returns:
```json
{
  "status": "AI Ops Assistant running"
}
```

---

### Run Task

```
POST /run
```

Request body:
```json
{
  "task": "Get weather in Delhi and AI news in India"
}
```

Returns a complete end-to-end execution result.

---

## Known Limitations / Tradeoffs

- Tool execution is sequential (no parallel execution)
- News results depend on real-time API availability and may return empty lists
- Simple rule-based fallback is used when LLM output is malformed
- No persistence or caching layer (intentionally kept minimal)

---

## Requirements Coverage

- Multi-agent design (Planner, Executor, Verifier)
- Uses an LLM with structured outputs
- Integrates multiple real third-party APIs
- Produces a complete end-to-end result
- Runs locally using a single command
- No hardcoded responses

---

## Tech Stack

- Python 3.11
- FastAPI
- Uvicorn
- Google Gemini API
- OpenWeatherMap API
- NewsAPI
- python-dotenv
- Requests

---
