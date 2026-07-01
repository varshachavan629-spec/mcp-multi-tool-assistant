<<<<<<< HEAD
MCP Multi-Tool Assistant

A Model Context Protocol (MCP) based multi-tool assistant that integrates multiple local tools such as Weather, Calendar, and Calculator, using Claude Desktop as the MCP client.

Clone Repository
git clone https://github.com/your-username/mcp-multitool-assis.git
cd mcp-multitool-assistant

🚀 Overview

This project demonstrates a multi-tool MCP system where each tool runs as an independent Python server and is dynamically invoked by Claude Desktop.

Claude acts as the reasoning layer that selects the correct tool based on user intent and combines results intelligently.

Project Structure

mcp-multitool-assis/
│
├── weather.py        # 🌤️ Weather MCP server (API-based weather tool)
├── calendar.py       # 📅 Calendar MCP server (event management system)
├── calculator.py     # 🧮 Calculator MCP server (12 mathematical operations)
├── events.json       # 📂 Persistent event storage
│
├── .venv/            # 🐍 Virtual environment (UV)
├── pyproject.toml    # 📦 Project dependencies
└── README.md         # 📘 Project documentation

Tools Included

🌤️ Weather Tool (weather.py)
Fetches real-time weather data using API
Returns temperature, condition, wind, and forecast
Supports location-based queries
📅 Calendar Tool (calendar.py)

Advanced event management system supporting:

➕ Add events
🔍 Search events (by date, title, keyword)
✏️ Update existing events
📋 List all events
🧠 Find best available time slots
❌ Delete events
⏳ Detect free time slots automatically

👉 Acts as a lightweight intelligent scheduling system.

🧮 Calculator Tool (calculator.py)

Supports 12 mathematical operations, including:

➕ Basic Arithmetic
Add, subtract, multiply, divide
🔢 Advanced Math
Power / exponentiation
Square root
Factorial
Modulus
📊 Percentage Operations
X% of a value
Percentage calculation
📈 Statistical Operations
Average
Maximum
Minimum

🧠 Utility Function
Body Mass Index (BMI)

✨ Key Features
🔌 Modular MCP architecture
🤖 Claude Desktop integration
⚙️ Independent Python tool servers
🌤️ Real-time weather API integration
📅 Intelligent calendar system (search, update, free slots)
🧮 Scientific calculator with 12 operations
📂 JSON-based persistent storage
🚀 Easily extensible for new tools

🛠️ Tech Stack
🐍 Python 3.10+ – Core programming language for all MCP tools
🔗 Model Context Protocol (MCP) – Framework for tool communication with Claude
⚡ FastMCP (mcp[cli]) – Lightweight server framework for building MCP tools
🌐 HTTPX – Used for API calls in Weather tool
🧠 Claude Desktop – MCP client for tool orchestration and reasoning
📦 UV (Astral) – Fast Python package and environment manager
📂 JSON – Used for calendar event storage (events.json)

Setup Instructions
1. Clone Repository
git clone https://github.com/your-username/mcp-multitool-assis.git
cd mcp-multitool-assistant

2. Create Virtual Environment
uv venv

Activate:

# Windows
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate

3. Install Dependencies
uv add mcp[cli] httpx

4. Run MCP Servers (Local Testing)
uv run weather.py
uv run calendar.py
uv run calculator.py

Claude Desktop MCP Configuration
{
  "mcpServers": {
    "weather": {
      "command": "uv",
      "args": [
        "--directory",
        "C:\\ABSOLUTE\\PATH\\TO\\mcp-multitool-assis",
        "run",
        "weather.py"
      ]
    },
    "calendar": {
      "command": "uv",
      "args": [
        "--directory",
        "C:\\ABSOLUTE\\PATH\\TO\\mcp-multitool-assis",
        "run",
        "calendar.py"
      ]
    },
    "calculator": {
      "command": "uv",
      "args": [
        "--directory",
        "C:\\ABSOLUTE\\PATH\\TO\\mcp-multitool-assis",
        "run",
        "calculator.py"
      ]
    }
  }
}

How MCP System Works
1.User sends request in Claude Desktop
2.Claude analyzes intent
3.Correct MCP tool is selected automatically
4.Tool executes Python logic
5.Structured response is returned
6.Claude formats final output

Example: Weather Tool
get_forecast("Bangalore")

Example: Calendar Tool
Search events
Add / update / delete events
Find best free slots
List all events

Example: Calculator Tool
Supports 12 mathematical operations
Handles scientific + statistical calculations
 
Author
Varsha Chavan
