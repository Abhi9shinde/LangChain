"""

Original file is located at
    https://colab.research.google.com/drive/1d-2WV3oS71zRvcGgEkW_4acUmMk7iuDp
"""

# !pip install langchain chromadb faiss-cpu openai tiktoken langchain_google_genai langchain-community wikipedia

# !pip install langchain-core

from google.colab import userdata
import os

os.environ["GOOGLE_API_KEY"] = userdata.get("GOOGLE_API_KEY")

from langchain_community.retrievers import WikipediaRetriever

# Initialize the retriever (optional: set language and top_k)
retriever = WikipediaRetriever(top_k_results=2, lang="en")

# Define your query
query = (
    "the geopolitical history of india and pakistan from the perspective of a chinese"
)

# Get relevant Wikipedia documents
docs = retriever.invoke(query)

docs
