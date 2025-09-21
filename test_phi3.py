#!/usr/bin/env python3
"""Test phi3:mini model loading time"""

import ollama
import time

print("Testing phi3:mini loading time...")

client = ollama.Client(timeout=30)  # Using Cline's 30 second timeout

try:
    start = time.time()
    response = client.generate(
        model="phi3:mini",
        prompt="Say hello",
        options={"num_predict": 10}
    )
    elapsed = time.time() - start

    print(f"✓ Success! Model loaded and responded in {elapsed:.2f} seconds")
    print(f"Response: {response['response'][:100]}")

except Exception as e:
    elapsed = time.time() - start
    print(f"✗ Failed after {elapsed:.2f} seconds: {e}")