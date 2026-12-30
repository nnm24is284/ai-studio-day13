
from fastapi import FastAPI, Depends, Header, HTTPException
from app.models import AskRequest, AskResponse
from app.rag import ask_question
import os
import logging

# Create FastAPI application
app = FastAPI(
    title="AI RAG API",
    description="AI Studio Internship Project",
    version="1.0"
)

# Configure logging
logging.basicConfig(level=logging.INFO)

# API key
API_KEY = os.getenv("API_KEY", "dev-secret-key")


# Verify API key
def verify_api_key(x_api_key: str = Header(...)):

    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Invalid API key"
        )


# Health endpoint
@app.get("/health")
def health():

    return {"status": "healthy"}


# Ask endpoint
@app.post(
    "/ask",
    response_model=AskResponse,
    dependencies=[Depends(verify_api_key)]
)
def ask(request: AskRequest):

    logging.info("Received question: %s", request.question)

    answer = ask_question(request.question)

    return AskResponse(answer=answer)
