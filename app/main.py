from fastapi import FastAPI
from app.api import router

app = FastAPI(title="SHL GenAI Assessment Recommendation System")

app.include_router(router)
