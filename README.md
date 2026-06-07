# Decentralized Multi-Agent Shopping System (ANP & A2A)

This repository features a fully functional multi-agent ecosystem built from scratch using Python. It demonstrates the intersection of **Agentic Programming**, **Agent-to-Agent (A2A)** communication, and **Agent Network Protocol (ANP)** concepts.

The system allows an AI agent to read a local shopping list via MCP, discover services dynamically through a central registry, and execute standard-compliant transactions.

## 🏗️ Architecture & Component Flow

1. **Directory Node (`directory_node.py` - Port 8000):** Acts as the ANP Registry (the network's phonebook). It exposes endpoints for agent registration (`POST /register`) and service lookup (`GET /search`).
2. **Seller Server (`verkaeufer.py` - Port 9000):** A FastAPI app managing warehouse state. It uses an asynchronous `lifespan` event-hook to automatically register its `lebensmittel` (grocery) service to the Directory Node upon startup.
3. **Buyer Agent (`kaeufer.py` - FastMCP):** An AI-driven agent running via the Antigravity CLI. It reads a local `einkaufsliste.json` and uses tools to dynamically query the Directory Node for a seller URL before initiating JSON-RPC 2.0 communication.

## 🚀 Getting Started

### Prerequisites
Make sure you have [uv](https://github.com/astral-sh/uv) installed.

### Installation
Clone the repository and sync dependencies:
```bash
git clone [https://github.com/fabiano225/anp-a2a-mcp-shopping.git](https://github.com/fabiano225/anp-a2a-mcp-shopping.git)
cd anp-a2a-mcp-shopping
uv sync
```

### Running the System
To see the dezentralized orchestration in action, open two separate terminals and start the components in the following order:
1. **Start the Directory Node:**
```bash
uv run --with uvicorn uvicorn directory_node:app --reload --port 8000
```

2. **Start the Seller Server:** (It will instantly register itself at port 8000)
```bash
uv run --with uvicorn uvicorn verkaeufer:app --reload --port 9000
```

3. **Run your AI Agent:**
Connect `kaeufer.py` to your preferred LLM interface (e.g., Antigravity CLI) using the standard MCP configuration.


## 📝 Protocols Used
* MCP (Model Context Protocol): For exposing local files and network tools directly to the LLM.
* A2A (Agent-to-Agent): Standardized communication utilizing strict JSON-RPC 2.0 specifications.
* ANP (Agent Network Protocol): Decoupling hardcoded endpoints by implementing dynamic service discovery.