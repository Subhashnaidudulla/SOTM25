#!/usr/bin/env python3
"""
OpenStreetMap AI Assistant MCP Server
SOTM 2025 Workshop Demo
"""

import json
import logging
from typing import Any, Dict, List, Optional
import asyncio

from mcp.server import Server
from mcp.types import Tool, TextContent
from mcp.server.stdio import stdio_server
import requests
import overpy
import ollama

# Import disaster response tools
from osm_disaster_tools import DisasterResponseTools

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class OSMServer:
    def __init__(self):
        self.server = Server("osm-ai-assistant")
        self.overpass = overpy.Overpass()
        self.ollama_client = None
        self.disaster_tools = DisasterResponseTools()
        self.setup_handlers()

    def setup_handlers(self):
        """Set up MCP server handlers"""

        @self.server.list_tools()
        async def list_tools() -> List[Tool]:
            """List available OSM tools"""
            return [
                Tool(
                    name="query_overpass",
                    description="Execute an Overpass API query to fetch OSM data",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "query": {
                                "type": "string",
                                "description": "Overpass QL query string",
                            },
                            "bbox": {
                                "type": "array",
                                "description": "Bounding box [south, west, north, east]",
                                "items": {"type": "number"},
                                "minItems": 4,
                                "maxItems": 4,
                            },
                        },
                        "required": ["query"],
                    },
                ),
                Tool(
                    name="analyze_osm_features",
                    description="Analyze OSM features using AI to identify issues or suggest improvements",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "features": {
                                "type": "array",
                                "description": "GeoJSON features to analyze",
                            },
                            "analysis_type": {
                                "type": "string",
                                "enum": [
                                    "tag_quality",
                                    "missing_attributes",
                                    "classification",
                                    "summary",
                                ],
                                "description": "Type of analysis to perform",
                            },
                            "model": {
                                "type": "string",
                                "description": "LLM model to use (default: phi3:mini)",
                                "default": "phi3:mini",
                            },
                        },
                        "required": ["features", "analysis_type"],
                    },
                ),
                Tool(
                    name="find_untagged_features",
                    description="Find OSM features that are missing important tags",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "bbox": {
                                "type": "array",
                                "description": "Bounding box [south, west, north, east]",
                                "items": {"type": "number"},
                            },
                            "feature_type": {
                                "type": "string",
                                "enum": [
                                    "amenity",
                                    "building",
                                    "highway",
                                    "shop",
                                    "leisure",
                                ],
                                "description": "Type of feature to check",
                            },
                        },
                        "required": ["bbox", "feature_type"],
                    },
                ),
                Tool(
                    name="reclassify_highways",
                    description="Suggest highway reclassification based on context",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "bbox": {
                                "type": "array",
                                "description": "Bounding box [south, west, north, east]",
                                "items": {"type": "number"},
                            },
                            "current_class": {
                                "type": "string",
                                "description": "Current highway classification (e.g., 'unclassified')",
                                "default": "unclassified",
                            },
                        },
                        "required": ["bbox"],
                    },
                ),
                Tool(
                    name="generate_mapping_task",
                    description="Generate a structured mapping task description",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "area": {
                                "type": "string",
                                "description": "Area name or description",
                            },
                            "task_type": {
                                "type": "string",
                                "enum": ["add_missing", "fix_tags", "verify", "survey"],
                                "description": "Type of mapping task",
                            },
                            "features": {
                                "type": "array",
                                "description": "Features that need attention",
                            },
                        },
                        "required": ["area", "task_type"],
                    },
                ),
                # Disaster Response Tools
                Tool(
                    name="find_emergency_facilities",
                    description="Find hospitals, shelters, water points and emergency services for disaster response",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "bbox": {
                                "type": "array",
                                "description": "Bounding box [south, west, north, east]",
                                "items": {"type": "number"},
                            },
                            "facility_type": {
                                "type": "string",
                                "enum": [
                                    "all",
                                    "medical",
                                    "shelter",
                                    "water",
                                    "emergency_services",
                                ],
                                "description": "Type of emergency facility",
                                "default": "all",
                            },
                        },
                        "required": ["bbox"],
                    },
                ),
                Tool(
                    name="assess_road_damage",
                    description="Identify roads needing damage assessment after disaster",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "bbox": {
                                "type": "array",
                                "description": "Bounding box [south, west, north, east]",
                                "items": {"type": "number"},
                            },
                            "before_date": {
                                "type": "string",
                                "description": "Date before disaster (YYYY-MM-DD)",
                            },
                            "after_date": {
                                "type": "string",
                                "description": "Date after disaster (YYYY-MM-DD)",
                            },
                        },
                        "required": ["bbox", "before_date", "after_date"],
                    },
                ),
                Tool(
                    name="identify_evacuation_routes",
                    description="Find and validate evacuation routes for emergency planning",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "bbox": {
                                "type": "array",
                                "description": "Bounding box [south, west, north, east]",
                                "items": {"type": "number"},
                            }
                        },
                        "required": ["bbox"],
                    },
                ),
                Tool(
                    name="rapid_damage_assessment",
                    description="Generate rapid damage assessment tasks for specific disaster types",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "bbox": {
                                "type": "array",
                                "description": "Bounding box [south, west, north, east]",
                                "items": {"type": "number"},
                            },
                            "disaster_type": {
                                "type": "string",
                                "enum": [
                                    "earthquake",
                                    "flood",
                                    "cyclone",
                                    "wildfire",
                                    "landslide",
                                ],
                                "description": "Type of disaster",
                            },
                        },
                        "required": ["bbox", "disaster_type"],
                    },
                ),
                Tool(
                    name="identify_missing_critical",
                    description="Identify unmapped critical infrastructure for emergency response",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "bbox": {
                                "type": "array",
                                "description": "Bounding box [south, west, north, east]",
                                "items": {"type": "number"},
                            },
                            "disaster_type": {
                                "type": "string",
                                "description": "Type of disaster for context",
                            },
                        },
                        "required": ["bbox", "disaster_type"],
                    },
                ),
                Tool(
                    name="generate_hot_project",
                    description="Generate HOT Tasking Manager project definition for coordinated mapping",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "bbox": {
                                "type": "array",
                                "description": "Bounding box [south, west, north, east]",
                                "items": {"type": "number"},
                            },
                            "disaster_info": {
                                "type": "object",
                                "description": "Disaster information",
                                "properties": {
                                    "name": {"type": "string"},
                                    "type": {"type": "string"},
                                    "location": {"type": "string"},
                                    "hashtag": {"type": "string"},
                                },
                            },
                        },
                        "required": ["bbox", "disaster_info"],
                    },
                ),
                Tool(
                    name="generate_sitrep",
                    description="Generate situation report template for disaster mapping coordination",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "bbox": {
                                "type": "array",
                                "description": "Bounding box [south, west, north, east]",
                                "items": {"type": "number"},
                            },
                            "data": {
                                "type": "object",
                                "description": "Current mapping statistics and findings",
                            },
                        },
                        "required": ["bbox"],
                    },
                ),
            ]

        @self.server.call_tool()
        async def call_tool(name: str, arguments: Dict[str, Any]) -> List[TextContent]:
            """Execute OSM tool calls"""

            if name == "query_overpass":
                result = await self.query_overpass(
                    arguments.get("query"), arguments.get("bbox")
                )
                return [TextContent(type="text", text=json.dumps(result, indent=2))]

            elif name == "analyze_osm_features":
                result = await self.analyze_features(
                    arguments.get("features"),
                    arguments.get("analysis_type"),
                    arguments.get("model", "phi3:mini"),
                )
                return [TextContent(type="text", text=result)]

            elif name == "find_untagged_features":
                result = await self.find_untagged(
                    arguments.get("bbox"), arguments.get("feature_type")
                )
                return [TextContent(type="text", text=json.dumps(result, indent=2))]

            elif name == "reclassify_highways":
                result = await self.reclassify_highways(
                    arguments.get("bbox"),
                    arguments.get("current_class", "unclassified"),
                )
                return [TextContent(type="text", text=json.dumps(result, indent=2))]

            elif name == "generate_mapping_task":
                result = await self.generate_task(
                    arguments.get("area"),
                    arguments.get("task_type"),
                    arguments.get("features", []),
                )
                return [TextContent(type="text", text=result)]

            # Disaster Response Tools
            elif name == "find_emergency_facilities":
                result = await self.disaster_tools.find_emergency_facilities(
                    arguments.get("bbox"), arguments.get("facility_type", "all")
                )
                # Execute the query if provided
                if "query" in result:
                    osm_result = await self.query_overpass(result["query"])
                    result["results"] = osm_result
                return [TextContent(type="text", text=json.dumps(result, indent=2))]

            elif name == "assess_road_damage":
                result = await self.disaster_tools.assess_road_damage(
                    arguments.get("bbox"),
                    arguments.get("before_date"),
                    arguments.get("after_date"),
                )
                # Execute the query if provided
                if "query" in result:
                    osm_result = await self.query_overpass(result["query"])
                    result["roads"] = osm_result
                return [TextContent(type="text", text=json.dumps(result, indent=2))]

            elif name == "identify_evacuation_routes":
                result = await self.disaster_tools.identify_evacuation_routes(
                    arguments.get("bbox")
                )
                # Execute both queries
                if "roads_query" in result:
                    roads = await self.query_overpass(result["roads_query"])
                    result["evacuation_roads"] = roads
                if "obstacles_query" in result:
                    obstacles = await self.query_overpass(result["obstacles_query"])
                    result["potential_obstacles"] = obstacles
                return [TextContent(type="text", text=json.dumps(result, indent=2))]

            elif name == "rapid_damage_assessment":
                result = await self.disaster_tools.rapid_damage_assessment(
                    arguments.get("bbox"), arguments.get("disaster_type")
                )
                return [TextContent(type="text", text=json.dumps(result, indent=2))]

            elif name == "identify_missing_critical":
                result = await self.disaster_tools.identify_missing_critical_features(
                    arguments.get("bbox"), arguments.get("disaster_type")
                )
                return [TextContent(type="text", text=json.dumps(result, indent=2))]

            elif name == "generate_hot_project":
                result = await self.disaster_tools.generate_hot_tasking_manager_project(
                    arguments.get("bbox"), arguments.get("disaster_info", {})
                )
                return [TextContent(type="text", text=json.dumps(result, indent=2))]

            elif name == "generate_sitrep":
                result = await self.disaster_tools.generate_sitrep(
                    arguments.get("bbox"), arguments.get("data", {})
                )
                return [TextContent(type="text", text=result)]

            else:
                raise ValueError(f"Unknown tool: {name}")

    async def query_overpass(
        self, query: str, bbox: Optional[List[float]] = None
    ) -> Dict:
        """Execute Overpass API query"""
        try:
            # Clean up the query - remove any existing format/bbox settings
            query = query.strip()

            # Build proper Overpass query
            if not query.startswith("[out:"):
                # Add output format and bbox if provided
                if bbox:
                    query = f"[out:json][bbox:{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}];{query}"
                else:
                    query = f"[out:json];{query}"

            # Ensure output directive
            if "out" not in query:
                query += ";out geom;"

            logger.info(f"Executing Overpass query: {query[:100]}...")

            # For workshop, we'll use a simpler approach with requests
            overpass_url = "https://overpass-api.de/api/interpreter"
            response = requests.post(overpass_url, data={"data": query}, timeout=60)

            if response.status_code == 200:
                # Convert to GeoJSON format
                try:
                    osm_data = response.json()
                except json.JSONDecodeError:
                    # Try XML format if JSON fails
                    return {
                        "error": "Received non-JSON response from Overpass API",
                        "raw": response.text[:500],
                    }
                features = self.osm_to_geojson(osm_data)
                return {
                    "type": "FeatureCollection",
                    "features": features,
                    "query": query,
                    "count": len(features),
                }
            else:
                return {"error": f"Query failed: {response.status_code}"}

        except Exception as e:
            logger.error(f"Overpass query error: {e}")
            return {"error": str(e)}

    def osm_to_geojson(self, osm_data: Dict) -> List[Dict]:
        """Convert OSM data to GeoJSON features"""
        features = []

        for element in osm_data.get("elements", []):
            feature = {
                "type": "Feature",
                "properties": element.get("tags", {}),
                "geometry": None,
                "id": element.get("id"),
            }

            # Add OSM metadata
            feature["properties"]["_osm_type"] = element.get("type")
            feature["properties"]["_osm_id"] = element.get("id")

            # Convert geometry
            if element["type"] == "node":
                feature["geometry"] = {
                    "type": "Point",
                    "coordinates": [element.get("lon"), element.get("lat")],
                }
            elif element["type"] == "way" and "geometry" in element:
                coords = [[g["lon"], g["lat"]] for g in element["geometry"]]
                feature["geometry"] = {"type": "LineString", "coordinates": coords}

            if feature["geometry"]:
                features.append(feature)

        return features

    async def analyze_features(
        self, features: List[Dict], analysis_type: str, model: str
    ) -> str:
        """Analyze OSM features using LLM"""

        # Prepare context for LLM
        context = self.prepare_feature_context(features)

        # Create appropriate prompt based on analysis type
        prompts = {
            "tag_quality": f"""Analyze these OpenStreetMap features for tagging quality issues:

{context}

Identify:
1. Missing important tags
2. Incorrect or suspicious tag values
3. Inconsistent tagging patterns
4. Suggestions for improvement

Provide specific recommendations for each feature.""",
            "missing_attributes": f"""Review these OpenStreetMap features and identify missing attributes:

{context}

For each feature, suggest:
1. Essential missing tags based on feature type
2. Recommended additional tags for completeness
3. Context-appropriate attributes based on nearby features""",
            "classification": f"""Analyze these OpenStreetMap highway features for potential reclassification:

{context}

Consider:
1. Current classification appropriateness
2. Surrounding road network context
3. Suggested reclassification with reasoning
4. Priority level for remapping""",
            "summary": f"""Provide a mapping summary for these OpenStreetMap features:

{context}

Include:
1. Overview of feature types and counts
2. Data quality assessment
3. Key issues identified
4. Recommended mapping priorities""",
        }

        prompt = prompts.get(analysis_type, prompts["summary"])

        try:
            # Initialize Ollama client if needed with custom timeout
            if not self.ollama_client:
                self.ollama_client = ollama.Client(
                    host="http://localhost:11434",  # Default Ollama host
                    timeout=120,  # Increase timeout to 120 seconds
                )

            # Use Ollama for local LLM inference
            response = self.ollama_client.chat(
                model=model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an OpenStreetMap expert helping improve map data quality.",
                    },
                    {"role": "user", "content": prompt},
                ],
                options={
                    "temperature": 0.7,
                    "num_predict": 500,  # Limit response length for workshop
                },
            )

            return response["message"]["content"]

        except Exception as e:
            logger.warning(f"LLM analysis failed: {e}, using fallback")
            # Fallback to rule-based analysis if LLM fails
            return self.fallback_analysis(features, analysis_type)

    def prepare_feature_context(self, features: List[Dict]) -> str:
        """Prepare feature context for LLM analysis"""
        context_lines = []

        for i, feature in enumerate(
            features[:10], 1
        ):  # Limit to 10 features for context
            props = feature.get("properties", {})
            osm_type = props.get("_osm_type", "unknown")
            osm_id = props.get("_osm_id", "unknown")

            # Remove internal properties
            display_props = {k: v for k, v in props.items() if not k.startswith("_")}

            context_lines.append(f"Feature {i} ({osm_type}/{osm_id}):")
            if display_props:
                for key, value in display_props.items():
                    context_lines.append(f"  {key}: {value}")
            else:
                context_lines.append("  No tags")
            context_lines.append("")

        return "\n".join(context_lines)

    def fallback_analysis(self, features: List[Dict], analysis_type: str) -> str:
        """Rule-based fallback analysis when LLM is unavailable"""
        results = []

        for feature in features:
            props = feature.get("properties", {})
            issues = []

            # Check for common issues
            if "name" not in props and props.get("amenity"):
                issues.append("Missing 'name' tag for amenity")

            if props.get("highway") == "unclassified":
                issues.append(
                    "Highway tagged as 'unclassified' - verify classification"
                )

            if "building" in props and props["building"] == "yes":
                issues.append("Generic 'building=yes' - consider specific type")

            if issues:
                osm_id = props.get("_osm_id", "unknown")
                results.append(f"Feature {osm_id}: {', '.join(issues)}")

        if not results:
            return "No obvious issues detected. Manual review recommended."

        return "\n".join(results)

    async def find_untagged(self, bbox: List[float], feature_type: str) -> Dict:
        """Find features missing important tags"""

        # Build query for potentially untagged features
        queries = {
            "amenity": f"""[out:json][bbox:{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}];
(
  node["amenity"][!"name"];
  way["amenity"][!"name"];
);
out geom;""",
            "building": f"""[out:json][bbox:{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}];
(
  way["building"="yes"];
);
out geom;""",
            "highway": f"""[out:json][bbox:{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}];
(
  way["highway"="unclassified"];
);
out geom;""",
        }

        query = queries.get(feature_type, queries["amenity"])
        result = await self.query_overpass(query.strip())

        if "features" in result:
            # Analyze why these might be untagged
            untagged = []
            for feature in result["features"]:
                props = feature.get("properties", {})
                missing = []

                if feature_type == "amenity" and "name" not in props:
                    missing.append("name")
                if feature_type == "building" and props.get("building") == "yes":
                    missing.extend(
                        ["building:levels", "building:material", "roof:shape"]
                    )
                if (
                    feature_type == "highway"
                    and "name" not in props
                    and "ref" not in props
                ):
                    missing.extend(["name", "ref", "surface", "width"])

                if missing:
                    untagged.append(
                        {
                            "id": props.get("_osm_id"),
                            "type": props.get("_osm_type"),
                            "current_tags": {
                                k: v for k, v in props.items() if not k.startswith("_")
                            },
                            "missing_tags": missing,
                            "geometry": feature.get("geometry"),
                        }
                    )

            return {
                "feature_type": feature_type,
                "bbox": bbox,
                "total_found": len(result["features"]),
                "untagged_count": len(untagged),
                "untagged_features": untagged[:10],  # Limit to 10 for readability
            }

        return result

    async def reclassify_highways(
        self, bbox: List[float], current_class: str = "unclassified"
    ) -> Dict:
        """Suggest highway reclassification based on context"""

        # Query highways and surrounding context
        query = f"""[out:json][bbox:{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}];
(
  way["highway"="{current_class}"];
  way["highway"~"primary|secondary|tertiary|residential"];
);
out geom;"""

        result = await self.query_overpass(query.strip())

        if "features" not in result:
            return result

        # Separate target roads from context
        target_roads = []
        context_roads = []

        for feature in result["features"]:
            props = feature.get("properties", {})
            if props.get("highway") == current_class:
                target_roads.append(feature)
            else:
                context_roads.append(feature)

        # Analyze each target road
        suggestions = []
        for road in target_roads[:5]:  # Limit to 5 for workshop
            suggestion = await self.suggest_classification(road, context_roads)
            suggestions.append(suggestion)

        return {
            "current_class": current_class,
            "target_roads_count": len(target_roads),
            "context_roads_count": len(context_roads),
            "suggestions": suggestions,
        }

    async def suggest_classification(self, road: Dict, context: List[Dict]) -> Dict:
        """Suggest classification for a single road"""
        props = road.get("properties", {})

        # Simple rule-based classification
        suggestion = {
            "id": props.get("_osm_id"),
            "current_tags": {k: v for k, v in props.items() if not k.startswith("_")},
            "suggested_class": "unclassified",
            "confidence": "low",
            "reasoning": [],
        }

        # Check various indicators
        name = props.get("name", "")
        ref = props.get("ref", "")
        props.get("maxspeed", "")
        lanes = props.get("lanes", "")

        if ref:
            suggestion["suggested_class"] = "secondary"
            suggestion["confidence"] = "high"
            suggestion["reasoning"].append(f"Has ref tag: {ref}")
        elif "street" in name.lower() or "road" in name.lower():
            suggestion["suggested_class"] = "residential"
            suggestion["confidence"] = "medium"
            suggestion["reasoning"].append("Name suggests residential road")
        elif lanes and int(lanes) >= 2:
            suggestion["suggested_class"] = "tertiary"
            suggestion["confidence"] = "medium"
            suggestion["reasoning"].append(f"Has {lanes} lanes")

        return suggestion

    async def generate_task(
        self, area: str, task_type: str, features: List = None
    ) -> str:
        """Generate a structured mapping task"""

        task_templates = {
            "add_missing": f"""
# Mapping Task: Add Missing Features in {area}

## Objective
Identify and add missing features to improve map completeness in {area}.

## Priority Features
{self._format_features(features)}

## Instructions
1. Survey the area for missing amenities, buildings, and infrastructure
2. Use aerial imagery to identify unmapped features
3. Add appropriate tags following OSM wiki guidelines
4. Verify feature positions and attributes

## Quality Checks
- Ensure proper tagging schema
- Verify feature geometry accuracy
- Check for duplicates before adding
- Add source tags where appropriate
""",
            "fix_tags": f"""
# Mapping Task: Fix Tagging Issues in {area}

## Objective
Review and correct tagging issues to improve data quality in {area}.

## Known Issues
{self._format_features(features)}

## Instructions
1. Review features with generic or missing tags
2. Add specific building types instead of building=yes
3. Complete missing name tags for amenities
4. Standardize address formatting

## Validation Steps
- Cross-reference with OSM wiki for correct tags
- Ensure consistency with surrounding features
- Preserve existing valid information
""",
            "verify": f"""
# Mapping Task: Verify Features in {area}

## Objective
Ground-truth verification of existing map data in {area}.

## Features to Verify
{self._format_features(features)}

## Verification Checklist
- [ ] Feature still exists
- [ ] Location is accurate
- [ ] Name is correct
- [ ] Opening hours are current
- [ ] Contact information is valid
- [ ] Access restrictions are noted

## Update Guidelines
- Mark features as disused/abandoned if closed
- Update changed attributes
- Add fixme tags for uncertain data
""",
            "survey": f"""
# Mapping Task: Field Survey in {area}

## Objective
Conduct comprehensive field survey to enhance map detail in {area}.

## Survey Focus Areas
{self._format_features(features)}

## Data Collection
1. Street-level imagery for facades
2. Business names and types
3. Access paths and restrictions
4. Public transport stops
5. Traffic signs and signals
6. Surface materials

## Tools Needed
- GPS device or smartphone
- Survey forms or mobile editor
- Camera for documentation
- Measuring tape for widths
""",
        }

        return task_templates.get(task_type, task_templates["add_missing"])

    def _format_features(self, features: Optional[List]) -> str:
        """Format features list for task description"""
        if not features:
            return "- No specific features identified yet"

        formatted = []
        for f in features[:10]:
            if isinstance(f, dict):
                name = f.get("properties", {}).get("name", "Unnamed")
                f_type = f.get("properties", {}).get("_osm_type", "feature")
                formatted.append(f"- {name} ({f_type})")
            else:
                formatted.append(f"- {f}")

        return "\n".join(formatted)

    async def run(self):
        """Run the MCP server"""
        async with stdio_server() as (read_stream, write_stream):
            await self.server.run(
                read_stream, write_stream, self.server.create_initialization_options()
            )


async def main():
    """Main entry point"""
    server = OSMServer()
    await server.run()


if __name__ == "__main__":
    asyncio.run(main())
