from fastapi import FastAPI
from backend.app.api.routes import router
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI(title=os.getenv("APP_NAME"))

app.include_router(router)

# @app.get("/")
# def health_check():
#     return {
#         "status": "OK",
#         "app": os.getenv("APP_NAME"),
#         "environment": os.getenv("ENV")
#     }
