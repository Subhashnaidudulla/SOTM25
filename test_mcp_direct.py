#!/usr/bin/env python3
"""Test MCP server directly"""

import asyncio
import json

async def test_mcp():
    from osm_mcp_server import OSMServer

    server = OSMServer()

    # Test finding unclassified highways in Hyderabad
    # Hyderabad bbox approximately: [17.2, 78.3, 17.6, 78.6]
    print("Testing: Find unclassified highways in Hyderabad area...")

    result = await server.find_untagged(
        bbox=[17.2, 78.3, 17.6, 78.6],
        feature_type="highway"
    )

    print(f"\nResult:")
    print(json.dumps(result, indent=2))

    if "untagged_features" in result and result["untagged_features"]:
        print(f"\nFound {result['untagged_count']} unclassified highways")
        print("\nFirst few examples:")
        for i, feature in enumerate(result["untagged_features"][:3], 1):
            print(f"{i}. OSM ID: {feature.get('id')}")
            print(f"   Current tags: {feature.get('current_tags')}")
            print(f"   Missing tags: {feature.get('missing_tags')}")

if __name__ == "__main__":
    asyncio.run(test_mcp())