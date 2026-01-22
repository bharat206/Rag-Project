from langchain_groq import ChatGroq
from backend.app.core.config import settings

def get_ragas_llm():
    """
    LLM wrapper for RAGAS evaluation (Groq)
    """
    return ChatGroq(
        groq_api_key=settings.GROQ_API_KEY,
        model_name=settings.GROQ_MODEL,
        temperature=0.0
    )
