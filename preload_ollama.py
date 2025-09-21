#!/usr/bin/env python3
"""Pre-load and keep Ollama models warm to avoid timeout issues"""

import ollama
import time
import threading

def keep_model_warm(model_name="mistral:7b", interval=60):
    """Keep a model loaded in memory by periodically making requests"""
    client = ollama.Client(timeout=300)

    print(f"Pre-loading {model_name}...")

    # Initial load with a longer timeout
    try:
        response = client.generate(
            model=model_name,
            prompt="Hello",
            options={"num_predict": 1}
        )
        print(f"✓ Model {model_name} loaded successfully")
    except Exception as e:
        print(f"✗ Failed to load {model_name}: {e}")
        return

    # Keep it warm
    while True:
        time.sleep(interval)
        try:
            client.generate(
                model=model_name,
                prompt=".",
                options={"num_predict": 1}
            )
            print(f"[{time.strftime('%H:%M:%S')}] Model {model_name} kept warm")
        except Exception as e:
            print(f"[{time.strftime('%H:%M:%S')}] Warning: {e}")

if __name__ == "__main__":
    print("Starting Ollama model warmer...")
    print("This will keep the model loaded in memory to prevent timeouts")
    print("Press Ctrl+C to stop\n")

    # Start warming in a separate thread for each model
    models = ["phi3:mini", "mistral:7b"]  # Add more models if needed

    threads = []
    for model in models:
        thread = threading.Thread(target=keep_model_warm, args=(model,), daemon=True)
        thread.start()
        threads.append(thread)

    try:
        # Keep main thread alive
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopping model warmer...")