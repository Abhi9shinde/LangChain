from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("dl-curriculum.pdf")
docs = loader.load()
splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=0)

print(splitter.split_documents(docs))
