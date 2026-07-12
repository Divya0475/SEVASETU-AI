import os
from pypdf import PdfReader

# Get backend directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Path to knowledge base
KNOWLEDGE_BASE = os.path.join(BASE_DIR, "..", "knowledge_base")


def load_pdfs():
    """
    Read every PDF from the knowledge_base folder
    (including PDFs inside subfolders).
    """

    documents = []

    # Walk through every folder recursively
    for root, dirs, files in os.walk(KNOWLEDGE_BASE):

        for file in files:

            if file.lower().endswith(".pdf"):

                pdf_path = os.path.join(root, file)

                print(f"Reading: {pdf_path}")

                try:
                    reader = PdfReader(pdf_path)

                    text = ""

                    for page in reader.pages:
                        page_text = page.extract_text()

                        if page_text:
                            text += page_text + "\n"

                    documents.append({
                        "filename": file,
                        "filepath": pdf_path,
                        "content": text
                    })

                except Exception as e:
                    print(f"Error reading {file}: {e}")

    return documents


if __name__ == "__main__":

    docs = load_pdfs()

    print(f"\nTotal PDFs Loaded: {len(docs)}\n")

    for doc in docs:

        print("=" * 70)
        print(doc["filename"])
        print("-" * 70)

        print(doc["content"][:500])
        print()