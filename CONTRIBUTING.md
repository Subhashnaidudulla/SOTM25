# Contributing to OSM AI Assistant MCP Server

Thank you for your interest in contributing to the OpenStreetMap AI Assistant MCP Server! This project is part of the SOTM 2025 Workshop and welcomes contributions from the community.

## Getting Started

### Prerequisites

- Python 3.10 or higher
- [uv](https://github.com/astral-sh/uv) - Fast Python package installer and resolver
- [Ollama](https://ollama.com/) for local LLM support
- Git

### Clone the Repository

```bash
git clone https://github.com/Subhashnaidudulla/SOTM25.git
cd SOTM25
```

### Local Development Setup

1. **Install uv** (if not already installed):
   ```bash
   # On macOS/Linux
   curl -LsSf https://astral.sh/uv/install.sh | sh

   # Or using pip
   pip install uv
   ```

2. **Set up the virtual environment and install dependencies**:
   ```bash
   uv sync
   ```
   This will automatically create a virtual environment and install all dependencies.

3. **Install Ollama and required models**:
   ```bash
   # Install Ollama
   curl -fsSL https://ollama.com/install.sh | sh

   # Pull required models
   ollama pull mistral
   ollama pull phi3
   ```

## Development Workflow

### Running the Server

To run the MCP server for testing:

```bash
uv run python osm_mcp_server.py
```

### Running Tests

The project includes comprehensive tests. Run them using:

```bash
# Run all tests
uv run python tests/test_server.py

# Or run individual test files
uv run python tests/test_overpass_simple.py
uv run python tests/test_ollama.py
# ... etc
```

### Code Quality

- Follow the existing code style in the project
- Use descriptive variable and function names
- Add docstrings to new functions and classes
- Keep functions focused on single responsibilities

### Making Changes

1. **Create a feature branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes** and test thoroughly

3. **Run tests** to ensure nothing is broken:
   ```bash
   uv run python tests/test_server.py
   ```

4. **Commit your changes** with clear, descriptive messages:
   ```bash
   git add .
   git commit -m "Add feature: brief description of changes"
   ```

5. **Push to your fork** and create a Pull Request

## Pull Request Guidelines

- **Title**: Use a clear, descriptive title
- **Description**: Explain what changes you made and why
- **Tests**: Ensure all existing tests pass and add new tests if needed
- **Documentation**: Update documentation if your changes affect user-facing features

## Project Structure

```
SOTM25/
├── osm_mcp_server.py          # Main MCP server implementation
├── osm_disaster_tools.py       # Disaster mapping tools
├── prompt_templates.yaml       # AI prompt templates
├── pyproject.toml             # Project configuration
├── requirements.txt           # Dependencies (legacy)
├── mcp/                       # MCP-related modules
│   ├── mcp_client.py
│   ├── lmstudio_mcp_bridge.py
│   └── osm_mcp_server.py
├── tests/                     # Test suite
├── docs/                      # Documentation
└── README.md                  # Main project README
```

## Adding New Tools

To add new MCP tools:

1. Define the tool in the `list_tools()` method in `osm_mcp_server.py`
2. Implement the handler in the `call_tool()` method
3. Add the processing logic as an async method
4. Add corresponding tests in the `tests/` directory

Example:
```python
# In list_tools()
Tool(
    name="your_new_tool",
    description="Description of what your tool does",
    inputSchema={
        "type": "object",
        "properties": {
            "param1": {"type": "string"},
            "param2": {"type": "number"}
        },
        "required": ["param1"]
    }
)

# In call_tool()
elif name == "your_new_tool":
    return await self.your_new_tool_handler(arguments)

# Add method
async def your_new_tool_handler(self, arguments):
    # Implementation here
    pass
```

## Testing Best Practices

- Test both success and error cases
- Mock external API calls when possible
- Use realistic test data (real OSM bbox coordinates, etc.)
- Test AI analysis with various feature types

## Reporting Issues

When reporting bugs or requesting features:

- Use the GitHub issue tracker
- Provide clear steps to reproduce
- Include relevant error messages
- Specify your environment (OS, Python version, etc.)

## Code of Conduct

This project follows a code of conduct to ensure a welcoming environment for all contributors. Please be respectful and constructive in all interactions.

## License

By contributing to this project, you agree that your contributions will be licensed under the same MIT License that covers the project.

Thank you for contributing to making OpenStreetMap data better through AI assistance!
