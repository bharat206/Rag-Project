from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()


class Settings(BaseSettings):
    # App
    APP_NAME: str = "DocuChat"
    ENV: str = "development"
    DEBUG: bool = True

    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # 🔹 Groq (FREE)
    GROQ_API_KEY: str
    GROQ_MODEL: str = "llama-3.1-8b-instant"


    # Vector DB
    VECTOR_STORE_PATH: str

    # Uploads
    UPLOAD_DIR: str = "data/uploads"
    MAX_FILE_SIZE_MB: int = 20


settings = Settings()
