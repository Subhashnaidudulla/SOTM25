# OpenStreetMap AI Assistant MCP Server
## SOTM 2025 Workshop

This MCP (Model Context Protocol) server demonstrates how to build an AI-powered assistant for OpenStreetMap data analysis and improvement.

## Features

- **Overpass API Integration**: Query OSM data with spatial and attribute filters
- **AI-Powered Analysis**: Use local LLMs to analyze mapping quality and suggest improvements
- **Automated Detection**: Find untagged or poorly tagged features
- **Highway Reclassification**: Context-aware suggestions for road classifications
- **Task Generation**: Create structured mapping tasks for contributors

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Install Ollama for local LLM support:
```bash
# macOS/Linux
curl -fsSL https://ollama.com/install.sh | sh

# Pull required models
ollama pull mistral
ollama pull phi3
```

## Running with Local AI

Use the Local AI CLI tools to run the server with local models:

1. **From the osm-mcp directory**, run with Ollama:
```bash
../local-ai-cli/scripts/run_anyapp_with_localai.sh --app osm --service ollama
```

2. Or run with LM Studio:
```bash
../local-ai-cli/scripts/run_anyapp_with_localai.sh --app osm --service lmstudio
```

3. For generic usage with any local AI service:
```bash
# From osm-mcp directory:
../local-ai-cli/scripts/run_anyapp_with_localai.sh --service ollama "OSM Server" uv run python mcp/osm_mcp_server.py
../local-ai-cli/scripts/run_anyapp_with_localai.sh --service lmstudio "OSM Server" uv run python mcp/osm_mcp_server.py
```

4. For other local AI tools and scripts, see the [local-ai-cli README](../local-ai-cli/README.md).

3. Configure MCP in Claude Desktop:
Add to `~/Library/Application Support/Claude/claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "osm-assistant": {
      "command": "python",
      "args": ["/path/to/SOTM25/osm_mcp_server.py"],
      "env": {}
    }
  }
}
```

## Workshop Activities

### 1. Basic Overpass Queries

Find all unclassified highways in an area:
```
Use query_overpass with:
- query: "way[highway=unclassified]"
- bbox: [51.5, -0.13, 51.51, -0.12] (London example)
```

### 2. Analyze Features with AI

Analyze tagging quality:
```
Use analyze_osm_features with:
- features: [results from query]
- analysis_type: "tag_quality"
- model: "mistral"
```

### 3. Find Missing Attributes

Detect incomplete features:
```
Use find_untagged_features with:
- bbox: [your area]
- feature_type: "amenity"
```

### 4. Highway Reclassification

Get AI suggestions for road classification:
```
Use reclassify_highways with:
- bbox: [your area]
- current_class: "unclassified"
```

### 5. Generate Mapping Tasks

Create structured tasks for mappers:
```
Use generate_mapping_task with:
- area: "Downtown District"
- task_type: "fix_tags"
- features: [identified issues]
```

## Example Scenarios

### Scenario 1: Identify Poorly Tagged Buildings

1. Query for generic building tags
2. Analyze with AI for specific building types
3. Generate fix_tags task for mappers

### Scenario 2: Find Missing Amenities

1. Query existing amenities in area
2. Use AI to identify gaps based on context
3. Create add_missing task with priorities

### Scenario 3: Road Network Analysis

1. Extract unclassified highways
2. Analyze connectivity and usage patterns
3. Suggest reclassifications with confidence scores

## Technical Architecture

```
┌─────────────────┐     ┌──────────────┐
│   Claude with   │────▶│  MCP Server  │
│   MCP Client    │     │  (Python)    │
└─────────────────┘     └──────┬───────┘
                               │
                    ┌──────────┴──────────┐
                    │                     │
              ┌─────▼──────┐     ┌───────▼────────┐
              │ Overpass    │     │  Local LLM     │
              │   API       │     │ (Ollama)       │
              └─────────────┘     └────────────────┘
```

## Extending the Server

Add new tools by:
1. Define tool in `list_tools()`
2. Implement handler in `call_tool()`
3. Add processing logic as async method

Example custom tool:
```python
Tool(
    name="custom_analysis",
    description="Your custom OSM analysis",
    inputSchema={...}
)
```

## Best Practices

1. **Rate Limiting**: Be mindful of Overpass API limits
2. **Bbox Size**: Keep bounding boxes reasonable for performance
3. **LLM Context**: Limit features sent to LLM (10-20 max)
4. **Caching**: Consider caching Overpass results during development
5. **Error Handling**: Always provide fallback analysis methods

## Troubleshooting

- **Overpass Timeout**: Reduce bbox size or simplify query
- **LLM Not Responding**: Ensure Ollama is running (`ollama serve`)
- **MCP Connection Failed**: Check claude_desktop_config.json path
- **Missing Dependencies**: Run `pip install -r requirements.txt`

## Resources

- [Overpass API Documentation](https://wiki.openstreetmap.org/wiki/Overpass_API)
- [OSM Tagging Guidelines](https://wiki.openstreetmap.org/wiki/Map_features)
- [MCP Specification](https://modelcontextprotocol.io)
- [Ollama Models](https://ollama.com/library)

## Workshop Exercises

1. **Easy**: Query and count amenities in your neighborhood
2. **Medium**: Find buildings without levels tagged
3. **Hard**: Build context-aware reclassification for service roads
4. **Advanced**: Create custom quality metrics using LLM analysis

## License

MIT - For educational use at SOTM 2025 Workshop