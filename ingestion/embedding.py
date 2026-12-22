
from sentence_transformers import SentenceTransformer

from ingestion.pdf_loader import extract_pages
from ingestion.chunking import create_chunks


# 1. Select the embedding model
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


# 2. Load the embedding model
def load_embedding_model():

    model = SentenceTransformer(
        MODEL_NAME,
        device="cpu"
    )

    return model


# 3. Generate embeddings for our chunks
def generate_embeddings(chunks, model):

    # Collect text from all chunks
    texts = [chunk["text"] for chunk in chunks]

    # Convert text into numerical vectors
    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    # Attach each vector to its corresponding chunk
    for chunk, embedding in zip(chunks, embeddings):

        chunk["embedding"] = embedding

    return chunks


# 4. Execute the embedding pipeline
if __name__ == "__main__":

    # Extract PDF pages
    pages = extract_pages()

    # Create text chunks
    chunks = create_chunks(pages)

    print("Total chunks:", len(chunks))

    # Load embedding model
    print("\nLoading embedding model...")

    model = load_embedding_model()

    print("Embedding model loaded!")

    # Generate embeddings
    embedded_chunks = generate_embeddings(chunks, model)

    # Display results
    print("\nEmbedding generation completed!")

    print("Total embedded chunks:", len(embedded_chunks))

    print(
        "First embedding dimensions:",
        embedded_chunks[0]["embedding"].shape
    )

    print(
        "First 10 vector values:",
        embedded_chunks[0]["embedding"][:10]
    )
