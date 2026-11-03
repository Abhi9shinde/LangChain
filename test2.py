from langchain_huggingface import (
    ChatHuggingFace,
    HuggingFaceEndpoint,
)
from dotenv import load_dotenv
import os

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="openai/gpt-oss-120b",
    task="text-generation",
    max_new_tokens=256,
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_API_TOKEN"),
)

chatModel = ChatHuggingFace(llm=llm)

result = chatModel.invoke("What is the capital of India?")
print(result.content)
