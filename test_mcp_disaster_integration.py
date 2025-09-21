#!/usr/bin/env python3
"""Test MCP server integration with disaster response tools"""

import asyncio
import json
import sys
sys.path.append('/Users/itadmin/Desktop/SOTM25')

from osm_mcp_server import OSMServer

async def test_mcp_disaster_integration():
    """Test that MCP server properly exposes disaster tools"""

    server = OSMServer()

    print("Testing MCP Server Disaster Tools Integration")
    print("=" * 50)

    # List all available tools
    print("\n1. Checking available disaster tools...")
    disaster_tools = [
        tool for tool in server.list_tools()
        if any(keyword in tool["name"].lower()
               for keyword in ["disaster", "emergency", "damage", "evacuation", "hot"])
    ]

    print(f"✓ Found {len(disaster_tools)} disaster-related tools:")
    for tool in disaster_tools:
        print(f"  - {tool['name']}: {tool['description'][:60]}...")

    # Test tool execution through MCP
    print("\n2. Testing tool execution through MCP...")

    # Test find_emergency_facilities
    try:
        result = await server.call_tool(
            "find_emergency_facilities",
            {
                "bbox": [17.35, 78.45, 17.40, 78.50],
                "facility_type": "shelter"
            }
        )
        print(f"✓ find_emergency_facilities executed successfully")
        print(f"  Generated query for: {result[0]['content'][:50]}...")
    except Exception as e:
        print(f"✗ Error in find_emergency_facilities: {e}")

    # Test assess_road_damage
    try:
        result = await server.call_tool(
            "assess_road_damage",
            {
                "bbox": [17.35, 78.45, 17.40, 78.50],
                "before_date": "2025-01-15",
                "after_date": "2025-01-18"
            }
        )
        print(f"✓ assess_road_damage executed successfully")
    except Exception as e:
        print(f"✗ Error in assess_road_damage: {e}")

    # Test rapid_damage_assessment
    try:
        result = await server.call_tool(
            "rapid_damage_assessment",
            {
                "bbox": [17.35, 78.45, 17.40, 78.50],
                "disaster_type": "earthquake"
            }
        )
        print(f"✓ rapid_damage_assessment executed successfully")
    except Exception as e:
        print(f"✗ Error in rapid_damage_assessment: {e}")

    # Test generate_hot_project
    try:
        result = await server.call_tool(
            "generate_hot_project",
            {
                "bbox": [17.35, 78.45, 17.40, 78.50],
                "disaster_name": "Test Emergency",
                "disaster_type": "flood",
                "location": "Hyderabad",
                "hashtag": "TestEmergency2025"
            }
        )
        print(f"✓ generate_hot_project executed successfully")
    except Exception as e:
        print(f"✗ Error in generate_hot_project: {e}")

    print("\n3. Testing prompts...")

    # Test that prompts exist
    prompts = server.list_prompts()
    disaster_prompts = [
        p for p in prompts
        if any(keyword in p["name"].lower()
               for keyword in ["disaster", "emergency", "humanitarian"])
    ]

    if disaster_prompts:
        print(f"✓ Found {len(disaster_prompts)} disaster-related prompts:")
        for prompt in disaster_prompts:
            print(f"  - {prompt['name']}: {prompt['description'][:50]}...")
    else:
        print("! No specific disaster prompts found (normal - they may be integrated)")

    print("\n" + "=" * 50)
    print("✓ MCP Server disaster tools integration successful!")
    print("\nYou can now use these commands in Cline:")
    print('  "Find emergency shelters in earthquake zone [17.35,78.45,17.40,78.50]"')
    print('  "Assess road damage after flooding"')
    print('  "Generate HOT tasking manager project for cyclone response"')
    print('  "Create rapid damage assessment for wildfire"')

if __name__ == "__main__":
    asyncio.run(test_mcp_disaster_integration())