from sentence_transformers import SentenceTransformer

from backend.config import EMBEDDING_MODEL


class EmbeddingModel:

    def __init__(self):

        print(f"Loading embedding model: {EMBEDDING_MODEL}")

        self.model = SentenceTransformer(
    EMBEDDING_MODEL,
    local_files_only=True
)
        print("Embedding model loaded successfully.\n")

    def generate_embedding(self, text):
        """
        Generate embedding for a single text.
        """

        return self.model.encode(
            text,
            convert_to_numpy=True
        )

    def generate_embeddings(self, chunks):
        """
        Generate embeddings for every chunk.

        Parameters
        ----------
        chunks : list

        Returns
        -------
        list
        """

        embedded_chunks = []

        total = len(chunks)

        for index, chunk in enumerate(chunks, start=1):

            print(f"Embedding {index}/{total}")

            embedding = self.generate_embedding(
                chunk["content"]
            )

            embedded_chunks.append(
                {
                    "chunk_id": chunk["chunk_id"],
                    "scheme": chunk["scheme"],
                    "filename": chunk["filename"],
                    "filepath": chunk["filepath"],
                    "page": chunk["page"],
                    "chunk_number": chunk["chunk_number"],
                    "content": chunk["content"],
                    "embedding": embedding
                }
            )

        return embedded_chunks


if __name__ == "__main__":

    from backend.loaders.pdf_loader import PDFLoader
    from backend.processing.text_chunker import TextChunker

    print("=" * 60)
    print("Loading PDFs...")
    print("=" * 60)

    loader = PDFLoader()
    documents = loader.load_documents()

    print("=" * 60)
    print("Chunking Documents...")
    print("=" * 60)

    chunker = TextChunker()
    chunks = chunker.create_chunks(documents)

    print("=" * 60)
    print("Generating Embeddings...")
    print("=" * 60)

    embedding_model = EmbeddingModel()

    embedded_chunks = embedding_model.generate_embeddings(chunks)

    print("\n")
    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)

    print(f"Documents : {len(documents)}")
    print(f"Chunks    : {len(chunks)}")
    print(f"Embeddings: {len(embedded_chunks)}")

    print("\nSample Embedding\n")

    print("Chunk ID :", embedded_chunks[0]["chunk_id"])

    print("Vector Length :", len(embedded_chunks[0]["embedding"]))

    print()

    print(embedded_chunks[0]["embedding"][:10])