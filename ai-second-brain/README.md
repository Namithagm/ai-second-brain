# 🧠 AI Second Brain for Developers

> An intelligent developer assistant that remembers your errors, detects patterns, and suggests fixes — powered by Groq's free LLM API.

---

## Architecture

```
Input (Error / Code / Notes)
    ↓
Context Aggregator      ← combines inputs + memory hints
    ↓
Memory Engine           ← JSON-based; retrieves similar past issues
    ↓
Pattern Detector        ← finds recurring error types
    ↓
AI Reasoning (Groq)     ← Mixtral-8x7b via Groq free API
    ↓
Solution Generator      ← root cause, fix steps, prevention tips
    ↓
Output (Cards UI)       ← Streamlit dark SaaS frontend
```

---

## Folder Structure

```
ai-second-brain/
├── backend/
│   ├── __init__.py
│   ├── main.py         # FastAPI app + routes
│   ├── context.py      # Context aggregator
│   ├── memory.py       # JSON memory engine
│   └── analyzer.py     # Groq API + pattern detection
├── frontend/
│   ├── app.py          # Streamlit UI
│   └── styles.css      # Custom dark SaaS styling
├── data/
│   └── memory.json     # Persistent memory store
├── requirements.txt
└── README.md
```

---

## Setup

### 1. Get a FREE Groq API Key
1. Go to [https://console.groq.com](https://console.groq.com)
2. Sign up (free, no credit card)
3. Create an API key

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Set Environment Variable
```bash
# Linux / macOS
export GROQ_API_KEY=your_key_here

# Windows
set GROQ_API_KEY=your_key_here

# Or create a .env file:
echo "GROQ_API_KEY=your_key_here" > .env
```

### 4. Start the Backend
```bash
# From the project root
uvicorn backend.main:app --reload --port 8000
```

### 5. Start the Frontend (new terminal)
```bash
streamlit run frontend/app.py
```

### 6. Open in Browser
- **UI**: http://localhost:8501
- **API docs**: http://localhost:8000/docs

---

## API Reference

### POST `/analyze-error`
```json
// Request
{
  "error": "ModuleNotFoundError: No module named 'fastapi'",
  "code": "from fastapi import FastAPI",
  "notes": "Fresh Python environment"
}

// Response
{
  "error_type": "ImportError",
  "root_cause": "The fastapi package is not installed in your Python environment.",
  "fix": ["Run: pip install fastapi", "Or add to requirements.txt and run pip install -r requirements.txt"],
  "prevention": ["Always use a requirements.txt", "Use virtual environments (venv/conda)"],
  "confidence": "High",
  "summary": "Missing package installation",
  "similar_issues": [],
  "pattern_warning": null,
  "entry_id": 1
}
```

### GET `/memory/stats`
Returns total issues, unique patterns, top pattern, recent entries.

### GET `/memory/patterns`
Returns error type frequency map.

### GET `/memory/entries`
Returns all stored entries.

---

## Features

| Feature | Description |
|---|---|
| 🧠 Memory Engine | Stores every error + fix in JSON; persists across sessions |
| 🔍 Pattern Detection | Warns when same error type recurs 3+ times |
| 📚 Similar Issues | Finds past entries with overlapping error text |
| ⚡ Groq AI | Free Mixtral-8x7b model; low latency, structured output |
| 🎨 Dark SaaS UI | Custom CSS, card layout, JetBrains Mono + Sora fonts |
| 🔌 REST API | Full FastAPI backend with Swagger docs |

---

## Model Used

**Groq `mixtral-8x7b-32768`** — versatile, fast, free-tier friendly.
- 32k context window
- Great at structured JSON output
- ~0.5s average response time on Groq

---

## Environment Variables

| Variable | Required | Default | Description |
|---|---|---|---|
| `GROQ_API_KEY` | ✅ | — | Your Groq API key |
| `API_BASE` | ❌ | `http://localhost:8000` | Backend URL for frontend |
