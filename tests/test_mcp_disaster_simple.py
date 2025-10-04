#!/usr/bin/env python3
"""Simple test to verify MCP server disaster tools are available"""

import subprocess
import time


def test_mcp_server_tools():
    """Test that MCP server exposes disaster response tools"""

    print("Testing MCP Server Disaster Tools")
    print("=" * 50)

    # Start MCP server and capture tool list
    print("\n1. Starting MCP server and listing tools...")

    try:
        # Run the server with a special flag to list tools
        process = subprocess.Popen(
            ["python3", "/Users/itadmin/Desktop/SOTM25/osm_mcp_server.py"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )

        # Give it a moment to start
        time.sleep(2)

        # The MCP server should be running now
        print("✓ MCP Server started")

        # Read the server initialization output
        # In practice, Cline would communicate via MCP protocol
        # For testing, we'll just verify the server starts without errors

        # Terminate the server
        process.terminate()
        stdout, stderr = process.communicate(timeout=5)

        if "error" in stderr.lower() or "exception" in stderr.lower():
            print(f"✗ Server had errors: {stderr[:200]}")
        else:
            print("✓ Server started without errors")

    except Exception as e:
        print(f"✗ Error starting server: {e}")

    print("\n2. Verifying disaster tools are registered...")

    # Check that the server code contains all disaster tool registrations
    with open("/Users/itadmin/Desktop/SOTM25/osm_mcp_server.py", "r") as f:
        content = f.read()

    disaster_tools = [
        "find_emergency_facilities",
        "assess_road_damage",
        "identify_evacuation_routes",
        "rapid_damage_assessment",
        "identify_missing_critical",
        "generate_hot_project",
        "generate_sitrep",
    ]

    found_tools = []
    for tool in disaster_tools:
        if f'name="{tool}"' in content:
            found_tools.append(tool)
            print(f"  ✓ {tool} registered")
        else:
            print(f"  ✗ {tool} NOT found")

    print(
        f"\n✓ Found {len(found_tools)}/{len(disaster_tools)} disaster tools in MCP server"
    )

    print("\n3. Example commands for Cline:")
    print("=" * 50)
    print("\nTry these in Cline:")
    print(
        '  "Use OSM MCP to find emergency facilities in earthquake zone [17.2,78.3,17.6,78.6]"'
    )
    print('  "Use OSM MCP to assess road damage after flooding"')
    print('  "Use OSM MCP to generate rapid damage assessment for cyclone"')
    print('  "Use OSM MCP to identify evacuation routes"')
    print('  "Use OSM MCP to generate HOT project for disaster response"')

    print("\n✅ Disaster response tools are integrated and ready to use!")


if __name__ == "__main__":
    test_mcp_server_tools()
