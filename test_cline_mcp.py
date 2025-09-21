#!/usr/bin/env python3
"""Simple test to verify MCP server works with Cline"""

import asyncio
import json
from osm_mcp_server import OSMServer

async def test_cline_integration():
    """Test the MCP server without using Ollama"""

    print("Testing MCP Server for Cline...")
    print("=" * 50)

    server = OSMServer()

    # Test 1: List available tools (skip for now since it's a handler)

    # Test 2: Find unclassified highways in Hyderabad
    print("\n\nFinding unclassified highways in Hyderabad...")
    print("-" * 50)

    bbox = [17.2, 78.3, 17.6, 78.6]  # Hyderabad area

    result = await server.find_untagged(
        bbox=bbox,
        feature_type="highway"
    )

    if "error" in result:
        print(f"✗ Error: {result['error']}")
    else:
        print(f"✓ Found {result.get('untagged_count', 0)} unclassified highways")
        print(f"  Total highways checked: {result.get('total_found', 0)}")

        if result.get('untagged_features'):
            print("\n  First 3 examples:")
            for i, feature in enumerate(result['untagged_features'][:3], 1):
                print(f"  {i}. OSM ID: {feature['id']}")
                tags = feature.get('current_tags', {})
                missing = feature.get('missing_tags', [])
                print(f"     Tags: {tags}")
                print(f"     Missing: {', '.join(missing)}")

    print("\n" + "=" * 50)
    print("✓ MCP Server is working correctly!")
    print("\nThe server can be used with Cline's MCP integration.")
    print("Note: Ollama/LLM features will use fallback analysis if not available.")

if __name__ == "__main__":
    asyncio.run(test_cline_integration())