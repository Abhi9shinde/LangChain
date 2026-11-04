from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

# from langchain_core.prompts import PromptTemplate, load_prompt
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()

chatModel = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
chatHistory = [SystemMessage(content="You are a helpful assistant")]

while True:
    userInput = input("You: ")
    chatHistory.append(HumanMessage(content=userInput))
    if userInput.lower() == "exit":
        break
    result = chatModel.invoke(chatHistory)
    chatHistory.append(AIMessage(content=result.text))
    print("AI: " + result.text)
print(chatHistory)
