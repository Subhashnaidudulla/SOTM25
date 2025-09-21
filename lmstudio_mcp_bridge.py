#!/usr/bin/env python3
"""
Bridge between LM Studio and OSM MCP Server
Allows using LM Studio's local models with MCP tools
"""

import asyncio
import json
import requests
from typing import Dict, Any
import subprocess
import sys

from mcp import Client
from mcp.client.stdio import stdio_client

class LMStudioMCPBridge:
    def __init__(self, mcp_server_path: str, lm_studio_url: str = "http://localhost:1234/v1"):
        self.mcp_server_path = mcp_server_path
        self.lm_studio_url = lm_studio_url
        self.client = None
        self.tools = {}

    def query_lm_studio(self, prompt: str) -> str:
        """Send prompt to LM Studio and get response"""
        try:
            response = requests.post(
                f"{self.lm_studio_url}/chat/completions",
                json={
                    "messages": [
                        {
                            "role": "system",
                            "content": "You are an AI assistant that helps with OpenStreetMap data. When the user asks to use a tool, respond with a JSON object containing the tool name and parameters."
                        },
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    "temperature": 0.7,
                    "max_tokens": 500
                }
            )

            if response.status_code == 200:
                return response.json()['choices'][0]['message']['content']
            else:
                return f"Error: LM Studio returned {response.status_code}"

        except Exception as e:
            return f"Error connecting to LM Studio: {e}"

    async def connect(self):
        """Connect to MCP server and start bridge"""
        server_params = {
            "command": sys.executable,
            "args": [self.mcp_server_path],
            "env": {}
        }

        self.client = Client("lmstudio-mcp-bridge", "1.0.0")

        async with stdio_client(server_params) as (read, write):
            async with self.client.session(read, write) as session:
                # Get available tools
                tools_response = await session.list_tools()
                self.tools = {tool.name: tool for tool in tools_response.tools}

                print("="*60)
                print("LM Studio + OSM MCP Bridge")
                print("="*60)
                print(f"\n✅ Connected to MCP server")
                print(f"✅ LM Studio endpoint: {self.lm_studio_url}")
                print(f"\nAvailable MCP tools:")
                for tool_name in self.tools.keys():
                    print(f"  - {tool_name}")

                await self.interactive_session(session)

    async def interactive_session(self, session):
        """Run interactive session bridging LM Studio and MCP"""
        print("\n" + "="*60)
        print("Interactive Mode - Natural Language OSM Queries")
        print("="*60)
        print("\nExamples:")
        print('  "Find unclassified highways in central London"')
        print('  "Analyze building tagging quality"')
        print('  "Find amenities without names"')
        print('  "Generate a mapping task for fixing tags"')
        print("\nType 'quit' to exit\n")

        while True:
            try:
                user_input = input("\n🗺️  Your OSM query: ").strip()

                if user_input.lower() == 'quit':
                    break

                if not user_input:
                    continue

                # Enhance prompt to help LM Studio understand available tools
                enhanced_prompt = f"""
User request: {user_input}

Available MCP tools:
- query_overpass: Execute Overpass API queries
- analyze_osm_features: Analyze features with AI
- find_untagged_features: Find features missing tags
- reclassify_highways: Suggest highway reclassification
- generate_mapping_task: Create mapping tasks

Based on the user request, determine which tool to use and what parameters to pass.
If the request maps to a tool, respond with JSON like:
{{"tool": "tool_name", "parameters": {{"param1": "value1"}}}}

Otherwise, provide a helpful response about OpenStreetMap.
"""

                print("\n🤖 Thinking...")

                # Get LM Studio's interpretation
                lm_response = self.query_lm_studio(enhanced_prompt)

                # Try to parse as tool call
                try:
                    if "{" in lm_response and "}" in lm_response:
                        # Extract JSON from response
                        json_start = lm_response.index("{")
                        json_end = lm_response.rindex("}") + 1
                        json_str = lm_response[json_start:json_end]

                        tool_call = json.loads(json_str)

                        if "tool" in tool_call:
                            await self.execute_tool(session, tool_call)
                        else:
                            print(f"\n{lm_response}")
                    else:
                        print(f"\n{lm_response}")

                except (json.JSONDecodeError, ValueError):
                    # Not a tool call, just show the response
                    print(f"\n{lm_response}")

            except KeyboardInterrupt:
                print("\nUse 'quit' to exit")
            except Exception as e:
                print(f"\n❌ Error: {e}")

    async def execute_tool(self, session, tool_call: Dict[str, Any]):
        """Execute MCP tool based on LM Studio's interpretation"""
        tool_name = tool_call.get("tool")
        parameters = tool_call.get("parameters", {})

        print(f"\n🔧 Executing tool: {tool_name}")

        # Add default bbox if not provided
        if "bbox" in self.tools[tool_name].inputSchema.get("properties", {}):
            if "bbox" not in parameters:
                parameters["bbox"] = [51.5, -0.13, 51.51, -0.12]  # Default London
                print("  Using default bbox (Central London)")

        try:
            result = await session.call_tool(tool_name, arguments=parameters)

            # Parse and display results
            result_text = result.content[0].text

            try:
                data = json.loads(result_text)
                self.display_results(tool_name, data)
            except json.JSONDecodeError:
                # Plain text result
                print(f"\n📊 Result:\n{result_text}")

        except Exception as e:
            print(f"\n❌ Tool execution failed: {e}")

    def display_results(self, tool_name: str, data: Dict):
        """Display tool results in a user-friendly format"""
        print(f"\n📊 Results from {tool_name}:")
        print("-" * 40)

        if tool_name == "query_overpass":
            print(f"Found {data.get('count', 0)} features")
            if 'features' in data and data['features']:
                print("\nSample features:")
                for feature in data['features'][:3]:
                    props = feature.get('properties', {})
                    cleaned = {k: v for k, v in props.items() if not k.startswith('_')}
                    print(f"  • {cleaned}")

        elif tool_name == "find_untagged_features":
            print(f"Found {data.get('untagged_count', 0)} untagged features")
            print(f"Feature type: {data.get('feature_type')}")
            if 'untagged_features' in data:
                print("\nExamples of untagged features:")
                for feature in data['untagged_features'][:3]:
                    print(f"  • ID: {feature.get('id')}")
                    print(f"    Missing: {', '.join(feature.get('missing_tags', []))}")

        elif tool_name == "reclassify_highways":
            print(f"Analyzed {data.get('target_roads_count', 0)} roads")
            if 'suggestions' in data:
                print("\nReclassification suggestions:")
                for sug in data['suggestions'][:3]:
                    print(f"  • Road {sug.get('id')}: {sug.get('suggested_class')}")
                    print(f"    Confidence: {sug.get('confidence')}")

        else:
            # Generic display
            print(json.dumps(data, indent=2)[:500])

async def main():
    # Check if LM Studio is running
    try:
        response = requests.get("http://localhost:1234/v1/models")
        if response.status_code == 200:
            models = response.json()
            print(f"✅ LM Studio is running with {len(models.get('data', []))} models")
        else:
            print("⚠️  LM Studio server not responding properly")
    except:
        print("❌ LM Studio not running. Please start LM Studio and load a model.")
        print("   In LM Studio: Server tab → Start Server")
        return

    # Start bridge
    bridge = LMStudioMCPBridge("/Users/itadmin/Desktop/SOTM25/osm_mcp_server.py")

    try:
        await bridge.connect()
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(main())