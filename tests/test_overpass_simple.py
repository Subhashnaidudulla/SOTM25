#!/usr/bin/env python3
"""Test simple Overpass queries"""

import requests


def test_overpass():
    """Test basic Overpass API queries"""

    # Simple query for buildings in a small area of Hyderabad
    queries = [
        # Query 1: Simple building count
        """
        [out:json][bbox:17.4,78.4,17.45,78.45];
        way["building"];
        out count;
        """,
        # Query 2: Get some highways
        """
        [out:json][bbox:17.4,78.4,17.45,78.45];
        way["highway"];
        out geom 10;
        """,
    ]

    overpass_url = "https://overpass-api.de/api/interpreter"

    for i, query in enumerate(queries, 1):
        print(f"\nTest {i}:")
        print(f"Query: {query.strip()[:50]}...")

        try:
            response = requests.post(
                overpass_url, data={"data": query.strip()}, timeout=30
            )

            print(f"Status: {response.status_code}")

            if response.status_code == 200:
                data = response.json()
                elements = data.get("elements", [])
                print(f"✓ Success! Got {len(elements)} elements")

                if elements and i == 2:  # Show first element from second query
                    elem = elements[0]
                    print(
                        f"  Example: {elem.get('type')}/{elem.get('id')} - {elem.get('tags', {})}"
                    )
            else:
                print(f"✗ Failed: {response.text[:200]}")

        except Exception as e:
            print(f"✗ Error: {e}")


if __name__ == "__main__":
    print("Testing Overpass API queries...")
    print("=" * 50)
    test_overpass()
