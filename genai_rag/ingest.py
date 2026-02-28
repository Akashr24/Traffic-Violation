from langchain.document_loaders import TextLoader
from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings

loader = TextLoader("traffic_rules.txt")
documents = loader.load()

embeddings = HuggingFaceEmbeddings()
db = FAISS.from_documents(documents, embeddings)

db.save_local("vector_store")
