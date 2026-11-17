from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from dotenv import load_dotenv
from langchain_community.tools import DuckDuckGoSearchRun
import requests
from langchain.agents import create_agent
import os

load_dotenv()

searchTool = DuckDuckGoSearchRun()


@tool
def get_weather_data(city: str) -> str:
    """
    Get current weather data for a given city using WeatherAPI.
    """
    api_key = os.getenv("WEATHERAPI_API_KEY")
    if not api_key:
        return "WeatherAPI key is missing."
    url = "https://api.weatherapi.com/v1/current.json"
    try:
        response = requests.get(url, params={"key": api_key, "q": city}, timeout=10)
        response.raise_for_status()
        data = response.json()
        current = data["current"]
        return (
            f"Weather in {city}: "
            f"{current['condition']['text']}, "
            f"Temperature: {current['temp_c']}°C, "
            f"Feels like: {current['feelslike_c']}°C, "
            f"Humidity: {current['humidity']}%"
        )

    except requests.RequestException as e:
        return f"Could not retrieve weather data: {e}"


llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
# NOW EARLIER IN LEGACY CODE WE HAD TO CREATE A PROMPT AND THEN CREATE A AGENT AND THEN AGENTEXECUTOR, NOW WE CAN SIMPLY CREATE AN AGENT DIRECTLY USING THE create_agent FUNCTION
agent = create_agent(model=llm, tools=[searchTool, get_weather_data])

response = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "What's the capital of madhya pradesh and whats its current weather like?",
            }
        ]
    }
)
print(response["messages"][-1].text)  # This will print the weather data for Pune
