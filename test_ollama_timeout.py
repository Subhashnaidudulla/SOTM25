#!/usr/bin/env python3
"""Test Ollama connection with custom timeout"""

import ollama
import time

def test_ollama_connection():
    """Test different timeout configurations"""

    print("Testing Ollama connection with different timeouts...\n")

    # Test 1: Default timeout (30 seconds)
    print("1. Testing with default timeout (30 seconds)...")
    try:
        start = time.time()
        client = ollama.Client()
        response = client.chat(
            model="mistral:7b",
            messages=[{"role": "user", "content": "Say hello in 5 words"}],
            options={"num_predict": 10}
        )
        elapsed = time.time() - start
        print(f"   ✓ Success in {elapsed:.2f} seconds")
        print(f"   Response: {response['message']['content'][:50]}...")
    except Exception as e:
        elapsed = time.time() - start
        print(f"   ✗ Failed after {elapsed:.2f} seconds: {e}")

    print()

    # Test 2: Extended timeout (120 seconds)
    print("2. Testing with extended timeout (120 seconds)...")
    try:
        start = time.time()
        client = ollama.Client(
            host='http://localhost:11434',
            timeout=120
        )
        response = client.chat(
            model="mistral:7b",
            messages=[{"role": "user", "content": "Say hello in 5 words"}],
            options={"num_predict": 10}
        )
        elapsed = time.time() - start
        print(f"   ✓ Success in {elapsed:.2f} seconds")
        print(f"   Response: {response['message']['content'][:50]}...")
    except Exception as e:
        elapsed = time.time() - start
        print(f"   ✗ Failed after {elapsed:.2f} seconds: {e}")

    print()

    # Test 3: Check available models
    print("3. Checking available models...")
    try:
        client = ollama.Client(timeout=60)
        models = client.list()
        print("   Available models:")
        for model in models.get('models', []):
            print(f"   - {model.get('name', 'unknown')}")
    except Exception as e:
        print(f"   ✗ Failed to list models: {e}")

    print()

    # Test 4: Test with smaller model if available
    print("4. Testing with simpler prompt...")
    try:
        start = time.time()
        client = ollama.Client(timeout=120)
        response = client.generate(
            model="mistral:7b",
            prompt="Hello",
            options={"num_predict": 5}
        )
        elapsed = time.time() - start
        print(f"   ✓ Success in {elapsed:.2f} seconds")
        print(f"   Response: {response['response'][:50]}...")
    except Exception as e:
        elapsed = time.time() - start
        print(f"   ✗ Failed after {elapsed:.2f} seconds: {e}")

if __name__ == "__main__":
    test_ollama_connection()