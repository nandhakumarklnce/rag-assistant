
from pathlib import Path
import chromadb

from ingestion.embedding import load_embedding_model


# 1. Database location
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "vectorstore" / "chroma_db"


# 2. Connect to existing ChromaDB
client = chromadb.PersistentClient(
    path=str(DB_PATH)
)


# 3. Access existing collection
collection = client.get_collection(
    name="swiggy_handbook"
)


# 4. Load embedding model
model = load_embedding_model()


# 5. Search for relevant chunks
def retrieve_chunks(question, top_k=3):

    # Convert user question into embedding
    question_embedding = model.encode(
        [question],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    # Search ChromaDB
    results = collection.query(
        query_embeddings=question_embedding.tolist(),
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"]
    )

    # Display retrieved results
    retrieved_chunks = []

    for i in range(len(results["documents"][0])):

       distance = results["distances"][0][i]

       chunk = {
            "text": results["documents"][0][i],
            "metadata": results["metadatas"][0][i],
            "distance": distance,
            "similarity_score": 1 - distance
        }

    retrieved_chunks.append(chunk)

    return retrieved_chunks


# 6. Test retrieval
if __name__ == "__main__":

    question = input("Ask a question about the handbook: ")

    results = retrieve_chunks(question, top_k=3)

    print("\nRetrieved Results:")

    for i, chunk in enumerate(results, start=1):

        print("\n----------------------------")
        print("Result:", i)
        print("Page:", chunk["metadata"]["page_number"])
        print("Distance:", chunk["distance"])
        print("Content:", chunk["text"])
        print("Similarity:", round(chunk["similarity_score"], 3))
        print("----------------------------")
