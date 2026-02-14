import os
from dotenv import load_dotenv

from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import Chroma

load_dotenv()

# 1️⃣ Load embeddings (same model you used before)
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

# 2️⃣ Load existing vector DB
vectorstore = Chroma(
    persist_directory="vector_db",
    embedding_function=embeddings
)

# 3️⃣ Ask a test question
query = "What is the warranty period for boat products?"

results = vectorstore.similarity_search(query, k=3)

print("\n🔎 Top Results:\n")

for i, doc in enumerate(results):
    print(f"\n--- Result {i+1} ---\n")
    print(doc.page_content[:400])