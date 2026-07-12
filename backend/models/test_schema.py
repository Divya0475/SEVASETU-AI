from backend.models.schemas import (
    ChatRequest,
    ChatResponse,
    Source
)

print("=" * 60)
print("Testing Schemas")
print("=" * 60)

# Create request
request = ChatRequest(
    question="Who is eligible for PM Kisan?"
)

print("\nRequest Model")
print(request)

# Create response
response = ChatResponse(
    question=request.question,
    answer="Eligible landholding farmer families having cultivable land.",
    sources=[
        Source(
            scheme="pm_kisan",
            file="RevisedPM-KISANOperationalGuidelines(English).pdf",
            page=2
        )
    ]
)

print("\nResponse Model")
print(response)

print("\nJSON Output")
print(response.model_dump_json(indent=4))

print("\n")
print("=" * 60)
print("Schema Test Passed Successfully!")
print("=" * 60)