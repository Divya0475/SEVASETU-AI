import os
from pypdf import PdfReader

from backend.config import KNOWLEDGE_BASE_PATH


class PDFLoader:

    def __init__(self):

        self.supported_extension = ".pdf"

    def load_documents(self):

        documents = []

        # Search every folder recursively
        for root, dirs, files in os.walk(KNOWLEDGE_BASE_PATH):

            for file in files:

                if not file.lower().endswith(self.supported_extension):
                    continue

                pdf_path = os.path.join(root, file)

                scheme_name = os.path.basename(root)

                print(f"Reading: {pdf_path}")

                try:

                    reader = PdfReader(pdf_path)

                    for page_number, page in enumerate(reader.pages, start=1):

                        page_text = page.extract_text()

                        if not page_text:
                            continue

                        documents.append(
                            {
                                "scheme": scheme_name,
                                "filename": file,
                                "filepath": pdf_path,
                                "page": page_number,
                                "content": page_text.strip()
                            }
                        )

                except Exception as e:

                    print(f"Failed to read {file}")

                    print(e)

        return documents


if __name__ == "__main__":

    loader = PDFLoader()

    docs = loader.load_documents()

    print()

    print("=" * 70)

    print("DOCUMENT SUMMARY")

    print("=" * 70)

    print(f"Total Pages Loaded : {len(docs)}")

    print()

    if docs:

        print("Sample Document")

        print("-" * 70)

        print("Scheme :", docs[0]["scheme"])

        print("File :", docs[0]["filename"])

        print("Page :", docs[0]["page"])

        print()

        print(docs[0]["content"][:700])