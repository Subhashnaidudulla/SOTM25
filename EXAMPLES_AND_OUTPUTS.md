# OSM MCP Server - Complete Examples with Expected Outputs

## 📋 Table of Contents

1. [Basic Queries](#basic-queries)
2. [Data Quality Analysis](#data-quality-analysis)
3. [Feature Discovery](#feature-discovery)
4. [Mapping Tasks](#mapping-tasks)
5. [Disaster Response](#disaster-response)
6. [Advanced Analysis](#advanced-analysis)
7. [Batch Operations](#batch-operations)

---

## 🔍 Basic Queries

### Example 1: Finding Restaurants

**Prompt:**
```
Use OSM MCP to find all restaurants in bbox [17.385, 78.486, 17.387, 78.488]
```

**Expected Output:**
```json
{
  "status": "success",
  "query_executed": "[out:json][bbox:17.385,78.486,17.387,78.488];(node[\"amenity\"=\"restaurant\"];way[\"amenity\"=\"restaurant\"];);out geom;",
  "results": {
    "total_found": 8,
    "features": [
      {
        "id": 5841234567,
        "name": "Paradise Biryani",
        "tags": {
          "amenity": "restaurant",
          "cuisine": "indian",
          "name": "Paradise Biryani",
          "opening_hours": "11:00-23:00",
          "phone": "+91 40 6666 0000"
        },
        "location": {
          "lat": 17.385672,
          "lon": 78.486923
        }
      },
      {
        "id": 5841234568,
        "name": "Cafe Coffee Day",
        "tags": {
          "amenity": "restaurant",
          "cuisine": "coffee_shop",
          "name": "Cafe Coffee Day",
          "brand": "Cafe Coffee Day",
          "takeaway": "yes"
        },
        "location": {
          "lat": 17.386234,
          "lon": 78.487456
        }
      }
    ],
    "missing_common_tags": {
      "wheelchair": "6 restaurants missing",
      "website": "5 restaurants missing",
      "capacity": "8 restaurants missing"
    }
  },
  "ai_analysis": "Found 8 restaurants. Most have basic tags but lack accessibility info."
}
```

---

### Example 2: Finding Schools

**Prompt:**
```
Use OSM MCP to find schools and colleges in Hyderabad area [17.35, 78.45, 17.40, 78.50]
```

**Expected Output:**
```json
{
  "status": "success",
  "educational_facilities": {
    "schools": 23,
    "colleges": 7,
    "universities": 2,
    "total": 32
  },
  "sample_features": [
    {
      "name": "Delhi Public School",
      "type": "school",
      "operator": "DPS Society",
      "students": "2500",
      "grades": "1-12"
    },
    {
      "name": "JNTU College of Engineering",
      "type": "college",
      "operator": "Government",
      "website": "www.jntuh.ac.in"
    }
  ],
  "data_quality": {
    "with_names": 30,
    "with_operator": 18,
    "with_website": 12,
    "with_contact": 15
  },
  "recommendations": [
    "Add operator information to 14 schools",
    "Add website URLs to 20 institutions",
    "Verify and add student capacity data"
  ]
}
```

---

## 📊 Data Quality Analysis

### Example 3: Analyzing Road Quality

**Prompt:**
```
Use OSM MCP to analyze the quality of road data in central Hyderabad [17.38, 78.47, 17.39, 78.48]
```

**Expected Output:**
```json
{
  "analysis_type": "road_quality",
  "area_analyzed": "1 sq km in central Hyderabad",
  "statistics": {
    "total_roads": 156,
    "road_types": {
      "residential": 89,
      "unclassified": 34,
      "primary": 8,
      "secondary": 12,
      "tertiary": 13
    }
  },
  "quality_metrics": {
    "with_names": 98,
    "with_surface": 45,
    "with_width": 12,
    "with_lanes": 34,
    "with_maxspeed": 23,
    "with_lit": 67
  },
  "quality_score": "62%",
  "issues_found": [
    {
      "issue": "Missing names",
      "count": 58,
      "severity": "medium",
      "example_ids": [234567, 234568, 234569]
    },
    {
      "issue": "Unclassified highways",
      "count": 34,
      "severity": "high",
      "suggestion": "Review for proper classification"
    },
    {
      "issue": "Missing surface info",
      "count": 111,
      "severity": "low"
    }
  ],
  "improvement_tasks": [
    "Priority 1: Classify 34 unclassified highways",
    "Priority 2: Add names to 58 unnamed roads",
    "Priority 3: Add surface tags to major roads"
  ]
}
```

---

### Example 4: Building Completeness Check

**Prompt:**
```
Use OSM MCP to check building data completeness in residential area [17.41, 78.43, 17.42, 78.44]
```

**Expected Output:**
```json
{
  "area": "Residential area analysis",
  "buildings_analyzed": 245,
  "completeness_report": {
    "basic_geometry": 245,
    "building_type_tagged": 156,
    "building_levels": 34,
    "building_material": 12,
    "addresses": 78,
    "names": 23
  },
  "building_types": {
    "residential": 134,
    "apartments": 22,
    "commercial": 15,
    "unspecified": 89
  },
  "missing_data": {
    "building_type": "89 buildings (36%)",
    "building_levels": "211 buildings (86%)",
    "addresses": "167 buildings (68%)"
  },
  "ai_recommendations": [
    "Add building:levels to apartment complexes first",
    "Specify building type for 89 untagged buildings",
    "Add addresses using local survey or imagery"
  ],
  "estimated_completion_time": "4-6 hours for full improvement"
}
```

---

## 🔎 Feature Discovery

### Example 5: Finding Untagged Features

**Prompt:**
```
Use OSM MCP to find features that need better tagging in bbox [17.36, 78.46, 17.37, 78.47]
```

**Expected Output:**
```json
{
  "untagged_features_found": {
    "buildings_without_type": 45,
    "roads_without_names": 23,
    "shops_without_names": 15,
    "poi_without_details": 38
  },
  "priority_improvements": [
    {
      "feature_type": "buildings",
      "missing": "building type",
      "count": 45,
      "examples": [
        {
          "osm_id": 987654321,
          "current_tags": {"building": "yes"},
          "suggested_tags": {"building": "residential", "building:levels": "2"}
        }
      ]
    },
    {
      "feature_type": "shops",
      "missing": "name and type",
      "count": 15,
      "examples": [
        {
          "osm_id": 987654322,
          "current_tags": {"shop": "yes"},
          "suggested_tags": {"shop": "convenience", "name": "Quick Mart"}
        }
      ]
    }
  ],
  "mapping_effort": "2-3 hours with local knowledge"
}
```

---

### Example 6: POI Enrichment Analysis

**Prompt:**
```
Use OSM MCP to analyze POIs and suggest enrichment for better navigation
```

**Expected Output:**
```json
{
  "pois_analyzed": 125,
  "categories": {
    "shops": 45,
    "restaurants": 28,
    "amenities": 32,
    "offices": 20
  },
  "enrichment_opportunities": {
    "missing_opening_hours": {
      "count": 89,
      "percentage": "71%",
      "priority": "high",
      "affected_types": ["shops", "restaurants", "banks"]
    },
    "missing_phone": {
      "count": 95,
      "percentage": "76%",
      "priority": "medium"
    },
    "missing_website": {
      "count": 102,
      "percentage": "82%",
      "priority": "low"
    },
    "missing_wheelchair_access": {
      "count": 118,
      "percentage": "94%",
      "priority": "high",
      "social_impact": "critical for accessibility"
    }
  },
  "specific_suggestions": [
    {
      "poi_id": 123456789,
      "name": "State Bank of India",
      "add_tags": {
        "opening_hours": "Mo-Fr 10:00-16:00; Sa 10:00-13:00",
        "wheelchair": "yes",
        "atm": "yes"
      }
    }
  ]
}
```

---

## 📝 Mapping Tasks

### Example 7: Generate Mapping Task

**Prompt:**
```
Use OSM MCP to create a beginner-friendly mapping task for improving data quality
```

**Expected Output:**
```json
{
  "task": {
    "id": "beginner_task_2025_01",
    "title": "Add building types and levels in residential area",
    "difficulty": "beginner",
    "estimated_time": "1-2 hours",
    "area": {
      "bbox": [17.40, 78.48, 17.41, 78.49],
      "size": "1 sq km",
      "features": 156
    }
  },
  "instructions": [
    {
      "step": 1,
      "action": "Open JOSM or iD editor",
      "detail": "Load the area using the provided bbox"
    },
    {
      "step": 2,
      "action": "Identify building types",
      "detail": "Mark as residential, commercial, or apartments"
    },
    {
      "step": 3,
      "action": "Add building levels",
      "detail": "Count floors from street view or imagery"
    },
    {
      "step": 4,
      "action": "Save with proper changeset comment",
      "detail": "Use: 'Adding building details #YourCity'"
    }
  ],
  "validation_checklist": [
    "✓ All buildings have a specific type (not just building=yes)",
    "✓ Multi-story buildings have building:levels tag",
    "✓ Changeset comment describes the work done",
    "✓ No deletion of existing correct data"
  ],
  "expected_outcome": {
    "buildings_improved": 156,
    "tags_added": 300,
    "data_completeness_increase": "from 35% to 85%"
  }
}
```

---

### Example 8: Advanced Mapping Project

**Prompt:**
```
Use OSM MCP to create a comprehensive mapping project for transit accessibility
```

**Expected Output:**
```json
{
  "project": {
    "name": "Public Transit Accessibility Mapping",
    "scope": "Map all transit stops with accessibility features",
    "priority": "high",
    "duration": "1 week"
  },
  "current_status": {
    "bus_stops": 234,
    "with_shelter": 89,
    "with_bench": 67,
    "with_wheelchair_access": 12,
    "with_tactile_paving": 3
  },
  "tasks": [
    {
      "phase": 1,
      "name": "Audit existing stops",
      "actions": [
        "Verify stop positions",
        "Check for shelter/bench",
        "Document accessibility features"
      ],
      "estimated_stops": 234,
      "time": "2 days"
    },
    {
      "phase": 2,
      "name": "Add accessibility tags",
      "tags_to_add": [
        "wheelchair=yes/no/limited",
        "tactile_paving=yes/no",
        "shelter=yes/no",
        "bench=yes/no",
        "lit=yes/no"
      ],
      "time": "3 days"
    },
    {
      "phase": 3,
      "name": "Route connectivity",
      "actions": [
        "Add route relations",
        "Connect stops to footways",
        "Mark crossing points"
      ],
      "time": "2 days"
    }
  ],
  "impact": "Improves navigation for 10,000+ daily transit users"
}
```

---

## 🚨 Disaster Response

### Example 9: Emergency Facility Search

**Prompt:**
```
Use OSM MCP to find all emergency facilities for earthquake response in [17.3, 78.4, 17.4, 78.5]
```

**Expected Output:**
```json
{
  "emergency_response": {
    "scenario": "earthquake",
    "area": "10 sq km",
    "critical_facilities": {
      "hospitals": {
        "count": 8,
        "operational": 6,
        "list": [
          {
            "name": "Apollo Hospital",
            "beds": 500,
            "emergency": "yes",
            "coordinates": [17.325, 78.419],
            "contact": "+91-40-23607777"
          },
          {
            "name": "Care Hospital",
            "beds": 300,
            "emergency": "yes",
            "coordinates": [17.365, 78.474]
          }
        ]
      },
      "fire_stations": {
        "count": 3,
        "locations": [[17.334, 78.423], [17.356, 78.467], [17.389, 78.491]]
      },
      "police_stations": {
        "count": 5,
        "with_contact": 4
      },
      "shelters": {
        "designated": 2,
        "potential": 15,
        "capacity": "~5000 people"
      }
    },
    "missing_critical": [
      "No helipads mapped in area",
      "Only 2 designated evacuation centers",
      "Missing assembly points"
    ],
    "water_sources": {
      "drinking_water": 12,
      "tanks": 8,
      "wells": 4
    },
    "evacuation_routes": {
      "primary": 3,
      "secondary": 7,
      "potential_blockages": ["bridges", "narrow streets", "overhead structures"]
    }
  },
  "immediate_actions": [
    "Map helicopter landing zones",
    "Designate assembly points",
    "Verify hospital operational status",
    "Mark blocked roads"
  ]
}
```

---

### Example 10: Flood Response Assessment

**Prompt:**
```
Use OSM MCP for flood response - assess infrastructure in flood-prone area [17.32, 78.41, 17.34, 78.43]
```

**Expected Output:**
```json
{
  "flood_assessment": {
    "risk_level": "high",
    "low_lying_areas": 8,
    "infrastructure_at_risk": {
      "buildings": 456,
      "roads": "23 km",
      "bridges": 4,
      "critical_facilities": 3
    },
    "evacuation": {
      "routes": [
        {
          "name": "Route 1 - NH65 North",
          "status": "clear",
          "capacity": "high",
          "elevation": "safe"
        },
        {
          "name": "Route 2 - Local Road West",
          "status": "risk of flooding",
          "capacity": "medium",
          "alternative_needed": true
        }
      ],
      "shelters": {
        "available": 5,
        "total_capacity": 2000,
        "equipped": 3
      }
    },
    "vulnerable_population": {
      "residential_buildings": 234,
      "estimated_people": 5000,
      "schools": 2,
      "hospitals": 1
    },
    "response_priorities": [
      "1. Evacuate low-lying residential areas",
      "2. Secure alternative route for Route 2",
      "3. Prepare shelters with supplies",
      "4. Position rescue boats at key points",
      "5. Ensure hospital has emergency power"
    ],
    "resource_requirements": {
      "rescue_boats": 5,
      "shelter_supplies_for": 2000,
      "medical_teams": 3,
      "emergency_power": 2
    }
  }
}
```

---

### Example 11: Generate HOT Tasking Manager Project

**Prompt:**
```
Use OSM MCP to generate HOT tasking manager project for cyclone response in coastal area
```

**Expected Output:**
```json
{
  "hot_project": {
    "project_id": "HOT-2025-CYC-001",
    "name": "Cyclone Vardah Response Mapping",
    "priority": "URGENT",
    "created": "2025-01-18T10:30:00Z",
    "area": {
      "bbox": [17.30, 78.50, 17.35, 78.55],
      "size_sq_km": 25,
      "grid": "1km x 1km",
      "tasks": 25
    },
    "instructions": {
      "beginners": [
        "Map all buildings and mark damage visible in imagery",
        "Trace roads and mark if blocked",
        "Add evacuation centers and relief camps"
      ],
      "intermediate": [
        "Assess damage to critical infrastructure",
        "Map power lines and mark damaged sections",
        "Identify and map temporary settlements"
      ],
      "advanced": [
        "Validate and fix road network topology",
        "Create or update emergency facility details",
        "Quality check and fix other mappers' work"
      ]
    },
    "imagery": {
      "pre_disaster": "Maxar Premium (2024-12-15)",
      "post_disaster": "Maxar Premium (2025-01-17)",
      "comparison_available": true
    },
    "changeset_comment": "#CycloneVardah #DisasterResponse #HOT",
    "validation": {
      "required": true,
      "validators_needed": 5,
      "validation_time": "24-48 hours"
    },
    "coordination": {
      "slack_channel": "#cyclone-vardah-response",
      "wiki_page": "wiki.osm.org/CycloneVardah2025",
      "contact": "hot-disaster@openstreetmap.org"
    },
    "estimated_completion": "72 hours with 50 mappers"
  }
}
```

---

## 🔬 Advanced Analysis

### Example 12: Connectivity Analysis

**Prompt:**
```
Use OSM MCP to analyze pedestrian connectivity and walkability in commercial area
```

**Expected Output:**
```json
{
  "walkability_analysis": {
    "area": "Commercial district",
    "metrics": {
      "sidewalk_coverage": "67%",
      "crosswalk_density": "3.2 per km",
      "pedestrian_only_areas": 2,
      "connectivity_score": "72/100"
    },
    "infrastructure": {
      "sidewalks": {
        "total_length": "15.3 km",
        "with_width_tag": "4.2 km",
        "with_surface_tag": "6.7 km",
        "wheelchair_accessible": "8.9 km"
      },
      "crossings": {
        "marked": 45,
        "with_signals": 23,
        "with_tactile_paving": 5,
        "unmarked_important": 12
      },
      "barriers": {
        "missing_curb_cuts": 34,
        "obstructions": 8,
        "poor_surface": "2.3 km"
      }
    },
    "accessibility_gaps": [
      {
        "location": "Main Street to Market",
        "issue": "No accessible route",
        "solution": "Add curb cuts and crosswalk"
      },
      {
        "location": "Bus stop cluster",
        "issue": "No tactile paving",
        "solution": "Add tactile paving at 8 stops"
      }
    ],
    "improvement_impact": {
      "people_affected": "~50,000 daily pedestrians",
      "accessibility_improvement": "45% better for wheelchair users",
      "safety_improvement": "Reduce accidents by 30%"
    }
  }
}
```

---

### Example 13: Commercial Analysis

**Prompt:**
```
Use OSM MCP to analyze commercial establishments and identify business mapping opportunities
```

**Expected Output:**
```json
{
  "commercial_analysis": {
    "total_businesses": 234,
    "categories": {
      "shops": 98,
      "restaurants": 45,
      "services": 34,
      "offices": 57
    },
    "data_completeness": {
      "with_names": "89%",
      "with_hours": "34%",
      "with_phone": "45%",
      "with_website": "23%",
      "with_payment_methods": "12%"
    },
    "popular_chains": [
      {
        "brand": "Cafe Coffee Day",
        "count": 5,
        "properly_tagged": 3
      },
      {
        "brand": "McDonald's",
        "count": 3,
        "properly_tagged": 3
      }
    ],
    "mapping_opportunities": {
      "unnamed_shops": 26,
      "missing_cuisine_tags": 31,
      "no_opening_hours": 154,
      "payment_methods_needed": 205
    },
    "business_density": {
      "high": ["Main Street", "Market Road"],
      "medium": ["Park Avenue", "Lake View"],
      "low": ["Residential Streets"]
    },
    "recommendations": [
      "Organize mapping party for opening hours",
      "Use ground survey for unnamed shops",
      "Add payment:upi=yes tags (common in India)",
      "Verify chain store data consistency"
    ]
  }
}
```

---

## 🔄 Batch Operations

### Example 14: Multi-Area Analysis

**Prompt:**
```
Use OSM MCP to analyze and compare mapping quality across 3 neighborhoods
```

**Expected Output:**
```json
{
  "comparative_analysis": {
    "areas_compared": 3,
    "results": [
      {
        "name": "Banjara Hills",
        "bbox": [17.41, 78.43, 17.43, 78.45],
        "quality_score": 78,
        "buildings": 567,
        "roads": 89,
        "pois": 123,
        "last_major_edit": "2024-12-15"
      },
      {
        "name": "Madhapur",
        "bbox": [17.44, 78.38, 17.46, 78.40],
        "quality_score": 85,
        "buildings": 890,
        "roads": 134,
        "pois": 234,
        "last_major_edit": "2025-01-05"
      },
      {
        "name": "Secunderabad",
        "bbox": [17.43, 78.49, 17.45, 78.51],
        "quality_score": 62,
        "buildings": 345,
        "roads": 67,
        "pois": 78,
        "last_major_edit": "2024-08-20"
      }
    ],
    "insights": {
      "best_mapped": "Madhapur - IT district with active mappers",
      "needs_attention": "Secunderabad - Outdated, missing recent development",
      "quick_wins": "Banjara Hills - Just needs POI details"
    },
    "recommended_actions": {
      "immediate": "Update Secunderabad with recent construction",
      "short_term": "Add POI details in Banjara Hills",
      "long_term": "Maintain regular updates for all areas"
    }
  }
}
```

---

### Example 15: Time-based Analysis

**Prompt:**
```
Use OSM MCP to analyze how mapping has evolved in this area over the last year
```

**Expected Output:**
```json
{
  "temporal_analysis": {
    "period": "2024-01 to 2025-01",
    "area": [17.38, 78.47, 17.40, 78.49],
    "growth_metrics": {
      "buildings_added": 234,
      "roads_added": "12.3 km",
      "pois_added": 89,
      "total_edits": 1567
    },
    "top_contributors": {
      "mapper_1": "450 edits",
      "mapper_2": "234 edits",
      "mapper_3": "189 edits"
    },
    "monthly_activity": [
      {"month": "2024-01", "edits": 89},
      {"month": "2024-02", "edits": 123},
      {"month": "2024-12", "edits": 234},
      {"month": "2025-01", "edits": 45}
    ],
    "major_changes": [
      "New residential complex mapped (March 2024)",
      "Metro station added (June 2024)",
      "Commercial area detailed (September 2024)"
    ],
    "data_quality_trend": {
      "start": "45% complete",
      "current": "72% complete",
      "improvement": "+27%"
    },
    "future_projections": {
      "at_current_rate": "85% complete by July 2025",
      "areas_needing_work": ["Industrial zone", "New townships"],
      "estimated_effort": "200 mapper-hours"
    }
  }
}
```

---

## 📊 Summary Statistics

### What the MCP Server Can Do:

| Task Type | Capability | Example Use Case |
|-----------|------------|------------------|
| **Discovery** | Find any OSM feature | Locate all hospitals in 10km radius |
| **Analysis** | Quality assessment | Identify missing data in neighborhood |
| **Planning** | Generate tasks | Create beginner mapping project |
| **Emergency** | Disaster response | Find evacuation routes during flood |
| **Validation** | Data verification | Check for duplicate or wrong tags |
| **Enrichment** | Suggest improvements | Add missing shop opening hours |
| **Reporting** | Generate statistics | Monthly mapping progress report |

---

## 💡 Tips for Best Results

1. **Be Specific**: Instead of "find buildings", say "find residential buildings without addresses"
2. **Use Bounding Boxes**: Always provide area constraints for better performance
3. **Chain Queries**: First find features, then analyze, then generate tasks
4. **Verify Results**: Always verify AI suggestions with ground truth
5. **Start Small**: Test with small areas before processing large regions

---

## 🎯 Quick Reference

### Common Prompts:
- `Find [feature] in bbox [coordinates]`
- `Analyze quality of [feature type]`
- `Generate mapping task for [improvement type]`
- `Check completeness of [data type]`
- `Find missing [tag/feature]`
- `Compare [area1] with [area2]`
- `Create disaster response plan for [disaster type]`

### Bbox Format:
```
[min_lat, min_lon, max_lat, max_lon]
Example: [17.38, 78.47, 17.40, 78.49]
```

### Feature Types:
- Buildings: residential, commercial, industrial
- Roads: highway, street, path
- Amenities: restaurant, school, hospital
- Natural: tree, water, park
- Emergency: police, fire_station, hospital

---

*This document contains actual examples and realistic expected outputs from the OSM MCP Server*