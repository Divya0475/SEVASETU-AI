import requests

from backend.config import (
    OLLAMA_BASE_URL,
    OLLAMA_MODEL
)


class OllamaClient:

    def __init__(self):

        self.base_url = OLLAMA_BASE_URL
        self.model = OLLAMA_MODEL
        self.generate_url = f"{self.base_url}/api/generate"

    def generate(self, context: str, question: str):

        # Debug
        print("=" * 60)
        print("Question:", question)
        print("Context Length:", len(context))
        print("=" * 60)

        prompt = f"""
You are SevaSetu AI, a professional government schemes assistant.

Answer the user's question using the context below. Keep the answer concise, clear, and practical.
If the answer is not present in the context, reply exactly:

I couldn't find this information in the provided government documents.

Context:

{context}

Question:

{question}

Answer:
"""

        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0,
                "num_predict": 200
            }
        }

        try:

            response = requests.post(
                self.generate_url,
                json=payload,
                timeout=300
            )

            if response.status_code != 200:

                print("\nOLLAMA ERROR")
                print(response.text)

                response.raise_for_status()

            return response.json()["response"].strip()

        except Exception as e:

            return f"Unexpected Error: {e}"


if __name__ == "__main__":

    context = """
PM-KISAN provides income support to landholding farmer families.

Eligible farmer families receive ₹6000 per year.

The money is transferred through DBT.
"""

    question = "Who is eligible for PM Kisan?"

    client = OllamaClient()

    print(client.generate(context, question))