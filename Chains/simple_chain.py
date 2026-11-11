from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt = PromptTemplate(
    template="Generate 5 intersting facts about {topic}.", input_variables=["topic"]
)

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
parser = StrOutputParser()

chain = (
    prompt | model | parser
)  # using pipe operator to chain the prompt, model, and parser together
result = chain.invoke({"topic": "Python programming"})
print(result)
