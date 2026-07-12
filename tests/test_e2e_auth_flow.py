"""
Simulated E2E test using TestClient to exercise: register -> login -> create chat -> rename -> regenerate -> copy -> delete
"""
import os, sys
sys.path.insert(0, os.path.abspath('.'))
import types, sys

# Inject lightweight fake RAGService to avoid chromadb/ollama dependency during tests
fake_module = types.ModuleType('backend.services.rag_service')

class RAGService:
    def ask(self, question):
        return {'question': question, 'answer': 'E2E fake answer', 'sources': []}

fake_module.RAGService = RAGService

sys.modules['backend.services.rag_service'] = fake_module

from fastapi.testclient import TestClient
from backend.app import app

client = TestClient(app)

# Helper

def register_and_login(email='e2e@example.com', password='password123'):
    r = client.post('/register', json={'name':'e2e','email':email,'password':password})
    assert r.status_code == 200
    r = client.post('/login', json={'email':email,'password':password})
    assert r.status_code == 200
    token = r.json().get('access_token')
    assert token
    return {'Authorization': f'Bearer {token}'}


def run():
    headers = register_and_login()

    # create chat
    r = client.post('/history', headers=headers, json={'title':'E2E Chat','messages':[{'role':'user','content':'Hello E2E'}]})
    assert r.status_code == 200
    chat = r.json()
    chat_id = chat['id']
    print('created', chat_id)

    # rename
    r = client.put(f'/history/{chat_id}', headers=headers, json={'title':'Renamed E2E'})
    assert r.status_code == 200
    print('renamed')

    # regenerate (call /chat and persist)
    # get last user message
    r = client.get(f'/history/{chat_id}', headers=headers)
    msgs = r.json()['messages']
    last_user = [m for m in msgs if m['role']=='user'][-1]['content']
    r = client.post('/chat', json={'question': last_user}, headers=headers)
    assert r.status_code == 200
    answer = r.json().get('answer')
    # append to history
    r = client.post('/history', headers=headers, json={'chat_id': chat_id, 'messages':[{'role':'assistant','content':answer}]})
    assert r.status_code == 200
    print('regenerated')

    # copy last assistant
    r = client.get(f'/history/{chat_id}', headers=headers)
    msgs = r.json()['messages']
    last_assist = [m for m in msgs if m['role']=='assistant'][-1]['content']
    print('copied text length', len(last_assist))

    # delete
    r = client.delete(f'/history/{chat_id}', headers=headers)
    assert r.status_code == 200
    print('deleted')

if __name__ == '__main__':
    run()
    print('E2E simulated flow passed')
