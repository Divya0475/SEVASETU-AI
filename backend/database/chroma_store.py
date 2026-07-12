import chromadb

from backend.config import (
    CHROMA_DB_PATH,
    TOP_K_RESULTS
)


class ChromaStore:

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path=CHROMA_DB_PATH
        )

        self.collection = self.client.get_or_create_collection(
            name="government_schemes"
        )

    def add_documents(self, embedded_chunks):

        print("\nAdding embeddings to ChromaDB...\n")

        ids = []
        embeddings = []
        documents = []
        metadatas = []

        for chunk in embedded_chunks:

            ids.append(str(chunk["chunk_id"]))

            embeddings.append(
                chunk["embedding"].tolist()
            )

            documents.append(
                chunk["content"]
            )

            metadatas.append(
                {
                    "scheme": chunk["scheme"],
                    "filename": chunk["filename"],
                    "page": chunk["page"],
                    "chunk_number": chunk["chunk_number"]
                }
            )

        self.collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas
        )

        print(f"Stored {len(ids)} chunks successfully.")

    def search(self, query_embedding):

        results = self.collection.query(
            query_embeddings=[
                query_embedding.tolist()
            ],
            n_results=TOP_K_RESULTS
        )

        return results


if __name__ == "__main__":

    from backend.loaders.pdf_loader import PDFLoader
    from backend.processing.text_chunker import TextChunker
    from backend.embeddings.embedding_model import EmbeddingModel

    print("=" * 60)
    print("Loading PDFs")
    print("=" * 60)

    loader = PDFLoader()
    docs = loader.load_documents()

    print("=" * 60)
    print("Chunking")
    print("=" * 60)

    chunker = TextChunker()
    chunks = chunker.create_chunks(docs)

    print("=" * 60)
    print("Generating Embeddings")
    print("=" * 60)

    model = EmbeddingModel()
    embedded_chunks = model.generate_embeddings(chunks)

    print("=" * 60)
    print("Saving to ChromaDB")
    print("=" * 60)

    chroma = ChromaStore()

    chroma.add_documents(embedded_chunks)

    print("\n")

    print("=" * 60)
    print("Testing Semantic Search")
    print("=" * 60)

    question = "Who is eligible for PM Kisan?"

    query_embedding = model.generate_embedding(question)

    results = chroma.search(query_embedding)

    print("\nQuestion:")
    print(question)

    print("\nTop Results\n")

    for i, doc in enumerate(results["documents"][0], start=1):

        metadata = results["metadatas"][0][i - 1]

        print("-" * 60)

        print(f"Result {i}")

        print(f"Scheme : {metadata['scheme']}")

        print(f"File   : {metadata['filename']}")

        print(f"Page   : {metadata['page']}")

        print()

        print(doc[:500])

        print()