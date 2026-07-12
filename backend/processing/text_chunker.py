from langchain_text_splitters import RecursiveCharacterTextSplitter

from backend.config import CHUNK_SIZE, CHUNK_OVERLAP


class TextChunker:

    def __init__(self):

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP,
            separators=[
                "\n\n",
                "\n",
                ". ",
                " ",
                ""
            ]
        )

    def create_chunks(self, documents):

        """
        Parameters
        ----------
        documents : list

        Expected format

        [
            {
                "scheme": "...",
                "filename": "...",
                "filepath": "...",
                "page": 1,
                "content": "..."
            }
        ]
        """

        chunks = []

        chunk_id = 1

        for document in documents:

            text = document["content"]

            split_text = self.splitter.split_text(text)

            for index, chunk in enumerate(split_text):

                chunks.append(
                    {
                        "chunk_id": chunk_id,
                        "scheme": document["scheme"],
                        "filename": document["filename"],
                        "filepath": document["filepath"],
                        "page": document["page"],
                        "chunk_number": index + 1,
                        "content": chunk
                    }
                )

                chunk_id += 1

        return chunks


if __name__ == "__main__":

    from backend.loaders.pdf_loader import PDFLoader

    loader = PDFLoader()

    documents = loader.load_documents()

    chunker = TextChunker()

    chunks = chunker.create_chunks(documents)

    print("=" * 70)

    print("CHUNK SUMMARY")

    print("=" * 70)

    print(f"Pages Loaded : {len(documents)}")

    print(f"Chunks Created : {len(chunks)}")

    print()

    print("Sample Chunk")

    print("-" * 70)

    sample = chunks[0]

    print("Chunk ID :", sample["chunk_id"])

    print("Scheme :", sample["scheme"])

    print("File :", sample["filename"])

    print("Page :", sample["page"])

    print("Chunk :", sample["chunk_number"])

    print()

    print(sample["content"])