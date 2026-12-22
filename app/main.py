
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from rag.retrieval import retrieve_chunks
from llm.gemini_client import generate_answer


app = FastAPI(
    title="Swiggy RAG Assistant",
    description="Question-answering API for our fictional handbook",
    version="1.0"
)


class QuestionRequest(BaseModel):
    question: str = Field(min_length=1)


@app.get("/")
def home():
    return {
        "message": "Swiggy RAG API is running!"
    }


@app.post("/ask")
def ask_question(request: QuestionRequest):

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    try:
        # Step 1: Retrieve relevant chunks
        retrieved_chunks = retrieve_chunks(
            question,
            top_k=3
        )

        if not retrieved_chunks:
            return {
                "answer": "No relevant information found in the handbook.",
                "sources": []
            }

        # Step 2: Generate answer using Gemini
        answer = generate_answer(
            question,
            retrieved_chunks
        )

        if not answer:
            raise HTTPException(
                status_code=503,
                detail="Gemini is temporarily unavailable."
            )

        # Step 3: Prepare source information
        sources = []

        for chunk in retrieved_chunks:
            sources.append({
                "page_number": chunk["metadata"]["page_number"],
                "similarity_score": chunk.get("similarity_score")
            })

        return {
            "question": question,
            "answer": answer,
            "sources": sources
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
