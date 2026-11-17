from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun
import requests
from dotenv import load_dotenv

from langchain_classic.agents import create_react_agent, AgentExecutor
from langchain_classic import hub

load_dotenv()

searchTool = DuckDuckGoSearchRun()

import os

# import requests
# from langchain_core.tools import tool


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

from langchain_core.prompts import PromptTemplate

template = """
Answer the following questions as best you can.
You have access to these tools:
{tools}
Use this format:
Question: the input question
Thought: think about what to do
Action: the action to take, must be one of [{tool_names}]
Action Input: input to the action
Observation: result of the action
... (repeat Thought/Action/Action Input/Observation as needed)
Thought: I now know the final answer
Final Answer: the final answer
Question: {input}
Thought: {agent_scratchpad}
"""

prompt = PromptTemplate.from_template(template)

# Creating agent
agent = create_react_agent(llm=llm, tools=[searchTool, get_weather_data], prompt=prompt)

# Creating agentExecutor
agent_executor = AgentExecutor(
    agent=agent, tools=[searchTool, get_weather_data], verbose=True
)

response = agent_executor.invoke(
    {
        "input": "Find the capital of Madhya Pradesh, then find it's current weather condition"
    }
)
print(response)
