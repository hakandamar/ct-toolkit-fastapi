import os
import litellm
from pathlib import Path

# Explicitly set the same environment as the router
os.environ["OPENAI_BASE_URL"] = "http://172.20.10.9:1234/v1"
os.environ["OPENAI_API_KEY"] = "lm-studio"

EMBEDDING_MODEL = "openai/text-embedding-qwen3-embedding-0.6b"

def test_direct_embedding():
    print(f"\n[DEBUG] Attempting direct embedding call to: {os.environ['OPENAI_BASE_URL']}")
    print(f"[DEBUG] Model: {EMBEDDING_MODEL}")
    
    response = litellm.embedding(
        model=EMBEDDING_MODEL,
        input=["This is a test for CT-Toolkit identity continuity."]
    )
    
    embedding_vector = response['data'][0]['embedding']
    print(f"[SUCCESS] Received embedding vector of length: {len(embedding_vector)}")
    print(f"[DEBUG] First 5 dimensions: {embedding_vector[:5]}")
    
    assert len(embedding_vector) == 1024
