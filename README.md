-----

# Financial Multi-Agent Analyst

A robust **Multi-Agent AI System** built using the **PhiData** framework. This application orchestrates specialized agents—a Web Search Agent and a Financial Data Agent—to perform comprehensive investment research, combining real-time market news with quantitative stock analysis.

-----

## 🏗️ Architecture

The system employs a multi-agent orchestration pattern where a "Team Leader" delegates tasks to specialized agents based on the user's query.

```mermaid
graph TD
    User[User Input] --> Orchestrator[Multi-Agent Orchestrator]
    
    subgraph Agents
        Orchestrator -->|News & Context| WebAgent[Web Search Agent]
        Orchestrator -->|Market Data| FinAgent[Financial Agent]
    end
    
    subgraph Tools
        WebAgent -->|DuckDuckGo| DDG[Search Engine]
        FinAgent -->|YFinance| YF[Yahoo Finance API]
    end
    
    DDG --> WebAgent
    YF --> FinAgent
    
    WebAgent --> Orchestrator
    FinAgent --> Orchestrator
    
    Orchestrator -->|Synthesized Response| User
```

-----

## 🚀 Features

  * **Multi-Agent Orchestration**: Automatically delegates queries to the correct agent (News vs. Data).
  * **Real-Time Financial Data**: Retrieves stock prices, fundamentals, and analyst recommendations via `YFinance`.
  * **Web Intelligence**: Performs live web searches using `DuckDuckGo` to find the latest market news and sentiment.
  * **Interactive Playground**: Includes a web-based UI (Phidata Playground) to interact with agents visually.
  * **Persistent Memory**: (Experimental) Includes local JSON-based memory handling for agent context.
  * **Powered by Groq**: Utilizes the `llama-3.3-70b-versatile` model for high-speed inference.

-----

## 🛠️ Tech Stack

  * **Core Framework**: [Phidata](https://docs.phidata.com/)
  * **LLM Engine**: [Groq](https://groq.com/) (Llama 3.3 70B)
  * **Financial Data**: `yfinance`
  * **Web Search**: `duckduckgo-search`
  * **Environment**: Python, Dotenv

-----


## 📸 Interface

| Playground Interface | Agent Response Example |
|:---:|:---:|
| <img width="1153" height="946" alt="image" src="https://github.com/user-attachments/assets/2f57cad3-2930-48d9-8e51-37c8b879e612" /> | <img width="1153" height="1076" alt="image" src="https://github.com/user-attachments/assets/37bf45da-cbe1-4d69-90d8-8f42a340e254" /> |

-----

## ⚡ Setup Instructions

### 1\. Clone the Repository

```bash
git clone https://github.com/varsha-mk123/financial-multi-agent-analyst.git
cd financial-multi-agent-analyst
```

### 2\. Create a Virtual Environment

It is recommended to use a virtual environment to manage dependencies.

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3\. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4\. Configure Environment Variables

Create a `.env` file in the root directory and add your API keys:

```ini
# .env
GROQ_API_KEY=gsk_...
PHI_API_KEY=phi_...
```

  * **GROQ\_API\_KEY**: Get it from [Groq Cloud](https://console.groq.com/keys).
  * **PHI\_API\_KEY**: Get it from [Phidata](https://docs.phidata.com/).

-----

## 🖥️ Usage

### Option 1: Interactive Playground (Recommended)

Launch the local web server to interact with the agents via a UI.

```bash
python playground.py
```

  * Access the playground at: `http://127.0.0.1:7777`
  * This mode enables you to switch between the `Web Search Agent`, `Financial Agent`, or the combined `Multi-Agent Team`.

### Option 2: CLI Script

Run a specific query directly via the terminal script.

```bash
python financial_agent.py
```

-----

## 💬 Example Prompts

Once the system is running, try these prompts to test the agents' capabilities:

### Financial Analysis

> "Show me the analyst recommendations and stock fundamentals for NVidia (NVDA) and compare it with AMD."

### Market News

> "What are the latest news headlines affecting Tesla's stock price today?"

### Complex Strategy (Multi-Agent)

> "Summarize the latest quarterly report for Apple, check the current stock price, and tell me if analysts recommend buying or selling."

-----

## 📚 API & Component Documentation

### `playground.py`

The entry point for the web interface.

  * **`financial_agent`**: Configured with `YFinanceTools` (price, recommendations, fundamentals).
  * **`web_search_agent`**: Configured with `DuckDuckGo` tool.
  * **`multi_ai_agent`**: The team leader that manages the two sub-agents.
  * **`SimpleMemory`**: A local class handles JSON-based memory persistence in `agent_memory.json`.

### `financial_agent.py`

A standalone script demonstrating how to instantiate the agents and print a streaming response to the console without the web UI.

-----

## 🤝 Contributing

Contributions are welcome\! Please follow these steps:

1.  Fork the repository.
2.  Create a new branch (`git checkout -b feature/AmazingFeature`).
3.  Commit your changes (`git commit -m 'Add some AmazingFeature'`).
4.  Push to the branch (`git push origin feature/AmazingFeature`).
5.  Open a Pull Request.

-----

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

Copyright (c) 2025 VARSHA M K
