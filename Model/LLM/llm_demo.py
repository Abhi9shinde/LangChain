from langchain_google_genai import GoogleGenerativeAI  # this is for LLM
from dotenv import load_dotenv

load_dotenv()

llm = GoogleGenerativeAI(model="gemini-3.5-flash-lite")
result = llm.invoke(
    "Write a poem about the beauty of nature."
)  # generate a request to the LLM and get a response
print(result)  # print the response from the LLM
