import sys

# Provide a lightweight fake RAGService to avoid heavy imports (chromadb, ollama)
import types

fake_module = types.ModuleType('backend.services.rag_service')

class RAGService:
    def ask(self, question):
        return {
            'question': question,
            'answer': 'This is a fake answer for testing.',
            'sources': []
        }

fake_module.RAGService = RAGService

sys.modules['backend.services.rag_service'] = fake_module

from fastapi.testclient import TestClient
from backend.app import app

client = TestClient(app)

print('GET /health')
resp = client.get('/health')
print(resp.status_code)
print(resp.json())

print('\nPOST /chat')
resp = client.post('/chat', json={'question': 'Who is eligible for PM Kisan?'})
print(resp.status_code)
try:
    print(resp.json())
except Exception as e:
    print('Invalid JSON:', e)

print('\nGET /history (unauthenticated)')
resp = client.get('/history')
print(resp.status_code)
try:
    print(resp.json())
except Exception as e:
    print('No JSON:', e)

print('\nREGISTER new user')
resp = client.post('/register', json={'name': 'tester', 'email': 'tester@example.com', 'password': 'password123'})
print(resp.status_code)
print(resp.json())

print('\nLOGIN')
resp = client.post('/login', json={'email': 'tester@example.com', 'password': 'password123'})
print(resp.status_code)
data = resp.json()
print(data)

token = data.get('access_token')

headers = {'Authorization': f'Bearer {token}'}

print('\nGET /history (authenticated)')
resp = client.get('/history', headers=headers)
print(resp.status_code)
print(resp.json())

print('\nCREATE chat via /history POST')
resp = client.post('/history', headers=headers, json={'title': 'Test Chat', 'messages': [{'role':'user','content':'Hello'}]})
print(resp.status_code)
print(resp.json())

print('\nGET /history (after create)')
resp = client.get('/history', headers=headers)
print(resp.status_code)
print(resp.json())
