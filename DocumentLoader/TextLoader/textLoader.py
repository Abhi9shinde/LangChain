from langchain_community.document_loaders import TextLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
parser = StrOutputParser()
prompt = PromptTemplate(
    template="Write a summary for the following poem \n{poem}", input_variables=["poem"]
)

loader = TextLoader("cricket.txt", encoding="utf8")

docs = loader.load()

chain = prompt | model | parser
result = chain.invoke({"poem": docs[0].page_content})

print(result)
