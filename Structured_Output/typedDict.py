from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from typing import TypedDict

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")


# schema
class Review(TypedDict):
    summary: str
    sentiment: str


structuredModel = model.with_structured_output(Review)

result = structuredModel.invoke(
    """the hardware is good but the software is bad. there
are too many pre-installed apps and the UI is not user-friendly. The battery life is also disappointing."""
)

print(result["summary"])
print(result["sentiment"])
