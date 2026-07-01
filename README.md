# 🤖 MCP Multi-Tool Assistant

A Model Context Protocol (MCP) based multi-tool assistant that integrates multiple local tools such as Weather, Calendar, and Calculator, using Claude Desktop as the MCP client.

---

## 🚀 Overview

This project demonstrates a multi-tool MCP system where each tool runs as an independent Python server and is dynamically invoked by Claude Desktop.

Claude acts as the reasoning layer that:
- Selects the correct tool based on user intent  
- Executes the tool via MCP  
- Combines results intelligently  

---

## 📁 Project Structure

```bash
mcp-multitool-assis/
│
├── weather.py        # 🌤️ Weather MCP server (API-based weather tool)
├── calendar.py       # 📅 Calendar MCP server (event management system)
├── calculator.py     # 🧮 Calculator MCP server (12 mathematical operations)
├── events.json       # 📂 Persistent event storage
├── .venv/            # 🐍 Virtual environment (UV)
├── pyproject.toml    # 📦 Dependencies
└── README.md         # 📘 Documentation

🧰 Tools
🌤️ Weather Tool → Fetches real-time weather, temperature, wind, forecast using API
📅 Calendar Tool → Add, update, delete, search events, find free slots, smart scheduling
🧮 Calculator Tool → 12 operations including arithmetic, powers, roots, factorial, modulus, averages, max/min, BMI

✨ Key Features
Modular MCP architecture
Claude Desktop integration
Independent Python MCP servers
Real-time weather API integration
Intelligent calendar system
Scientific calculator (12 operations)
JSON-based persistent storage
Easily extensible for new tools

🛠️ Tech Stack
Python 3.10+
Model Context Protocol (MCP) 
FastMCP (mcp[cli])
HTTPX
Claude Desktop
UV (Astral)
JSON

 ⚙️ Setup
git clone https://github.com/your-username/mcp-multitool-assis.git
cd mcp-multitool-assistant
uv venv

Activate Environment

Windows:
.venv\Scripts\activate

Mac/Linux:
source .venv/bin/activate

Install Dependencies
uv add mcp[cli] httpx

Run Servers
uv run weather.py
uv run calendar.py
uv run calculator.py

🧠 Claude Desktop Configuration

{
  "mcpServers": {
    "weather": {
      "command": "uv",
      "args": ["--directory", "C:\\ABSOLUTE\\PATH\\TO\\mcp-multitool-assis", "run", "weather.py"]
    },
    "calendar": {
      "command": "uv",
      "args": ["--directory", "C:\\ABSOLUTE\\PATH\\TO\\mcp-multitool-assis", "run", "calendar.py"]
    },
    "calculator": {
      "command": "uv",
      "args": ["--directory", "C:\\ABSOLUTE\\PATH\\TO\\mcp-multitool-assis", "run", "calculator.py"]
    }
  }
}

🔄 How It Works
User sends request Claude understands intent → selects MCP tool → tool executes Python logic → structured output returned → Claude formats final response

Author
Varsha Chavan