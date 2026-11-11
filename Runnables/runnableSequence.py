from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence

load_dotenv()

prompt = PromptTemplate(
    template="You are a world class comic, and you have to write a one liner joke about {topic}",
    input_variables=["topic"],
)

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
parser = StrOutputParser()

# chain = prompt | model | parser OR
chain = RunnableSequence(prompt, model, parser)
result = chain.invoke({"topic": "Python programming"})
print(result)
