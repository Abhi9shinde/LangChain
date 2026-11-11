from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

parser = StrOutputParser()

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
prompt1 = PromptTemplate(
    template="You are a Expert in {topic}. Please provide a detailed report on the topic.",
    input_variables=["topic"],
)

prompt2 = PromptTemplate(
    template="Write top 5 points about the provided report, which will inshort the key points of the report.\n{report}",
    input_variables=["report"],
)

chain = prompt1 | model | parser | prompt2 | model | parser
result = chain.invoke({"topic": "Python programming"})
print(result)
