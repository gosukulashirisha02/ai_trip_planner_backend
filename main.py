from fastapi import FastAPI,Query
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain.tools import tool
from tavily import TavilyClient

from dotenv import load_dotenv
load_dotenv()
import os
import requests







client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)


app=FastAPI()
OPENWEATHER_API_KEY=os.getenv("OPENWEATHER_API_KEY")


llm=ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)

@tool
def get_temp_details(city:str):
    """
    Get the current weather information for a city from OpenWeatherMap.
    Use this tool whenever the user asks about weather, temperature,
    rain, humidity, forecast, umbrella recommendation, or climate conditions.
    """
    res=requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_API_KEY}")
    print(res.status_code)
    print(res.text)
    return res.json()

@tool
def web_tool(question: str):
    """
    Search the web using Tavily.
    """
    result = client.search(
        query=question,
        max_results=5
    )
    return result
@tool
def budget_calculator(days:int):
    """
    calculate travel budget
    """
    hotel = days * 2000
    food = days * 1000
    transport = days * 800
    activities = days * 600
    total = hotel + food + transport + activities
    return {
        "hotel": hotel,
        "food": food,
        "transport": transport,
        "activities": activities,
        "total_budget": total
    }

agent=create_agent(
    model=llm,
    tools=[
        get_temp_details,web_tool,budget_calculator
    ]
)

@app.get("/") 
def home(): 
    return{ "msg":"backend running successfully" }

@app.post("/tool_calling")
def incoming_weather_params(
    city:str=Query(...),
    question:str=Query(...)
    ):
    result = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": f"""
                Use the get_temp_details tool to fetch the current weather
                for {city}. Then answer this question:

                {question}

                Do not provide general climate information.
                Use only the tool output.
                """
            }
        ]
    })

    return result

@app.post("/web_tool_calling")
def incoming_web_search_(question:str=Query(...)):
    result = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ]
    })

    
    return result
@app.post("/budget_tool_calling")
def budget_tool_calling(
    destination:str=Query(...),
    days:int=Query(...)
):
    result = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": f"""
                Call the budget_calculator tool with:
                days = {days}

                Then generate a travel budget report for {destination}
                in exactly this format:

                Estimated Budget for {destination} ({days} Days)

                Hotel: ₹...
                Food: ₹...
                Transport: ₹...
                Activities: ₹...

                Total Budget: ₹...
                """
            }
        ]
    })

    return result