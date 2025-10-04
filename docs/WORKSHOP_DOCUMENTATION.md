# OSM MCP Server Workshop Documentation
## Building AI-Powered OpenStreetMap Tools with Model Context Protocol

### 🎯 Workshop Overview (1 Hour)

**Duration:** 60 minutes
**Audience:** Beginners to Professionals in Python, AI, and OSM
**Goal:** Learn to use and extend an AI-powered OSM assistant using MCP (Model Context Protocol)

---

## 📚 Table of Contents

1. [What You'll Learn](#what-youll-learn)
2. [Prerequisites & Setup](#prerequisites--setup)
3. [Understanding the Components](#understanding-the-components)
4. [Quick Start Guide](#quick-start-guide)
5. [Example Prompts & Expected Results](#example-prompts--expected-results)
6. [Disaster Response Tools](#disaster-response-tools)
7. [Technical Deep Dive](#technical-deep-dive)
8. [Hands-On Exercises](#hands-on-exercises)
9. [Troubleshooting](#troubleshooting)
10. [Resources & Next Steps](#resources--next-steps)

---

## 🎓 What You'll Learn

### For Beginners
- What is OpenStreetMap and why it matters
- How AI can assist in map editing
- Basic usage of MCP tools through natural language

### For Intermediate Users
- Setting up an MCP server for OSM tasks
- Writing Overpass queries through AI
- Automating mapping workflows

### For Advanced Users
- Extending the MCP server with new tools
- Integrating disaster response capabilities
- Building custom AI-powered mapping solutions

---

## 🛠 Prerequisites & Setup

### Required Software

```bash
# 1. Python 3.8+ (Check version)
python3 --version

# 2. Install dependencies
pip install mcp requests ollama

# 3. Install Cline (VS Code extension)
# - Open VS Code
# - Go to Extensions (Ctrl+Shift+X)
# - Search "Cline"
# - Install the extension

# 4. (Optional) Install Ollama for local AI
# Download from: https://ollama.ai
# Then pull a model:
ollama pull phi3:mini
```

### MCP Server Setup

1. **Clone/Download the workshop files:**
```bash
git clone [workshop-repo-url]
cd SOTM25
```

2. **Configure Cline MCP settings:**

Create `cline_mcp_settings.json` in VS Code settings directory:
```json
{
  "mcpServers": {
    "osm-assistant": {
      "command": "python3",
      "args": ["/path/to/SOTM25/osm_mcp_server.py"],
      "env": {},
      "timeout": 300
    }
  }
}
```

3. **Test the setup:**
```bash
python3 test_overpass_simple.py
```

Expected output:
```
✓ Success! Got X elements
```

---

## 🧩 Understanding the Components

### What is MCP (Model Context Protocol)?

MCP is a protocol that allows AI assistants to interact with external tools and services. Think of it as giving AI "hands" to perform actions.

```
User → Cline (AI) → MCP Server → OSM/Overpass API
                  ↑              ↓
                  ←  Results  ←
```

### Key Components

1. **Cline**: VS Code extension that provides AI assistance
2. **MCP Server**: Python server that bridges AI and OSM tools
3. **Overpass API**: Query service for OpenStreetMap data
4. **Ollama/Claude**: AI models that understand your requests

### How They Work Together

```python
# User says: "Find hospitals in my area"
# ↓
# Cline interprets and calls MCP tool
# ↓
# MCP Server generates Overpass query
query = """
[out:json][bbox:17.4,78.4,17.5,78.5];
node["amenity"="hospital"];
out;
"""
# ↓
# Results returned to user
```

---

## 🚀 Quick Start Guide

### Step 1: Start Your First Query

Open Cline in VS Code and try:
```
"Use OSM MCP to find restaurants in bbox [17.4,78.4,17.45,78.45]"
```

### Step 2: Understanding Bounding Boxes

Bounding boxes define the area to search:
```
[min_lat, min_lon, max_lat, max_lon]

Example for Hyderabad center:
[17.35, 78.45, 17.40, 78.50]
```

### Step 3: Your First Mapping Task

```
"Use OSM MCP to find buildings without proper tags in Hyderabad"
```

---

## 📝 Example Prompts & Expected Results

### 1. Finding Amenities

**Prompt:**
```
"Use OSM MCP to find all schools in bbox [17.4,78.4,17.45,78.45]"
```

**Expected Result:**
```json
{
  "status": "success",
  "found": 15,
  "examples": [
    {
      "id": 123456789,
      "name": "Delhi Public School",
      "tags": {
        "amenity": "school",
        "name": "Delhi Public School",
        "operator": "DPS Society"
      }
    }
  ],
  "query_used": "[out:json][bbox:17.4,78.4,17.45,78.45];..."
}
```

### 2. Data Quality Analysis

**Prompt:**
```
"Use OSM MCP to analyze the quality of road tags in central Hyderabad"
```

**Expected Result:**
```json
{
  "total_roads": 450,
  "missing_names": 125,
  "missing_surface": 230,
  "quality_score": "65%",
  "recommendations": [
    "Add names to 125 unnamed roads",
    "Specify surface type for 230 roads",
    "Review 45 unclassified highways for proper classification"
  ]
}
```

### 3. Finding Untagged Features

**Prompt:**
```
"Use OSM MCP to find unclassified highways that need proper classification"
```

**Expected Result:**
```json
{
  "found": 661,
  "sample": {
    "way_id": 27243129,
    "current_tags": {"highway": "unclassified"},
    "missing_tags": ["name", "surface", "width"],
    "suggested_classification": "residential",
    "confidence": 0.75
  },
  "mapping_priority": "high",
  "estimated_time": "2-3 hours for complete review"
}
```

### 4. POI Enrichment

**Prompt:**
```
"Use OSM MCP to suggest missing tags for restaurants in the area"
```

**Expected Result:**
```json
{
  "restaurants_analyzed": 25,
  "missing_common_tags": {
    "cuisine": 18,
    "opening_hours": 20,
    "phone": 15,
    "website": 22,
    "wheelchair": 25
  },
  "enrichment_suggestions": [
    {
      "osm_id": 98765432,
      "name": "Biryani House",
      "suggested_tags": {
        "cuisine": "indian",
        "opening_hours": "10:00-22:00",
        "takeaway": "yes"
      }
    }
  ]
}
```

### 5. Generating Mapping Tasks

**Prompt:**
```
"Use OSM MCP to create a mapping task for improving building data in my neighborhood"
```

**Expected Result:**
```json
{
  "task_id": "building_improvement_2025",
  "priority_areas": [
    {
      "bbox": [17.41, 78.41, 17.42, 78.42],
      "buildings_without_levels": 45,
      "buildings_without_type": 30,
      "estimated_time": "1 hour"
    }
  ],
  "instructions": [
    "1. Add building:levels tag",
    "2. Specify building type (residential/commercial)",
    "3. Add addresses where visible",
    "4. Mark shops on ground floor"
  ],
  "changeset_tags": {
    "comment": "Building details improvement #SOTM25",
    "source": "survey;local_knowledge"
  }
}
```

---

## 🚨 Disaster Response Tools

### Emergency Facility Finder

**Prompt:**
```
"Use OSM MCP to find emergency facilities in earthquake zone [17.2,78.3,17.6,78.6]"
```

**Expected Result:**
```json
{
  "hospitals": 12,
  "fire_stations": 3,
  "police_stations": 8,
  "shelters": 5,
  "critical_facilities": [
    {
      "name": "Apollo Hospital",
      "type": "hospital",
      "capacity": "500 beds",
      "emergency": "yes",
      "coordinates": [17.245, 78.456]
    }
  ],
  "missing_critical": [
    "No helipads found in area",
    "Only 2 designated evacuation centers"
  ]
}
```

### Road Damage Assessment

**Prompt:**
```
"Use OSM MCP to assess road damage after earthquake, before: 2025-01-15, after: 2025-01-18"
```

**Expected Result:**
```json
{
  "roads_to_survey": 145,
  "priority_routes": [
    {
      "road_id": 554433221,
      "name": "NH 65",
      "type": "primary",
      "importance": "critical",
      "check_for": ["bridge damage", "surface cracks", "blockages"]
    }
  ],
  "tags_to_apply": {
    "impassable": "yes/no",
    "damage:date": "2025-01-18",
    "smoothness": "bad/very_bad/impassable"
  }
}
```

### Rapid Damage Assessment

**Prompt:**
```
"Use OSM MCP to generate rapid damage assessment for flood in Hyderabad"
```

**Expected Result:**
```json
{
  "disaster_type": "flood",
  "mapping_tasks": [
    {
      "priority": "URGENT",
      "task": "Map flooded areas and water depth",
      "estimated_features": 200,
      "time_estimate": "4 hours"
    },
    {
      "priority": "HIGH",
      "task": "Identify blocked evacuation routes",
      "affected_roads": 45,
      "critical_bridges": 8
    }
  ],
  "hot_project_url": "https://tasks.hotosm.org/projects/[generated_id]"
}
```

---

## 🔬 Technical Deep Dive

### Architecture Overview

```python
# MCP Server Structure
class OSMServer:
    def __init__(self):
        self.ollama_client = ollama.Client(timeout=120)
        self.disaster_tools = DisasterResponseTools()

    async def handle_tool_call(self, name, arguments):
        # Route to appropriate tool
        if name == "query_overpass":
            return self.execute_overpass_query(arguments)
        elif name == "find_emergency_facilities":
            return self.disaster_tools.find_emergency_facilities(arguments)
```

### Overpass Query Structure

```python
# Basic query anatomy
query = """
[out:json]                    # Output format
[bbox:south,west,north,east]; # Bounding box
node["key"="value"];          # Feature filter
out geom;                     # Include geometry
"""
```

### Adding Custom Tools

```python
# Example: Add a new tool to find parking areas
async def find_parking_areas(self, bbox: List[float]) -> Dict:
    query = f"""
    [out:json][bbox:{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}];
    (
      node["amenity"="parking"];
      way["amenity"="parking"];
      relation["amenity"="parking"];
    );
    out geom;
    """

    return {
        "query": query,
        "description": "Find all parking areas",
        "expected_features": ["parking lots", "garages", "street parking"]
    }
```

### AI Model Integration

```python
# Using Ollama for analysis
def analyze_with_ai(self, features: List[Dict], prompt: str) -> str:
    response = self.ollama_client.generate(
        model='phi3:mini',
        prompt=f"Analyze these OSM features: {features}\n\n{prompt}"
    )
    return response['response']
```

---

## 💻 Hands-On Exercises

### Exercise 1: Basic Queries (10 minutes)

**Task:** Find different types of amenities in your area

1. Find all restaurants
2. Find all banks
3. Find all parks

```
# Try each of these:
"Use OSM MCP to find restaurants in bbox [your_bbox]"
"Use OSM MCP to find banks in bbox [your_bbox]"
"Use OSM MCP to find parks in bbox [your_bbox]"
```

### Exercise 2: Data Quality (15 minutes)

**Task:** Identify and improve data quality issues

1. Find roads without names
2. Find buildings without height information
3. Suggest improvements

```
"Use OSM MCP to find unnamed roads in my area"
"Use OSM MCP to analyze building completeness"
"Use OSM MCP to generate a data improvement task"
```

### Exercise 3: Emergency Response (15 minutes)

**Task:** Simulate disaster response mapping

1. Locate emergency facilities
2. Identify evacuation routes
3. Generate a situation report

```
"Use OSM MCP to find all emergency facilities"
"Use OSM MCP to identify evacuation routes"
"Use OSM MCP to generate sitrep with 50 buildings mapped, 10km roads assessed"
```

### Exercise 4: Custom Analysis (20 minutes)

**Task:** Create a custom analysis for your city

1. Define a specific mapping need
2. Query relevant features
3. Analyze the results
4. Generate actionable recommendations

Example workflow:
```
# Step 1: Identify need
"I need to map accessibility features for wheelchair users"

# Step 2: Query
"Use OSM MCP to find buildings and amenities with wheelchair access tags"

# Step 3: Analyze
"Use OSM MCP to analyze wheelchair accessibility coverage"

# Step 4: Recommend
"Use OSM MCP to create mapping task for improving accessibility data"
```

---

## 🔧 Troubleshooting

### Common Issues and Solutions

#### 1. MCP Server Not Found
```
Error: "MCP server 'osm-assistant' not found"
```
**Solution:** Check your `cline_mcp_settings.json` path is correct

#### 2. Timeout Errors
```
Error: "Request timed out after 30 seconds"
```
**Solution:**
- Increase timeout in settings to 300
- Use Claude instead of Ollama for Cline
- Simplify your queries

#### 3. Overpass API Errors
```
Error: "400 Bad Request from Overpass"
```
**Solution:**
- Check bbox format: [south,west,north,east]
- Ensure query starts with [out:json]
- Verify no syntax errors in query

#### 4. No Results Found
```
Result: "0 features found"
```
**Solution:**
- Expand your bounding box
- Check if features exist in that area
- Verify tag spelling and format

### Debug Commands

```bash
# Test Overpass connection
python3 test_overpass_simple.py

# Test MCP server
python3 osm_mcp_server.py

# Test disaster tools
python3 test_disaster_tools.py

# Check Ollama status
ollama list
```

---

## 📖 Understanding OSM Tags

### Essential Tags for Beginners

| Feature | Key Tags | Example |
|---------|----------|---------|
| Building | `building=*` | `building=residential` |
| Road | `highway=*` | `highway=primary` |
| Shop | `shop=*` | `shop=supermarket` |
| Amenity | `amenity=*` | `amenity=restaurant` |
| Natural | `natural=*` | `natural=tree` |

### Quality Indicators

Good mapping includes:
- Names in local language
- Opening hours for businesses
- Contact information
- Accessibility information
- Precise geometry

---

## 🎯 Best Practices

### For Mapping
1. Always verify with ground truth or recent imagery
2. Don't delete data without verification
3. Use appropriate changeset comments
4. Start small, map accurately

### For MCP Usage
1. Be specific in your prompts
2. Provide bounding boxes for area queries
3. Check results before applying changes
4. Use disaster tools only for real emergencies or training

### For Development
1. Test queries in small areas first
2. Cache results to avoid API overload
3. Add error handling for all API calls
4. Document your custom tools

---

## 🚀 Advanced Topics

### Extending the Server

Add new tools by creating methods in `OSMServer`:

```python
@server.tool()
async def custom_tool(self, arguments: Dict) -> List[types.TextContent]:
    # Your tool logic here
    result = await some_processing(arguments)
    return [types.TextContent(type="text", text=json.dumps(result))]
```

### Batch Processing

Process multiple areas efficiently:

```python
areas = [
    [17.35, 78.45, 17.36, 78.46],
    [17.36, 78.46, 17.37, 78.47],
    # ... more bboxes
]

for bbox in areas:
    result = await analyze_area(bbox)
    save_result(result)
```

### Integration with JOSM

Export results for JOSM editing:

```python
def export_to_josm(features):
    osm_xml = convert_to_osm_xml(features)
    with open("data.osm", "w") as f:
        f.write(osm_xml)
    # Open in JOSM
    subprocess.run(["josm", "data.osm"])
```

---

## 📚 Resources & Next Steps

### Documentation
- [OpenStreetMap Wiki](https://wiki.openstreetmap.org)
- [Overpass API Language Guide](https://overpass-turbo.eu)
- [MCP Protocol Specification](https://modelcontextprotocol.io)
- [HOT Tasking Manager](https://tasks.hotosm.org)

### Tools
- [JOSM](https://josm.openstreetmap.de) - Advanced OSM editor
- [Overpass Turbo](https://overpass-turbo.eu) - Query testing
- [OSM Analytics](https://osm-analytics.org) - Data visualization

### Communities
- [OSM Forum](https://community.openstreetmap.org)
- [HOT Slack](https://hotosm.org/slack)
- Local OSM chapters

### Next Steps
1. **Practice**: Try mapping your neighborhood
2. **Contribute**: Join a HOT mapping campaign
3. **Extend**: Add custom tools for your use case
4. **Share**: Document your mapping projects

---

## 🎓 Workshop Schedule (60 minutes)

| Time | Topic | Activity |
|------|-------|----------|
| 0-10 min | Introduction | What is MCP, OSM, and AI integration |
| 10-20 min | Setup | Get everyone's environment working |
| 20-30 min | Basic Usage | Simple queries and results |
| 30-40 min | Data Quality | Finding and fixing OSM data issues |
| 40-50 min | Disaster Tools | Emergency response capabilities |
| 50-60 min | Q&A & Advanced | Custom tools and next steps |

---

## 🏆 Quick Wins

By the end of this workshop, you will be able to:

✅ Query OSM data using natural language
✅ Identify data quality issues in your area
✅ Generate mapping tasks for improvement
✅ Use disaster response tools for emergency mapping
✅ Understand how to extend the system

---

## 💡 Pro Tips

1. **Start Local**: Begin with your neighborhood - you know it best
2. **Small Batches**: Make small, verifiable edits
3. **Use Imagery**: Always compare with recent satellite imagery
4. **Collaborate**: Join local mapping parties
5. **Document**: Add good changeset comments
6. **Verify**: Ground-truth your mapping when possible
7. **Learn**: Each area has different mapping conventions
8. **Contribute**: Share your tools and improvements

---

## 🤝 Contributing

Found a bug or have an improvement?

1. Report issues: [GitHub Issues]
2. Submit improvements: Pull Requests welcome
3. Share use cases: Document your projects
4. Teach others: Run your own workshops

---

## 📝 Notes Section

Use this space for your workshop notes:

```
Your notes here...
```

---

**Workshop by:** OSM Community
**Last Updated:** 2025-09-18
**Version:** 1.0
**License:** Open Source

---

*Happy Mapping! 🗺️*