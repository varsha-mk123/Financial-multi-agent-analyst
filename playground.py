import os
import json
import logging
from dotenv import load_dotenv

# phi imports
from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.yfinance import YFinanceTools
from phi.tools.duckduckgo import DuckDuckGo
from phi.playground import Playground, serve_playground_app

load_dotenv()
logging.basicConfig(level=logging.INFO)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
PHI_API_KEY = os.getenv("PHI_API_KEY")

if not GROQ_API_KEY:
    logging.warning("GROQ_API_KEY not set in environment. Make sure .env contains GROQ_API_KEY.")

# Simple local file-based memory for demonstrations
MEMORY_PATH = os.path.join(os.path.dirname(__file__), "agent_memory.json")

class SimpleMemory:
    def __init__(self, path=MEMORY_PATH):
        self.path = path
        if not os.path.exists(self.path):
            self._write({})

    def _read(self):
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}

    def _write(self, data):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def save(self, key, value):
        data = self._read()
        data[key] = value
        self._write(data)

    def load(self, key, default=None):
        return self._read().get(key, default)

memory = SimpleMemory()

# Helper to build Groq model safely (adapter so future changes are localised)
def make_groq_model(model_id: str):
    # The Groq wrapper in phi may read API key from env; if it accepts api_key param, pass it
    try:
        # Try passing the api_key if supported
        return Groq(id=model_id)
    except TypeError:
        # Fallback if signature differs
        return Groq(model_id)

# Web search agent
web_search_agent = Agent(
    name='Web Search Agent',
    role='Search the web for information',
    model=make_groq_model('llama-3.3-70b-versatile'),
    tools=[DuckDuckGo()],
    instructions=['Always include sources with timestamps for retrieved data.'],
    show_tool_calls=True,
    markdown=True
)

# Financial agent
financial_agent = Agent(
    name='Financial Agent',
    role='Provide financial data and analysis',
    model=make_groq_model('llama-3.3-70b-versatile'),
    tools=[YFinanceTools(stock_price=True, analyst_recommendations=True,
                        stock_fundamentals=True, company_info=True, technical_indicators=True)],
    show_tool_calls=True,
    description="You are an investment analyst that researches stock prices, analyst recommendations, and stock fundamentals.",
    instructions=[
        "Format responses using Markdown. Use tables for structured data. When possible include sources and timestamps."
    ],
    markdown=True
)

# Multi-agent orchestrator (team leader)
multi_ai_agent = Agent(
    team=[web_search_agent, financial_agent],
    model=make_groq_model('llama-3.3-70b-versatile'),
    instructions=["Use the web search agent for up-to-date news and the financial agent for structured financial data."],
    show_tool_calls=True,
    markdown=True,
)

# Small helper functions to use memory within agent responses (not part of phi API)
def save_note_to_memory(key: str, note: str):
    memory.save(key, {"note": note, "ts": __import__('time').time()})

def read_note_from_memory(key: str):
    return memory.load(key)

# Example: attach a lightweight tool-like wrapper to the financial agent so it can call our memory
# Note: This does not integrate into phi tool system but demonstrates storing and retrieving memory.
financial_agent.local_memory = {
    'save': save_note_to_memory,
    'load': read_note_from_memory
}

# Playground app with all agents available
app = Playground(agents=[financial_agent, web_search_agent, multi_ai_agent]).get_app()

if __name__ == '__main__':
    # Serve on explicit host/port to avoid https->http mixed content issues in the web UI
    serve_playground_app("playground:app", host="127.0.0.1", port=7777, reload=True)
