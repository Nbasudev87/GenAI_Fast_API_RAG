from contextlib import asynccontextmanager

from fastapi import FastAPI
from dotenv import load_dotenv

from src.api import router as rag_router
from src.database import Base, engine


load_dotenv()


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="RAG Tutorials API",
    version="0.1.0",
    lifespan=lifespan,
)
app.include_router(rag_router)


@app.get("/")
def read_root():
    return {"message": "RAG API is running"}
