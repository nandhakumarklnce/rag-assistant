
from ingestion.pdf_loader import extract_pages


# 1. Chunking configuration
CHUNK_SIZE = 500
CHUNK_OVERLAP = 100


# 2. Function to create chunks
def create_chunks(all_pages):

    chunks = []

    # Process each PDF page
    for page_data in all_pages:

        # Extract page number and text
        page_number = page_data["page_number"]
        page_text = page_data["text"]

        # Convert page text into individual words
        words = page_text.split()

        # Starting position
        start = 0

        # Continue until all words are processed
        while start < len(words):

            # Calculate ending position
            end = start + CHUNK_SIZE

            # Extract words for the current chunk
            chunk_words = words[start:end]

            # Convert word list into a text string
            chunk_text = " ".join(chunk_words)

            # Store chunk with its page number
            if chunk_text.strip():

                chunks.append({
                    "chunk_id": len(chunks) + 1,
                    "page_number": page_number,
                    "text": chunk_text
                })

            # Move forward, maintaining overlap
            start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks


# 3. Run the chunking process
if __name__ == "__main__":

    # Extract pages from PDF
    pages = extract_pages()

    # Create chunks
    chunks = create_chunks(pages)

    # Display total chunks
    print("\nChunking completed!")
    print("Total pages:", len(pages))
    print("Total chunks:", len(chunks))

    # Display first three chunks
    for chunk in chunks[:3]:

        print("\n------------------------------")
        print("Chunk ID:", chunk["chunk_id"])
        print("Page Number:", chunk["page_number"])
        print("Text:", chunk["text"][:200])
        print("------------------------------")
