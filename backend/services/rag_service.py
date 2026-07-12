from backend.embeddings.embedding_model import EmbeddingModel
from backend.database.chroma_store import ChromaStore
from backend.llm.ollama_client import OllamaClient


class RAGService:

    def __init__(self):

        print("\nLoading RAG Components...\n")

        self.embedding_model = EmbeddingModel()
        self.vector_db = ChromaStore()
        self.llm = OllamaClient()

        # Official Government Scheme Websites
        self.official_websites = {
            "pm kisan": {
                "title": "PM-KISAN Official Website",
                "link": "https://pmkisan.gov.in/"
            },
            "pradhan mantri kisan": {
                "title": "PM-KISAN Official Website",
                "link": "https://pmkisan.gov.in/"
            },
            "ayushman bharat": {
                "title": "Ayushman Bharat Official Website",
                "link": "https://beneficiary.nha.gov.in/"
            },
            "pm vishwakarma": {
                "title": "PM Vishwakarma Official Website",
                "link": "https://pmvishwakarma.gov.in/"
            },
            "vishwakarma": {
                "title": "PM Vishwakarma Official Website",
                "link": "https://pmvishwakarma.gov.in/"
            },
            "pm awas": {
                "title": "PM Awas Yojana Official Website",
                "link": "https://pmaymis.gov.in/"
            },
            "awas yojana": {
                "title": "PM Awas Yojana Official Website",
                "link": "https://pmaymis.gov.in/"
            },
            "startup india": {
                "title": "Startup India Official Website",
                "link": "https://www.startupindia.gov.in/"
            },
            "digital india": {
                "title": "Digital India Official Website",
                "link": "https://www.digitalindia.gov.in/"
            },
            "skill india": {
                "title": "Skill India Official Website",
                "link": "https://www.skillindia.gov.in/"
            },
            "pm mudra": {
                "title": "MUDRA Official Website",
                "link": "https://www.mudra.org.in/"
            },
            "mudra": {
                "title": "MUDRA Official Website",
                "link": "https://www.mudra.org.in/"
            }
        }

        print("\nRAG Ready.\n")


    # ==========================================================
    # DOMAIN VALIDATION
    # ==========================================================

    def is_government_question(self, question):
        """
        Check whether the question belongs to the
        Government Scheme domain.
        """

        keywords = [
            "scheme",
            "government",
            "yojana",
            "pm kisan",
            "kisan",
            "farmer",
            "agriculture",
            "scholarship",
            "student scheme",
            "education scheme",
            "loan scheme",
            "mudra",
            "subsidy",
            "ayushman",
            "beneficiary",
            "eligibility",
            "eligible",
            "apply",
            "application",
            "documents required",
            "housing scheme",
            "awas",
            "vishwakarma",
            "startup india",
            "skill india",
            "digital india",
            "pension",
            "ration",
            "welfare",
            "benefits",
            "government program",
            "government programme"
        ]

        question = question.lower().strip()

        return any(
            keyword in question
            for keyword in keywords
        )


    # ==========================================================
    # RETRIEVE DOCUMENTS
    # ==========================================================

    def retrieve(self, question):
        """
        Retrieve relevant document chunks from ChromaDB.
        """

        query_embedding = (
            self.embedding_model.generate_embedding(
                question
            )
        )

        results = self.vector_db.search(
            query_embedding
        )

        return results


    # ==========================================================
    # BUILD CONTEXT
    # ==========================================================

    def build_context(self, results):
        """
        Build LLM context and prepare unique PDF sources.
        """

        documents = results.get(
            "documents",
            [[]]
        )[0]

        metadata = results.get(
            "metadatas",
            [[]]
        )[0]

        context = ""

        sources = []

        seen_sources = set()

        for doc, meta in zip(
            documents,
            metadata
        ):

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
                        "scheme": meta.get(
                            "scheme",
                            "Unknown"
                        ),
                        "file": meta.get(
                            "filename",
                            "Unknown"
                        ),
                        "page": meta.get(
                            "page",
                            None
                        ),
                        "source_type": "pdf",
                        "title": None,
                        "link": None
                    }
                )

        return context, sources


    # ==========================================================
    # GET OFFICIAL WEBSITE
    # ==========================================================

    def get_official_website(
        self,
        question,
        sources
    ):
        """
        Find the official Government Scheme website
        using the question and retrieved source metadata.
        """

        searchable_text = question.lower()

        for source in sources:

            searchable_text += " "

            searchable_text += str(
                source.get(
                    "scheme",
                    ""
                )
            ).lower()

            searchable_text += " "

            searchable_text += str(
                source.get(
                    "file",
                    ""
                )
            ).lower()

        for scheme_name, website_data in (
            self.official_websites.items()
        ):

            if scheme_name in searchable_text:

                return {
                    "scheme": None,
                    "file": None,
                    "page": None,
                    "source_type": "web",
                    "title": website_data["title"],
                    "link": website_data["link"]
                }

        return None


    # ==========================================================
    # OUTSIDE DOMAIN RESPONSE
    # ==========================================================

    def outside_scope_response(
        self,
        question
    ):
        """
        Response for irrelevant questions.
        """

        return {
            "question": question,
            "answer": (
                "I can only assist with Government Schemes "
                "and welfare programs. Please ask a question "
                "related to scheme eligibility, benefits, "
                "required documents, or application procedures."
            ),
            "sources": [],
            "mode": "restricted",
            "external_links": []
        }


    # ==========================================================
    # NOT FOUND RESPONSE
    # ==========================================================

    def not_found_response(
        self,
        question
    ):
        """
        Response when no scheme documents are available.
        """

        return {
            "question": question,
            "answer": (
                "I couldn't find this information in the "
                "uploaded Government Scheme documents."
            ),
            "sources": [],
            "mode": "none",
            "external_links": []
        }


    # ==========================================================
    # MAIN RAG PIPELINE
    # ==========================================================

    def ask(self, question):
        """
        Complete SevaSetu AI RAG pipeline.
        """

        # ------------------------------------------------------
        # STEP 1 - Validate Question
        # ------------------------------------------------------

        if not question or not question.strip():

            return self.not_found_response(
                question
            )


        # ------------------------------------------------------
        # STEP 2 - Domain Validation
        # ------------------------------------------------------

        if not self.is_government_question(
            question
        ):

            return self.outside_scope_response(
                question
            )


        # ------------------------------------------------------
        # STEP 3 - Retrieve Documents
        # ------------------------------------------------------

        results = self.retrieve(
            question
        )

        documents = results.get(
            "documents",
            [[]]
        )[0]

        if not documents:

            return self.not_found_response(
                question
            )


        # ------------------------------------------------------
        # STEP 4 - Build Context
        # ------------------------------------------------------

        context, sources = (
            self.build_context(
                results
            )
        )


        # ------------------------------------------------------
        # STEP 5 - Generate Answer
        # ------------------------------------------------------

        try:

            answer = self.llm.generate(
                context=context,
                question=question
            )

        except Exception as exc:

            print(
                f"LLM generation failed: {exc}"
            )

            return self.not_found_response(
                question
            )


        if not answer:

            return self.not_found_response(
                question
            )


        # ------------------------------------------------------
        # STEP 6 - Official Government Website
        # ------------------------------------------------------

        official_link = (
            self.get_official_website(
                question,
                sources
            )
        )

        external_links = []

        if official_link:

            external_links.append(
                official_link
            )


        # ------------------------------------------------------
        # STEP 7 - Final Response
        # ------------------------------------------------------

        return {
            "question": question,
            "answer": answer,
            "sources": sources,
            "mode": "pdf",
            "external_links": external_links
        }


# ==========================================================
# TERMINAL TEST
# ==========================================================

if __name__ == "__main__":

    rag = RAGService()

    print("=" * 70)

    print(
        "SevaSetu AI - Government Scheme Assistant"
    )

    print("=" * 70)

    while True:

        print()

        question = input(
            "Ask (type exit to quit): "
        ).strip()

        if question.lower() == "exit":

            break

        if not question:

            continue

        response = rag.ask(
            question
        )

        print()

        print("=" * 70)
        print("ANSWER")
        print("=" * 70)

        print(
            response["answer"]
        )

        print()

        print("=" * 70)
        print("PDF SOURCES")
        print("=" * 70)

        if not response["sources"]:

            print(
                "No PDF sources found."
            )

        else:

            for source in response["sources"]:

                print(
                    f"{source.get('scheme')} | "
                    f"{source.get('file')} | "
                    f"Page {source.get('page')}"
                )

        print()

        print("=" * 70)
        print("OFFICIAL LINKS")
        print("=" * 70)

        external_links = response.get(
            "external_links",
            []
        )

        if not external_links:

            print(
                "No official links found."
            )

        else:

            for link in external_links:

                print(
                    f"{link.get('title')} : "
                    f"{link.get('link')}"
                )