import re
from html import unescape
from urllib.parse import quote, urlparse

import requests

from backend.embeddings.embedding_model import EmbeddingModel
from backend.database.chroma_store import ChromaStore
from backend.llm.ollama_client import OllamaClient


class RAGService:

    def __init__(self):

        print("\nLoading RAG Components...\n")

        self.embedding_model = EmbeddingModel()
        self.vector_db = ChromaStore()
        self.llm = OllamaClient()

        print("\nRAG Ready.\n")

    def retrieve(self, question):
        """
        Retrieve the most relevant chunks from ChromaDB.
        """

        query_embedding = self.embedding_model.generate_embedding(
            question
        )

        results = self.vector_db.search(query_embedding)

        return results

    def build_context(self, results):
        """
        Build context for the LLM and prepare unique sources.
        """

        documents = results.get("documents", [[]])[0]
        metadata = results.get("metadatas", [[]])[0]

        context = ""

        sources = []
        seen_sources = set()

        for doc, meta in zip(documents, metadata):

            context += f"""
==================================================
Scheme   : {meta.get('scheme', 'Unknown')}
Document : {meta.get('filename', 'Unknown')}
Page     : {meta.get('page', 'Unknown')}
==================================================

{doc}

"""

            key = (
                meta.get("filename", ""),
                meta.get("page", "")
            )

            if key not in seen_sources:

                seen_sources.add(key)

                sources.append(
                    {
                        "scheme": meta.get("scheme", "Unknown"),
                        "file": meta.get("filename", "Unknown"),
                        "page": meta.get("page", "Unknown"),
                        "source_type": "pdf"
                    }
                )

        return context, sources

    def search_web(self, question, limit=3):
        """
        Search the web for supplementary answers when the local PDFs do not contain enough information.
        """

        try:
            query = quote(question)
            url = f"https://duckduckgo.com/html/?q={query}"
            response = requests.get(
                url,
                headers={"User-Agent": "Mozilla/5.0"},
                timeout=15
            )

            if response.status_code != 200:
                return []

            html = response.text
            matches = re.findall(
                r'<a[^>]+class="[^"]*result__a[^"]*"[^>]+href="(.*?)"[^>]*>(.*?)</a>',
                html,
                flags=re.IGNORECASE | re.DOTALL
            )

            results = []
            seen = set()

            for href, title in matches:
                clean_title = unescape(re.sub(r'<.*?>', '', title)).strip()
                raw_href = href.strip()

                if not clean_title or not raw_href or raw_href.startswith("javascript"):
                    continue

                if raw_href.startswith("//"):
                    final_url = f"https:{raw_href}"
                elif raw_href.startswith("http"):
                    final_url = raw_href
                else:
                    final_url = raw_href

                parsed = urlparse(final_url)
                if not parsed.scheme or not parsed.netloc:
                    continue

                if final_url in seen:
                    continue

                seen.add(final_url)
                results.append(
                    {
                        "title": clean_title or "External source",
                        "link": final_url,
                        "source_type": "web"
                    }
                )

                if len(results) >= limit:
                    break

            return results

        except Exception as exc:
            print(f"Web search failed: {exc}")
            return []

    def ask(self, question):
        """
        Complete RAG pipeline with PDF-first retrieval and external fallback when needed.
        """

        results = self.retrieve(question)

        local_documents = results.get("documents", [[]])[0]

        if local_documents:
            context, sources = self.build_context(results)

            answer = self.llm.generate(
                context=context,
                question=question
            )

            if "couldn't find" in answer.lower() or "not present in the context" in answer.lower():
                external_links = self.search_web(question)
                if external_links:
                    return {
                        "question": question,
                        "answer": (
                            "I could not confirm this from the uploaded PDFs alone. "
                            "I checked trusted external sources and included the most relevant links below."
                        ),
                        "sources": sources,
                        "mode": "web",
                        "external_links": external_links
                    }

            return {
                "question": question,
                "answer": answer,
                "sources": sources,
                "mode": "pdf",
                "external_links": []
            }

        external_links = self.search_web(question)

        if external_links:
            return {
                "question": question,
                "answer": (
                    "I could not find a strong match in the uploaded PDFs. "
                    "I searched external sources and included the most relevant links below."
                ),
                "sources": [],
                "mode": "web",
                "external_links": external_links
            }

        return {
            "question": question,
            "answer": "I couldn't find this information in the uploaded government documents or in the web sources I checked.",
            "sources": [],
            "mode": "none",
            "external_links": []
        }


if __name__ == "__main__":

    rag = RAGService()

    print("=" * 70)
    print("Government Scheme Assistant")
    print("=" * 70)

    while True:

        print()

        question = input("Ask (type exit to quit): ").strip()

        if question.lower() == "exit":
            break

        if not question:
            continue

        response = rag.ask(question)

        print()
        print("=" * 70)
        print("ANSWER")
        print("=" * 70)

        print(response["answer"])

        print()
        print("=" * 70)
        print("SOURCES")
        print("=" * 70)

        if not response["sources"]:

            print("No sources found.")

        else:

            for source in response["sources"]:

                print(
                    f"{source['scheme']} | "
                    f"{source['file']} | "
                    f"Page {source['page']}"
                )