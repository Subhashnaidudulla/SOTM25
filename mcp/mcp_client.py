#!/usr/bin/env python3
"""
Simple MCP client to interact with the OSM MCP server
Works with any LLM backend (Ollama, OpenAI, etc.)
"""

import asyncio
import json
import sys

from mcp import Client
from mcp.client.stdio import stdio_client


class OSMMCPClient:
    def __init__(self, server_script_path: str):
        self.server_path = server_script_path
        self.client = None
        self.tools = {}

    async def connect(self):
        """Connect to the MCP server"""
        # Start the MCP server as a subprocess
        server_params = {
            "command": sys.executable,
            "args": [self.server_path],
            "env": {},
        }

        self.client = Client("osm-mcp-client", "1.0.0")

        async with stdio_client(server_params) as (read, write):
            async with self.client.session(read, write) as session:
                # Get available tools
                tools_response = await session.list_tools()
                self.tools = {tool.name: tool for tool in tools_response.tools}

                print(f"Connected! Available tools: {list(self.tools.keys())}")

                # Start interactive session
                await self.interactive_session(session)

    async def interactive_session(self, session):
        """Run an interactive session with the MCP server"""
        print("\n" + "=" * 60)
        print("OSM MCP Client - Interactive Mode")
        print("=" * 60)
        print("\nAvailable commands:")
        print("  1. query <overpass_query> - Run Overpass query")
        print("  2. analyze <analysis_type> - Analyze features")
        print("  3. find_untagged <feature_type> - Find untagged features")
        print("  4. reclassify - Suggest highway reclassification")
        print("  5. task <task_type> - Generate mapping task")
        print("  6. help - Show this help")
        print("  7. quit - Exit")
        print("\nExample: query way[highway=unclassified]")

        while True:
            try:
                user_input = input("\n> ").strip()

                if not user_input:
                    continue

                parts = user_input.split(maxsplit=1)
                command = parts[0].lower()
                args = parts[1] if len(parts) > 1 else ""

                if command == "quit":
                    break

                elif command == "help":
                    await self.show_help()

                elif command == "query":
                    await self.query_overpass(session, args)

                elif command == "analyze":
                    await self.analyze_features(session, args)

                elif command == "find_untagged":
                    await self.find_untagged(session, args)

                elif command == "reclassify":
                    await self.reclassify_highways(session)

                elif command == "task":
                    await self.generate_task(session, args)

                else:
                    print(
                        f"Unknown command: {command}. Type 'help' for available commands."
                    )

            except KeyboardInterrupt:
                print("\nUse 'quit' to exit")
            except Exception as e:
                print(f"Error: {e}")

    async def query_overpass(self, session, query: str):
        """Execute Overpass query"""
        if not query:
            query = input("Enter Overpass query: ")

        bbox_str = input(
            "Enter bbox (south,west,north,east) or press Enter for London: "
        )
        bbox = [51.5, -0.13, 51.51, -0.12]  # Default London

        if bbox_str:
            try:
                bbox = [float(x) for x in bbox_str.split(",")]
            except:
                print("Invalid bbox, using default")

        print(f"\nQuerying: {query[:50]}...")

        result = await session.call_tool(
            "query_overpass", arguments={"query": query, "bbox": bbox}
        )

        # Parse and display results
        data = json.loads(result.content[0].text)
        print(f"\nFound {data.get('count', 0)} features")

        if "features" in data and data["features"]:
            print("\nFirst 3 features:")
            for feature in data["features"][:3]:
                props = feature.get("properties", {})
                print(f"  - {props.get('_osm_type')}/{props.get('_osm_id')}: {props}")

    async def analyze_features(self, session, analysis_type: str):
        """Analyze features with AI"""
        if not analysis_type:
            print(
                "Analysis types: tag_quality, missing_attributes, classification, summary"
            )
            analysis_type = input("Enter analysis type: ")

        # Get features from last query or ask for new query
        print("Getting features to analyze...")
        await self.query_overpass(session, "way[building=yes]")

        # Now analyze (would need to store features from previous query)
        print(f"\nAnalyzing with {analysis_type}...")
        # Implementation would call analyze_osm_features tool

    async def find_untagged(self, session, feature_type: str):
        """Find untagged features"""
        if not feature_type:
            print("Feature types: amenity, building, highway")
            feature_type = input("Enter feature type: ")

        bbox_str = input("Enter bbox or press Enter for default: ")
        bbox = [51.5, -0.13, 51.51, -0.12]

        if bbox_str:
            try:
                bbox = [float(x) for x in bbox_str.split(",")]
            except:
                pass

        result = await session.call_tool(
            "find_untagged_features",
            arguments={"bbox": bbox, "feature_type": feature_type},
        )

        data = json.loads(result.content[0].text)
        print(
            f"\nFound {data.get('untagged_count', 0)} untagged {feature_type} features"
        )

    async def reclassify_highways(self, session):
        """Suggest highway reclassification"""
        bbox_str = input("Enter bbox or press Enter for default: ")
        bbox = [51.5, -0.13, 51.51, -0.12]

        if bbox_str:
            try:
                bbox = [float(x) for x in bbox_str.split(",")]
            except:
                pass

        result = await session.call_tool(
            "reclassify_highways",
            arguments={"bbox": bbox, "current_class": "unclassified"},
        )

        data = json.loads(result.content[0].text)
        print(f"\nAnalyzed {data.get('target_roads_count', 0)} roads")

        if "suggestions" in data:
            for suggestion in data["suggestions"][:3]:
                print(f"\n  Road {suggestion.get('id')}:")
                print(f"    Suggested: {suggestion.get('suggested_class')}")
                print(f"    Confidence: {suggestion.get('confidence')}")

    async def generate_task(self, session, task_type: str):
        """Generate mapping task"""
        if not task_type:
            print("Task types: add_missing, fix_tags, verify, survey")
            task_type = input("Enter task type: ")

        area = input("Enter area name: ")

        result = await session.call_tool(
            "generate_mapping_task",
            arguments={
                "area": area or "Workshop Area",
                "task_type": task_type,
                "features": [],
            },
        )

        print("\nGenerated Task:")
        print(result.content[0].text)

    async def show_help(self):
        """Show detailed help"""
        print("\n" + "=" * 60)
        print("OSM MCP Client - Help")
        print("=" * 60)

        for tool_name, tool in self.tools.items():
            print(f"\n{tool_name}:")
            print(f"  {tool.description}")
            if tool.inputSchema:
                props = tool.inputSchema.get("properties", {})
                print("  Parameters:")
                for param, details in props.items():
                    required = param in tool.inputSchema.get("required", [])
                    req_str = " (required)" if required else " (optional)"
                    print(f"    - {param}{req_str}: {details.get('description', '')}")


async def main():
    # Path to your MCP server
    server_path = "/Users/itadmin/Desktop/SOTM25/osm_mcp_server.py"

    client = OSMMCPClient(server_path)

    try:
        await client.connect()
    except KeyboardInterrupt:
        print("\nGoodbye!")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    asyncio.run(main())
