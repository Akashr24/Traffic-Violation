from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings
from transformers import pipeline

embeddings = HuggingFaceEmbeddings()
db = FAISS.load_local("vector_store", embeddings)

generator = pipeline("text-generation", model="gpt2")

def ask_question(query):
    docs = db.similarity_search(query)
    context = docs[0].page_content

    prompt = f"Answer based on:\n{context}\n\nQuestion:{query}"
    response = generator(prompt, max_length=200)
    return response[0]["generated_text"]
