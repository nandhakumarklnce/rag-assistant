
from pathlib import Path
import pymupdf


# 1. Define project paths
BASE_DIR = Path(__file__).resolve().parent.parent

PDF_PATH = BASE_DIR / "data" / "Swiggy_Restaurant_Partner_Handbook.pdf"
OUTPUT_PATH = BASE_DIR / "data" / "extracted_text.txt"


# 2. Extract text from every PDF page
def extract_pages():

    # Check whether the PDF exists
    if not PDF_PATH.exists():
        raise FileNotFoundError(f"PDF not found: {PDF_PATH}")

    # Open the PDF
    document = pymupdf.open(PDF_PATH)

    all_pages = []

    try:
        # Loop through every page
        for page_number, page in enumerate(document, start=1):

            # Extract text from the current page
            text = page.get_text("text")

            # Store page number and extracted text
            all_pages.append({
                "page_number": page_number,
                "text": text
            })

    finally:
        # Close the PDF
        document.close()

    # 3. Save extracted text into a text file
    with open(OUTPUT_PATH, "w", encoding="utf-8") as file:

        for page_data in all_pages:

            file.write(
                f"\n--- PAGE {page_data['page_number']} ---\n"
            )

            file.write(page_data["text"])
            file.write("\n")

    # 4. Display extraction details
    print("PDF extraction completed!")
    print("Total pages:", len(all_pages))
    print("Extracted text saved to:", OUTPUT_PATH)

    # Return extracted pages for the chunking program
    return all_pages


# 5. Execute only when this file is run directly
if __name__ == "__main__":
    pages = extract_pages()
