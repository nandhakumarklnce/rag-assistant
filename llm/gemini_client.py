
import os
from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env")

client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.5-flash-lite"


def generate_answer(question, retrieved_chunks):

    context = ""

    for i, chunk in enumerate(retrieved_chunks, start=1):
        page = chunk["metadata"]["page_number"]

        context += (
            f"\n[Context {i} | Page {page}]\n"
            f"{chunk['text']}\n"
        )

    prompt = f"""
You are an assistant answering questions
about a fictional food delivery company handbook.

Answer using ONLY the provided context.

Rules:
1. Do not invent information.
2. If the answer is unavailable, say:
   "The handbook does not provide this information."
3. Give a clear and simple answer.
4. Mention relevant page numbers.

CONTEXT:
{context}

QUESTION:
{question}
"""
    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        return response.text

    except errors.APIError as e:
        print("\nGemini API is currently unavailable.")
        print("Error:", e)
        return None

if __name__ == "__main__":
    from rag.retrieval import retrieve_chunks

    question = input("\nAsk a question about the handbook: ")

    retrieved_chunks = retrieve_chunks(question, top_k=3)

    if not retrieved_chunks:
        print("No relevant information found.")
    else:
        answer = generate_answer(question, retrieved_chunks)

        if answer:
          print("\nFinal RAG Answer:")
          print(answer)
        else:
          print("\nPlease try again after some time.")