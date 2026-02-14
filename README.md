🤖 boAt Assistant — AI Customer Support Chatbot (RAG + Gemini)

boAt Assistant is a Retrieval-Augmented Generation (RAG) based AI chatbot designed to simulate a real customer support assistant for consumer electronics brands.

The chatbot answers customer queries using real help-center content such as warranty policies, repair information, and service center details.

This project demonstrates how businesses can automate repetitive support questions using AI while grounding responses in company knowledge.


--------------------------------------------------
🚀 Features
--------------------------------------------------

✔️ Gemini-powered AI responses
✔️ Retrieval-Augmented Generation (RAG)
✔️ Vector Database using Chroma
✔️ Conversation memory
✔️ Source citation for transparency
✔️ Streamlit chat UI
✔️ Floating website chatbot widget demo

The assistant behaves like a real WhatsApp-style support agent rather than a technical AI tool.


--------------------------------------------------
🧠 How It Works
--------------------------------------------------

1. Company support documents are stored inside the /docs folder.
2. Documents are automatically split into chunks.
3. Gemini embeddings convert text into vectors.
4. Chroma vector database stores searchable knowledge.
5. When a user asks a question:
   - Relevant chunks are retrieved
   - Context is sent to Gemini LLM
   - AI generates grounded support answers


Architecture Flow:

User Question
      ↓
Vector Search (Chroma)
      ↓
Context Retrieval
      ↓
Gemini LLM
      ↓
AI Response with Sources


--------------------------------------------------
📂 Project Structure
--------------------------------------------------

app.py              → Streamlit chat UI
ingest.py           → Document embedding pipeline
query.py            → Retrieval testing script
docs/               → Knowledge base files
vector_db/          → Local vector database (ignored in git)


--------------------------------------------------
⚙️ Installation
--------------------------------------------------

1) Clone the repository

2) Create virtual environment

   python3.11 -m venv venv
   source venv/bin/activate

3) Install dependencies

   pip install -r requirements.txt


--------------------------------------------------
🔑 Environment Variables
--------------------------------------------------

Create a .env file:

GOOGLE_API_KEY=your_api_key_here


--------------------------------------------------
▶️ Run the Project
--------------------------------------------------

Step 1 — Build Vector Database

python ingest.py


Step 2 — Launch Chat UI

streamlit run app.py


--------------------------------------------------
🌐 Floating Website Chat Demo
--------------------------------------------------

A floating chatbot widget is included to simulate how businesses can embed the AI assistant into their websites.

The demo uses an iframe to display the Streamlit chat interface inside a floating chat window.


--------------------------------------------------
🎯 Use Case
--------------------------------------------------

This project is designed as a portfolio-ready AI solution for:

- E-commerce brands
- Consumer electronics companies
- Small businesses with repetitive customer queries
- Support automation prototypes


--------------------------------------------------
⚠️ Disclaimer
--------------------------------------------------

This project uses publicly available support content for demonstration purposes only.
It is not an official chatbot for boAt.


--------------------------------------------------
✨ Author
--------------------------------------------------

Built as an AI Engineering portfolio project demonstrating practical RAG architecture using Gemini and Python.
Harsh Agarwal, Bharatvarsh