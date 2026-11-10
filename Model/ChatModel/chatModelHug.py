from langchain_huggingface import (
    ChatHuggingFace,
    HuggingFaceEndpoint,
)  # this is for ChatModel
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(repo_id="LiquidAI/LFM3-1.7B", task="text-generation")

chatModel = ChatHuggingFace(
    llm=llm
)  # adapts the endpoint to LangChain's chat-model interface.
result = chatModel.invoke("What is the capital of India?")
print(result.content)
