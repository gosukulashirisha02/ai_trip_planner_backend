AI Travel Planner Agent ✈️
Overview
AI Travel Planner is a multi-tool Agentic AI application built using FastAPI, Streamlit, LangChain, and Groq LLM. The AI Agent intelligently chooses the appropriate tool based on the user's query.
Features
🌦 Real-time Weather Information
🌍 Web Search using Tavily API
🧮 Travel Budget Estimation
🤖 Agentic AI Tool Calling
⚡ FastAPI Backend
🎨 Streamlit Frontend
Tech Stack
Python
FastAPI
Streamlit
LangChain
Groq (Llama 3.3 70B)
OpenWeather API
Tavily API
Tools Used
Weather Tool
Fetches live weather information using OpenWeather API.
Example:
What is the temperature in Hyderabad?
Should I carry an umbrella today?
Web Search Tool
Searches the internet using Tavily API.
Example:
Best places to visit in Kerala
Top tourist attractions in Goa
Budget Calculator Tool
Calculates estimated travel expenses.
Example:
Budget for a 5-day trip to Kerala
Architecture
User
↓
AI Agent
├── Weather Tool
├── Web Search Tool
└── Budget Calculator
↓
Final Response
Environment Variables
Create a .env file:
GROQ_API_KEY=your_groq_key
OPENWEATHER_API_KEY=your_openweather_key
TAVILY_API_KEY=your_tavily_key
Streamlit Secrets
Create .streamlit/secrets.toml
S_URL="http://127.0.0.1:8000"
Run Backend
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
Run Frontend
cd frontend
pip install -r requirements.txt
streamlit run app.py
API Endpoints
GET / → Health Check
POST /tool_calling → Weather Queries
POST /web_tool_calling → Web Search Queries
POST /budget_tool_calling → Budget Calculation
Sample Query
Plan a 5-day trip to Kerala with weather, places to visit, and estimated budget.
Conclusion:
AI Travel Planner is an Agentic AI application that uses weather, web search, and budget tools to help users plan trips efficiently. It demonstrates practical skills in LangChain, FastAPI, Streamlit, API Integration, and Tool Calling, making it a strong real-world Generative AI project. 🚀