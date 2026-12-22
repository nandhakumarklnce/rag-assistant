
from pathlib import Path
import chromadb

from ingestion.pdf_loader import extract_pages
from ingestion.chunking import create_chunks
from ingestion.embedding import (
    load_embedding_model,
    generate_embeddings
)


# 1. Define database location
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "vectorstore" / "chroma_db"


# 2. Initialize persistent ChromaDB
client = chromadb.PersistentClient(
    path=str(DB_PATH)
)


# 3. Create or access a collection
collection = client.get_or_create_collection(
    name="swiggy_handbook",
    metadata={"hnsw:space": "cosine"}
)


# 4. Store embedded chunks in ChromaDB
def store_chunks(embedded_chunks):

    if not embedded_chunks:
        print("No chunks available to store.")
        return

    ids = []
    documents = []
    metadatas = []
    embeddings = []

    for chunk in embedded_chunks:

        ids.append(str(chunk["chunk_id"]))

        documents.append(chunk["text"])

        metadatas.append({
            "page_number": chunk["page_number"]
        })

        embeddings.append(
            chunk["embedding"].tolist()
        )

    # Insert or update records
    collection.upsert(
        ids=ids,
        documents=documents,
        metadatas=metadatas,
        embeddings=embeddings
    )

    print("\nChunks stored successfully!")
    print("Total records in database:", collection.count())


# 5. Run the complete storage pipeline
if __name__ == "__main__":

    # Extract PDF text
    pages = extract_pages()

    # Create chunks
    chunks = create_chunks(pages)

    print("Total chunks:", len(chunks))

    # Load embedding model
    model = load_embedding_model()

    # Generate embeddings
    embedded_chunks = generate_embeddings(chunks, model)

    # Store in ChromaDB
    store_chunks(embedded_chunks)
