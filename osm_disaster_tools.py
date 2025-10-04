#!/usr/bin/env python3
"""
OpenStreetMap Disaster Response Tools Extension
For emergency mapping and humanitarian response
"""

from typing import Dict, List
from datetime import datetime
import math


class DisasterResponseTools:
    """Tools for OSM disaster mapping and emergency response"""

    def __init__(self):
        self.priority_features = {
            "critical": ["hospital", "emergency", "fire_station", "police"],
            "shelter": [
                "evacuation_center",
                "shelter",
                "refugee_site",
                "community_centre",
            ],
            "water": ["drinking_water", "water_well", "water_tank", "spring"],
            "access": ["highway", "bridge", "ford", "barrier"],
            "communication": ["tower", "antenna", "telecommunication"],
        }

    async def find_emergency_facilities(
        self, bbox: List[float], facility_type: str = "all"
    ) -> Dict:
        """Find emergency facilities in disaster area"""

        queries = {
            "medical": f"""[out:json][bbox:{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}];
(
  node["amenity"="hospital"];
  node["amenity"="clinic"];
  node["amenity"="doctors"];
  node["healthcare"];
  way["amenity"="hospital"];
  way["healthcare"];
);
out geom;""",
            "shelter": f"""[out:json][bbox:{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}];
(
  node["amenity"="shelter"];
  node["social_facility"="shelter"];
  node["emergency"="assembly_point"];
  way["amenity"="community_centre"];
  way["amenity"="place_of_worship"];
  way["amenity"="school"];
);
out geom;""",
            "water": f"""[out:json][bbox:{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}];
(
  node["amenity"="drinking_water"];
  node["man_made"="water_well"];
  node["man_made"="water_tank"];
  node["natural"="spring"]["drinking_water"="yes"];
);
out geom;""",
            "emergency_services": f"""[out:json][bbox:{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}];
(
  node["amenity"="fire_station"];
  node["amenity"="police"];
  node["emergency"];
  way["amenity"="fire_station"];
  way["amenity"="police"];
);
out geom;""",
        }

        if facility_type == "all":
            # Combine all queries
            combined_query = f"""[out:json][bbox:{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}];
(
  node["amenity"~"hospital|clinic|doctors|shelter|drinking_water|fire_station|police"];
  node["healthcare"];
  node["emergency"];
  node["social_facility"="shelter"];
  way["amenity"~"hospital|community_centre|place_of_worship|school|fire_station|police"];
  way["healthcare"];
);
out geom;"""
            return {"query": combined_query, "type": "all_emergency_facilities"}

        return {
            "query": queries.get(facility_type, queries["medical"]),
            "type": facility_type,
        }

    async def assess_road_damage(
        self, bbox: List[float], before_date: str, after_date: str
    ) -> Dict:
        """Identify potentially damaged roads needing survey"""

        # Query for all roads
        query = f"""[out:json][bbox:{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}];
(
  way["highway"]["highway"!~"path|footway|cycleway"];
);
out geom;"""

        # Return query with metadata for damage assessment
        return {
            "query": query,
            "assessment_needed": {
                "check_for": [
                    "blocked roads",
                    "bridge damage",
                    "landslides",
                    "flooding",
                    "surface damage",
                ],
                "priority_roads": [
                    "trunk",
                    "primary",
                    "secondary",  # Main roads
                    "tertiary",  # Important connectors
                ],
                "tags_to_add": [
                    "impassable=yes/no",
                    "flood_prone=yes",
                    "damaged=yes + damage:date",
                    "smoothness=very_bad/impassable",
                    "temporary:access=no",
                ],
            },
            "before_date": before_date,
            "after_date": after_date,
        }

    async def identify_evacuation_routes(
        self, bbox: List[float], destination_points: List[Dict] = None
    ) -> Dict:
        """Identify and validate evacuation routes"""

        # Get major roads suitable for evacuation
        roads_query = f"""[out:json][bbox:{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}];
(
  way["highway"~"motorway|trunk|primary|secondary|tertiary"]["access"!="no"];
);
out geom;"""

        # Get potential obstacles
        obstacles_query = f"""[out:json][bbox:{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}];
(
  way["waterway"~"river|canal"];
  way["natural"="water"];
  way["landuse"="reservoir"];
  node["barrier"];
  way["barrier"];
  node["ford"];
);
out geom;"""

        return {
            "roads_query": roads_query,
            "obstacles_query": obstacles_query,
            "evacuation_considerations": {
                "avoid": [
                    "flood_prone areas",
                    "bridges in poor condition",
                    "narrow roads",
                ],
                "prioritize": [
                    "wide roads",
                    "multiple lanes",
                    "direct routes",
                    "elevated roads",
                ],
                "checkpoints_needed": [
                    "major intersections",
                    "bridge crossings",
                    "capacity bottlenecks",
                ],
            },
            "recommended_tags": {
                "evacuation_route": "yes/primary/secondary",
                "capacity:persons": "estimated number",
                "width": "road width in meters",
                "lanes": "number of lanes",
                "surface": "road surface type",
                "flood_prone": "yes/no",
            },
        }

    async def rapid_damage_assessment(
        self, bbox: List[float], disaster_type: str
    ) -> Dict:
        """Generate rapid damage assessment mapping tasks"""

        disaster_priorities = {
            "earthquake": {
                "priority_1": ["hospitals", "schools", "bridges", "tall buildings"],
                "priority_2": [
                    "residential areas",
                    "power infrastructure",
                    "water systems",
                ],
                "priority_3": ["commercial buildings", "roads", "religious buildings"],
                "tags_needed": ["building:condition", "damage", "collapse:date"],
            },
            "flood": {
                "priority_1": ["evacuation routes", "shelters", "bridges", "hospitals"],
                "priority_2": ["residential areas", "water sources", "power stations"],
                "priority_3": ["agricultural areas", "roads", "commercial areas"],
                "tags_needed": [
                    "flood:level",
                    "flooded",
                    "impassable",
                    "evacuation:status",
                ],
            },
            "cyclone": {
                "priority_1": [
                    "shelters",
                    "hospitals",
                    "evacuation routes",
                    "emergency services",
                ],
                "priority_2": [
                    "power lines",
                    "communication towers",
                    "residential areas",
                ],
                "priority_3": ["commercial areas", "agricultural areas", "forests"],
                "tags_needed": [
                    "roof:damaged",
                    "building:collapsed",
                    "power:status",
                    "debris",
                ],
            },
            "wildfire": {
                "priority_1": [
                    "evacuation routes",
                    "hospitals",
                    "residential areas at risk",
                ],
                "priority_2": ["fire breaks", "water sources", "shelters"],
                "priority_3": ["forests", "agricultural areas", "power infrastructure"],
                "tags_needed": [
                    "fire:damage",
                    "evacuation:required",
                    "burned:date",
                    "threatened",
                ],
            },
            "landslide": {
                "priority_1": ["roads", "residential areas", "hospitals", "schools"],
                "priority_2": ["bridges", "power lines", "water systems"],
                "priority_3": ["agricultural areas", "forests", "commercial areas"],
                "tags_needed": ["blocked", "landslide:date", "impassable", "unstable"],
            },
        }

        priorities = disaster_priorities.get(
            disaster_type, disaster_priorities["earthquake"]
        )

        # Generate queries for priority features
        queries = []

        # Priority 1 features query
        if disaster_type in ["earthquake", "cyclone"]:
            queries.append(f"""[out:json][bbox:{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}];
(
  way["building"~"hospital|school"]["building:levels">="3"];
  way["amenity"~"hospital|school"];
  way["bridge"="yes"];
);
out geom;""")

        if disaster_type == "flood":
            queries.append(f"""[out:json][bbox:{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}];
(
  way["highway"~"primary|secondary|tertiary"];
  way["amenity"="shelter"];
  way["bridge"="yes"];
  node["emergency"="assembly_point"];
);
out geom;""")

        return {
            "disaster_type": disaster_type,
            "priorities": priorities,
            "queries": queries,
            "mapping_tasks": self._generate_mapping_tasks(
                bbox, disaster_type, priorities
            ),
        }

    def _generate_mapping_tasks(
        self, bbox: List[float], disaster_type: str, priorities: Dict
    ) -> List[Dict]:
        """Generate specific mapping tasks for disaster response"""

        tasks = []

        # Task 1: Immediate assessment
        tasks.append(
            {
                "priority": "URGENT",
                "task": "Assess critical infrastructure",
                "features": priorities["priority_1"],
                "instructions": [
                    "Check if facilities are operational",
                    "Mark damaged/destroyed buildings",
                    "Identify blocked access routes",
                    "Note available capacity",
                ],
                "required_tags": priorities["tags_needed"],
            }
        )

        # Task 2: Access routes
        tasks.append(
            {
                "priority": "HIGH",
                "task": "Map evacuation and access routes",
                "features": ["highways", "bridges", "barriers"],
                "instructions": [
                    "Identify blocked roads",
                    "Mark impassable sections",
                    "Find alternative routes",
                    "Note road conditions",
                ],
                "required_tags": ["impassable", "access", "surface:condition"],
            }
        )

        # Task 3: Resources
        tasks.append(
            {
                "priority": "HIGH",
                "task": "Locate emergency resources",
                "features": [
                    "water sources",
                    "shelters",
                    "medical supplies",
                    "food distribution",
                ],
                "instructions": [
                    "Map operational water points",
                    "Identify shelter capacity",
                    "Mark distribution centers",
                    "Note operating hours",
                ],
                "required_tags": [
                    "operational_status",
                    "capacity",
                    "opening_hours:emergency",
                ],
            }
        )

        # Task 4: Damage extent
        tasks.append(
            {
                "priority": "MEDIUM",
                "task": "Document damage extent",
                "features": priorities["priority_2"],
                "instructions": [
                    "Map affected areas",
                    "Estimate damage levels",
                    "Count affected buildings",
                    "Identify hazards",
                ],
                "required_tags": ["damage:assessment", "affected:date", "hazard"],
            }
        )

        return tasks

    async def identify_missing_critical_features(
        self, bbox: List[float], disaster_type: str
    ) -> Dict:
        """Identify critical features that are unmapped"""

        # Check for missing emergency facilities
        missing_checks = {
            "helipads": {
                "query": f"""[out:json][bbox:{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}];
(
  node["aeroway"="helipad"];
  way["aeroway"="helipad"];
);
out count;""",
                "importance": "Critical for emergency evacuation and supply delivery",
            },
            "water_sources": {
                "query": f"""[out:json][bbox:{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}];
(
  node["amenity"="drinking_water"];
  node["man_made"~"water_well|water_tank"];
);
out count;""",
                "importance": "Essential for survival",
            },
            "communication": {
                "query": f"""[out:json][bbox:{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}];
(
  node["man_made"~"tower|mast"]["tower:type"="communication"];
  node["amenity"="telephone"];
);
out count;""",
                "importance": "Critical for coordination",
            },
            "assembly_points": {
                "query": f"""[out:json][bbox:{bbox[0]},{bbox[1]},{bbox[2]},{bbox[3]}];
(
  node["emergency"="assembly_point"];
);
out count;""",
                "importance": "Essential for organized evacuation",
            },
        }

        return {
            "missing_checks": missing_checks,
            "recommendation": "Run these queries to check if critical infrastructure is mapped. Low counts indicate urgent mapping needs.",
            "quick_mapping_tips": {
                "helipads": "Look for H markings on roofs, sports fields, or parking lots",
                "water_sources": "Check for public taps, wells, tanks, springs",
                "communication": "Map cell towers, radio masts, public phones",
                "assembly_points": "Usually at schools, parks, community centers",
            },
        }

    async def generate_hot_tasking_manager_project(
        self, bbox: List[float], disaster_info: Dict
    ) -> Dict:
        """Generate HOT Tasking Manager compatible project definition"""

        return {
            "project_name": f"{disaster_info.get('name', 'Disaster')} Response - {datetime.now().strftime('%Y-%m-%d')}",
            "description": f"Emergency mapping response for {disaster_info.get('type', 'disaster')} in {disaster_info.get('location', 'affected area')}",
            "bbox": bbox,
            "priority": "URGENT",
            "difficulty": "ALL_LEVELS",  # Allow all mapper levels in emergency
            "tasks": {
                "grid_size": self._calculate_grid_size(bbox),
                "instructions": {
                    "beginners": [
                        "Map buildings and mark if damaged/collapsed",
                        "Trace roads and mark if blocked",
                        "Add evacuation centers and shelters",
                    ],
                    "intermediate": [
                        "Map healthcare facilities and their status",
                        "Identify water sources",
                        "Map bridges and assess condition",
                    ],
                    "advanced": [
                        "Validate evacuation routes",
                        "Map complex infrastructure",
                        "Quality check and fix topology",
                    ],
                },
            },
            "changeset_tags": {
                "comment": f"#{disaster_info.get('hashtag', 'DisasterResponse')} response mapping",
                "source": "post-disaster survey;aerial imagery",
                "disaster": disaster_info.get("type", "emergency"),
            },
            "imagery": {
                "pre_disaster": "Latest clear imagery before event",
                "post_disaster": "Most recent imagery available",
                "recommendation": "Compare before/after to identify changes",
            },
        }

    def _calculate_grid_size(self, bbox: List[float]) -> Dict:
        """Calculate appropriate task grid size based on area"""

        # Calculate area in square kilometers
        lat_dist = self._haversine_distance(bbox[0], bbox[1], bbox[2], bbox[1])
        lon_dist = self._haversine_distance(bbox[0], bbox[1], bbox[0], bbox[3])
        area_sq_km = lat_dist * lon_dist

        # Determine grid size based on area and urgency
        if area_sq_km < 10:
            grid_size = "500m x 500m"
            estimated_tasks = 40
        elif area_sq_km < 50:
            grid_size = "1km x 1km"
            estimated_tasks = 50
        elif area_sq_km < 200:
            grid_size = "2km x 2km"
            estimated_tasks = 50
        else:
            grid_size = "5km x 5km"
            estimated_tasks = int(area_sq_km / 25)

        return {
            "size": grid_size,
            "estimated_tasks": estimated_tasks,
            "area_sq_km": round(area_sq_km, 2),
        }

    def _haversine_distance(
        self, lat1: float, lon1: float, lat2: float, lon2: float
    ) -> float:
        """Calculate distance between two points in kilometers"""
        R = 6371  # Earth's radius in kilometers

        lat1_rad = math.radians(lat1)
        lat2_rad = math.radians(lat2)
        delta_lat = math.radians(lat2 - lat1)
        delta_lon = math.radians(lon2 - lon1)

        a = (
            math.sin(delta_lat / 2) ** 2
            + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(delta_lon / 2) ** 2
        )
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

        return R * c

    async def generate_sitrep(self, bbox: List[float], data: Dict) -> str:
        """Generate a situation report template for coordination"""

        template = f"""
# SITUATION REPORT - OSM Emergency Mapping
## Date: {datetime.now().strftime("%Y-%m-%d %H:%M UTC")}
## Area: Bbox {bbox}

### MAPPING PROGRESS
- Buildings mapped: {data.get("buildings_mapped", "TBD")}
- Roads assessed: {data.get("roads_assessed", "TBD")} km
- Critical facilities identified: {data.get("facilities_count", "TBD")}

### CRITICAL FINDINGS
- Blocked roads: {data.get("blocked_roads", "TBD")}
- Damaged bridges: {data.get("damaged_bridges", "TBD")}
- Operational hospitals: {data.get("operational_hospitals", "TBD")}
- Available shelters: {data.get("shelters", "TBD")}

### URGENT MAPPING NEEDS
1. {data.get("priority_1", "Assess remaining healthcare facilities")}
2. {data.get("priority_2", "Map evacuation routes")}
3. {data.get("priority_3", "Identify water sources")}

### COORDINATION
- Active mappers: {data.get("mappers", "TBD")}
- Changeset hashtag: #{data.get("hashtag", "DisasterResponse")}
- Tasking Manager: {data.get("tm_url", "TBD")}

### NEXT 24 HOURS PRIORITIES
1. Complete critical infrastructure assessment
2. Validate evacuation routes
3. Map IDP camps and gathering points
4. Identify logistics hubs

### RESOURCES NEEDED
- More imagery reviewers
- Ground survey teams for validation
- Local knowledge for facility status

---
*Generated by OSM Disaster Response Tools*
"""
        return template
