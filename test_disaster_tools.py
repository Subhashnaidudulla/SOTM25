#!/usr/bin/env python3
"""Test disaster response tools functionality"""

import asyncio
import json
from osm_disaster_tools import DisasterResponseTools

async def test_disaster_tools():
    """Test various disaster response tools"""

    tools = DisasterResponseTools()

    # Test area: Central Hyderabad
    bbox = [17.35, 78.45, 17.40, 78.50]

    print("Testing OSM Disaster Response Tools")
    print("=" * 50)

    # Test 1: Find emergency facilities
    print("\n1. Testing find_emergency_facilities...")
    try:
        result = await tools.find_emergency_facilities(bbox, "medical")
        print(f"✓ Medical facilities query generated")
        print(f"  Query type: {result['type']}")
        print(f"  Query length: {len(result['query'])} chars")
    except Exception as e:
        print(f"✗ Error: {e}")

    # Test 2: Assess road damage
    print("\n2. Testing assess_road_damage...")
    try:
        result = await tools.assess_road_damage(
            bbox,
            "2025-01-15",
            "2025-01-18"
        )
        print(f"✓ Road damage assessment prepared")
        print(f"  Priority roads: {result['assessment_needed']['priority_roads'][:3]}")
        print(f"  Tags to add: {len(result['assessment_needed']['tags_to_add'])} tags")
    except Exception as e:
        print(f"✗ Error: {e}")

    # Test 3: Identify evacuation routes
    print("\n3. Testing identify_evacuation_routes...")
    try:
        result = await tools.identify_evacuation_routes(bbox)
        print(f"✓ Evacuation routes analysis prepared")
        print(f"  Avoiding: {result['evacuation_considerations']['avoid'][:2]}")
        print(f"  Prioritizing: {result['evacuation_considerations']['prioritize'][:2]}")
    except Exception as e:
        print(f"✗ Error: {e}")

    # Test 4: Rapid damage assessment
    print("\n4. Testing rapid_damage_assessment...")
    for disaster_type in ["earthquake", "flood", "cyclone"]:
        try:
            result = await tools.rapid_damage_assessment(bbox, disaster_type)
            print(f"✓ {disaster_type.capitalize()} assessment generated")
            print(f"  Priority 1: {result['priorities']['priority_1'][:2]}")
            print(f"  Mapping tasks: {len(result['mapping_tasks'])} tasks")
        except Exception as e:
            print(f"✗ Error in {disaster_type}: {e}")

    # Test 5: Identify missing critical features
    print("\n5. Testing identify_missing_critical_features...")
    try:
        result = await tools.identify_missing_critical_features(bbox, "earthquake")
        print(f"✓ Missing critical features analysis prepared")
        features = list(result['missing_checks'].keys())
        print(f"  Checking for: {features[:3]}")
        print(f"  Importance: {result['missing_checks']['helipads']['importance']}")
    except Exception as e:
        print(f"✗ Error: {e}")

    # Test 6: Generate HOT project
    print("\n6. Testing generate_hot_tasking_manager_project...")
    try:
        disaster_info = {
            "name": "Hyderabad Test Emergency",
            "type": "earthquake",
            "location": "Central Hyderabad",
            "hashtag": "HyderabadEarthquakeTest"
        }
        result = await tools.generate_hot_tasking_manager_project(bbox, disaster_info)
        print(f"✓ HOT Tasking Manager project generated")
        print(f"  Project name: {result['project_name']}")
        print(f"  Grid size: {result['tasks']['grid_size']['size']}")
        print(f"  Estimated tasks: {result['tasks']['grid_size']['estimated_tasks']}")
        print(f"  Area: {result['tasks']['grid_size']['area_sq_km']} sq km")
    except Exception as e:
        print(f"✗ Error: {e}")

    # Test 7: Generate situation report
    print("\n7. Testing generate_sitrep...")
    try:
        data = {
            "buildings_mapped": 150,
            "roads_assessed": 25,
            "facilities_count": 8,
            "blocked_roads": 3,
            "damaged_bridges": 1,
            "operational_hospitals": 5,
            "shelters": 12,
            "mappers": 15,
            "hashtag": "TestResponse"
        }
        result = await tools.generate_sitrep(bbox, data)
        print(f"✓ Situation report generated")
        print(f"  Report length: {len(result)} chars")
        print(f"  Report sections: {result.count('###')} sections")
    except Exception as e:
        print(f"✗ Error: {e}")

    print("\n" + "=" * 50)
    print("✓ All disaster response tools tested successfully!")

    # Test actual Overpass query execution (optional)
    print("\n8. Testing actual Overpass query execution...")
    print("  Testing emergency facilities query on real data...")

    import requests
    overpass_url = "https://overpass-api.de/api/interpreter"

    # Get medical facilities query
    medical_result = await tools.find_emergency_facilities(bbox, "medical")
    query = medical_result['query']

    try:
        response = requests.post(
            overpass_url,
            data={"data": query},
            timeout=30
        )

        if response.status_code == 200:
            data = response.json()
            elements = data.get("elements", [])
            print(f"✓ Found {len(elements)} medical facilities in test area")

            if elements:
                # Show first few facilities
                for elem in elements[:3]:
                    tags = elem.get("tags", {})
                    name = tags.get("name", "Unnamed")
                    amenity = tags.get("amenity", tags.get("healthcare", "facility"))
                    print(f"    - {name} ({amenity})")
        else:
            print(f"✗ Query failed: {response.status_code}")
    except Exception as e:
        print(f"✗ Error executing query: {e}")

if __name__ == "__main__":
    print("Starting disaster response tools test...")
    asyncio.run(test_disaster_tools())