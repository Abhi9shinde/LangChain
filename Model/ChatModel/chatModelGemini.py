from langchain_google_genai import ChatGoogleGenerativeAI  # this is for ChatModel
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
result = llm.invoke("What is the capital of India?")
print(result.text)  # print the response from the ChatModel
