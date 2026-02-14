import streamlit as st
from dotenv import load_dotenv

from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings
)

from langchain_community.vectorstores import Chroma

load_dotenv()

# ⭐ Page setup
st.set_page_config(
    page_title="AI Support Assistant",
    layout="centered"
)

# ⭐ Minimal styling to feel like a real chatbot
st.markdown("""
<style>
.block-container {
    padding-top: 2rem;
    max-width: 700px;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    "<h3 style='margin-bottom:0;'>🤖&nbsp;&nbsp;boAt Assistant</h3>",
    unsafe_allow_html=True
)

st.caption("Ask about warranty, repair, service centers, or product issues")

# ⭐ Session memory
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Load embeddings + vector DB
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

vectorstore = Chroma(
    persist_directory="vector_db",
    embedding_function=embeddings
)

# Gemini model
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.3
)

# ⭐ Show previous messages
for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ⭐ Chat input
user_input = st.chat_input("Type your question...")

if user_input:
    st.session_state.chat_history.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # Retrieve context
    docs = vectorstore.similarity_search(user_input, k=4)

    context = "\n\n".join([d.page_content for d in docs])
    sources = list(set([d.metadata.get("source", "Unknown") for d in docs]))

    history_text = "\n".join(
        [f"{m['role']}: {m['content']}" for m in st.session_state.chat_history[-6:]]
    )

    prompt = f"""
You are a friendly and simple customer support assistant for a consumer electronics brand.

Rules:
- Speak like a helpful WhatsApp support agent.
- Keep answers short and clear.
- Avoid technical language.
- Use ONLY the provided context.

Conversation History:
{history_text}

Context:
{context}

Customer Question:
{user_input}
"""

    response = llm.invoke(prompt)
    answer = response.content

    with st.chat_message("assistant"):
        st.markdown(answer)

        # ⭐ Clean Sources UI
        with st.expander("📄 Sources Used"):
            for s in sources:
                st.markdown(f"- {s}")

    st.session_state.chat_history.append(
        {"role": "assistant", "content": answer}
    )