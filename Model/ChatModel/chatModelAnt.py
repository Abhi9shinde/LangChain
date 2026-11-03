from langchain_anthropic import ChatAnthropic  # this is for ChatModel
from dotenv import load_dotenv

load_dotenv()

chat_model = ChatAnthropic(model="claude-3.0")
result = chat_model.invoke("What is the capital of India?")
print(result.text)  # print the response from the ChatModel
