#!/usr/bin/env python3
"""
Quick test to verify Ollama and Mistral are working
"""

import ollama
import json

def test_ollama_connection():
    """Test basic Ollama connection"""
    print("Testing Ollama connection...")
    try:
        models = ollama.list()
        print(f"✅ Ollama connected! Found {len(models['models'])} models:")
        for model in models['models']:
            size_mb = model.get('size', 0) // 1024 // 1024
            name = model.get('name', 'unknown')
            print(f"  - {name} ({size_mb} MB)")
        return True
    except Exception as e:
        print(f"❌ Ollama connection failed: {e}")
        print("Make sure Ollama is running: ollama serve")
        return False

def test_mistral_osm():
    """Test Mistral with OSM-specific query"""
    print("\nTesting Mistral with OSM analysis...")

    test_feature = {
        "type": "Feature",
        "properties": {
            "highway": "unclassified",
            "lanes": "2",
            "maxspeed": "50"
        }
    }

    prompt = f"""Analyze this OpenStreetMap highway feature and suggest if it needs reclassification:

Feature: {json.dumps(test_feature['properties'], indent=2)}

Consider the lanes count and speed limit. Provide a brief suggestion."""

    try:
        response = ollama.chat(
            model='mistral:7b',
            messages=[
                {
                    'role': 'system',
                    'content': 'You are an OpenStreetMap expert. Be concise.'
                },
                {
                    'role': 'user',
                    'content': prompt
                }
            ],
            options={
                'temperature': 0.7,
                'num_predict': 200
            }
        )

        print("✅ Mistral response:")
        print("-" * 40)
        print(response['message']['content'])
        print("-" * 40)
        return True

    except Exception as e:
        print(f"❌ Mistral test failed: {e}")
        return False

def test_performance():
    """Test response speed"""
    print("\nTesting performance...")
    import time

    start = time.time()
    response = ollama.chat(
        model='mistral:7b',
        messages=[{'role': 'user', 'content': 'List 3 OSM highway types'}],
        options={'num_predict': 50}
    )
    elapsed = time.time() - start

    tokens = len(response['message']['content'].split())
    print(f"✅ Response time: {elapsed:.2f}s")
    print(f"✅ Approximate tokens/sec: {tokens/elapsed:.1f}")

    return True

if __name__ == "__main__":
    print("=" * 50)
    print("Ollama + Mistral Test for OSM MCP Server")
    print("=" * 50)

    if test_ollama_connection():
        test_mistral_osm()
        test_performance()

        print("\n" + "=" * 50)
        print("✅ Ready for workshop!")
        print("The MCP server can now use Mistral for OSM analysis")
    else:
        print("\n⚠️  Please start Ollama first:")
        print("  ollama serve")
        print("  ollama pull mistral")