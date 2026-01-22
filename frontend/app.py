import streamlit as st
import requests

API_BASE_URL = "http://127.0.0.1:8003"

st.set_page_config(page_title="DocuChat", page_icon="📄", layout="wide")

# =========================
# Sidebar - Upload
# =========================
st.sidebar.title("📄 Upload Document")

uploaded_file = st.sidebar.file_uploader(
    "Upload PDF or TXT",
    type=["pdf", "txt"]
)

if uploaded_file:
    with st.sidebar:
        with st.spinner("Uploading & indexing document..."):
            res = requests.post(
                f"{API_BASE_URL}/upload",
                files={"file": uploaded_file}
            )
        if res.status_code == 200:
            st.success("Document uploaded successfully!")
        else:
            st.error(res.text)

# =========================
# Chat UI
# =========================
st.title("💬 DocuChat")
st.caption("Chat with your uploaded documents")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("Ask a question about your documents...")

if user_input:
    st.session_state.chat_history.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            res = requests.post(
                f"{API_BASE_URL}/query",
                json={
                    "question": user_input,
                    "top_k": 3
                }
            )

            if res.status_code == 200:
                data = res.json()
                answer = data["answer"]
                sources = data["sources"]

                st.markdown(answer)

                if sources:
                    with st.expander("📚 Sources"):
                        for i, src in enumerate(sources, 1):
                            st.markdown(f"**Source {i}:**\n{src}")

                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": answer
                })
            else:
                st.error(res.text)
