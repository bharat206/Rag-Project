from groq import Groq
from backend.app.services.retrieval import Retriever
from backend.app.services.reranker import ReRanker
from backend.app.services.memory import ConversationMemory
from backend.app.core.config import settings

client = Groq(api_key=settings.GROQ_API_KEY)

# ✅ Single global memory
memory = ConversationMemory(max_turns=5)


class RAGService:
    def __init__(self):
        self.retriever = Retriever(
            index_path=settings.VECTOR_STORE_PATH
        )
        self.reranker = ReRanker()

    def generate_answer(self, question: str, top_k: int = 5):
        # 1️⃣ Get conversation history
        history = memory.get("default")

        # 2️⃣ Retrieve context
        retrieved = self.retriever.retrieve(question, top_k=top_k * 2)

        if not retrieved:
            answer = "I don't know based on the provided documents."
            memory.add("default", "user", question)
            memory.add("default", "assistant", answer)
            return {"answer": answer, "sources": []}

        reranked = self.reranker.rerank(question, retrieved, top_n=top_k)
        context = "\n\n".join(reranked)

        # 3️⃣ Build prompt with memory
        conversation_text = ""
        for turn in history:
            conversation_text += f"{turn['role'].capitalize()}: {turn['content']}\n"

        prompt = f"""
You are a document-based assistant.

Conversation so far:
{conversation_text}

Context:
{context}

Rules:
- Use only the context and conversation
- If unsure, say "I don't know"

User question:
{question}

Answer:
"""

        response = client.chat.completions.create(
            model=settings.GROQ_MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.1
        )

        answer = response.choices[0].message.content.strip()

        # 4️⃣ Save to memory
        memory.add("default", "user", question)
        memory.add("default", "assistant", answer)

        return {
            "answer": answer,
            "sources": reranked
        }
