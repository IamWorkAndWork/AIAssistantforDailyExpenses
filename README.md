# AI Expense Manager 💰🤖

An intelligent expense tracking assistant built with **LangGraph** and **FastAPI**. Just tell it "I bought coffee for $5" and it automatically saves your expense!

## What It Does

This AI assistant can:
- ✅ **Add expenses** - "I spent $20 on lunch"
- ✅ **Query expenses** - "Show my food expenses"
- ✅ **Get summaries** - "What's my total spending?"
- ✅ **Chat naturally** - Understands everyday language

## Architecture

```
User Chat → AI Router → Expense Agent → API Server → Database
```

**Key Features:**
- 🧠 **AI-Powered Router** - Classifies user intent automatically
- 🔧 **Tool-Based** - AI uses tools to interact with the API
- 🎯 **State Machine** - Built with LangGraph for complex workflows
- 🔌 **MCP Pattern** - Separates AI logic from data storage

## Tech Stack

- **LangGraph** - AI agent orchestration
- **FastAPI** - REST API server
- **LangChain** - LLM integration
- **OpenAI GPT** - Natural language understanding
- **Python 3.11+** - Core language

## Project Structure

```
expense-manager/
├── api/
│   └── server.py          # FastAPI server (3 endpoints)
├── graph/
│   ├── state.py           # State schema
│   ├── tools.py           # 4 tools (classify, add, query, summary)
│   ├── nodes.py           # Router & agents
│   └── main.py            # Graph assembly
├── .env                   # API keys (create this!)
├── langgraph.json         # LangGraph Studio config
└── requirements.txt       # Dependencies
```

## Setup & Installation

### 1. Prerequisites

- Python 3.11 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

### 2. Clone & Install

```bash
# Navigate to project folder
cd expense-manager

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure Environment

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=sk-your-actual-api-key-here
```

⚠️ **Important**: Never commit your `.env` file to git!

## Running the Project

You need **2 terminals** running simultaneously:

### Terminal 1: Start the API Server

```bash
uvicorn api.server:app --reload
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

### Terminal 2: Start LangGraph Studio

```bash
langgraph dev
```

You should see:
```
🎨 Opening Studio in your browser...
URL: https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024
```

## Using the Assistant

Once both servers are running, open the LangGraph Studio URL and try:

### Example Conversations

**Add an expense:**
```
You: I bought coffee for $5
AI: ✅ Added: $5 for food (coffee)
```

**Add multiple expenses:**
```
You: I spent $20 on lunch and $3 on bus fare
AI: ✅ Added 2 expenses: $20 for lunch and $3 for bus
```

**Query expenses:**
```
You: Show me my food expenses
AI: 📋 Your food expenses:
    - $5 | coffee
    - $20 | lunch
```

**Get summary:**
```
You: What's my total spending?
AI: 💰 Total: $28
    📊 By Category:
    - food: $25
    - transport: $3
```

**General chat:**
```
You: Hello!
AI: Hi there! I'm your expense manager. You can tell me about your expenses or ask about your spending.
```

## How It Works

1. **User sends message** → Router classifies intent (add/query/general)
2. **Router routes** → Sends to appropriate agent
3. **Agent uses tools** → Calls API to add/query data
4. **API responds** → Returns data from in-memory database
5. **AI responds** → Formats response naturally for user

## API Endpoints

The FastAPI server provides:

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/expenses/` | POST | Add new expense |
| `/expenses/` | GET | List expenses (optional category filter) |
| `/expenses/summary` | GET | Get total and breakdown by category |

Test the API directly:
```bash
# Add expense
curl -X POST http://127.0.0.1:8000/expenses/ \
  -H "Content-Type: application/json" \
  -d '{"amount": 5, "category": "food", "description": "coffee"}'

# Get all expenses
curl http://127.0.0.1:8000/expenses/

# Get summary
curl http://127.0.0.1:8000/expenses/summary
```

## Development

### Project Components

- **`api/server.py`** - FastAPI application with expense endpoints
- **`graph/state.py`** - AgentState definition (messages + intent)
- **`graph/tools.py`** - 4 tools for classification and API calls
- **`graph/nodes.py`** - Router, expense agent, general agent
- **`graph/main.py`** - LangGraph assembly with conditional edges

### Key Concepts

- **ONE ToolNode** - All tools execute through a single node
- **Conditional Edges** - `should_call_tools` decides flow
- **State Management** - Data flows between nodes via `AgentState`
- **Tool Forcing** - Router uses `tool_choice` to ensure classification

## Troubleshooting

### "Module not found" errors
```bash
# Make sure you're in the virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Mac/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### "OpenAI API key not found"
- Check that `.env` file exists in project root
- Verify `OPENAI_API_KEY=sk-...` is set correctly
- Restart LangGraph Studio after creating `.env`

### Port already in use
```bash
# API server (port 8000)
uvicorn api.server:app --reload --port 8001

# LangGraph Studio (port 2024)
# Stop the existing process and restart
```

## Learn More

This project is based on a 2-part tutorial series:
- **Part 1**: Building the API and understanding the architecture
- **Part 2**: Building the LangGraph agent

## License

MIT

## Contributing

Feel free to open issues or submit pull requests!

---

**Built with ❤️ using LangGraph, FastAPI, and OpenAI**
