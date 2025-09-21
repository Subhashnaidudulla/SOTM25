# Example Overpass Queries for Workshop

## Basic Queries

### 1. Find all unclassified highways
```
way[highway=unclassified]({{bbox}});
out geom;
```

### 2. Find amenities without names
```
(
  node[amenity][name!~"."]({{bbox}});
  way[amenity][name!~"."]({{bbox}});
);
out center;
```

### 3. Find generic building tags
```
way[building=yes]({{bbox}});
out geom;
```

### 4. Find shops without opening hours
```
(
  node[shop][opening_hours!~"."]({{bbox}});
  way[shop][opening_hours!~"."]({{bbox}});
);
out center;
```

## Advanced Queries

### 5. Find potential road classification issues
```
(
  way[highway=unclassified][lanes>=2]({{bbox}});
  way[highway=residential][maxspeed>=50]({{bbox}});
);
out geom;
```

### 6. Find buildings near transit without levels
```
(
  way[building][building:levels!~"."](around:200,
    node[railway=station]({{bbox}}),
    node[highway=bus_stop]({{bbox}})
  );
);
out geom;
```

### 7. Find unnamed roads with ref tags
```
way[highway][ref~"."][name!~"."]({{bbox}});
out geom;
```

### 8. Find amenities missing wheelchair info
```
(
  node[amenity=restaurant][wheelchair!~"."]({{bbox}});
  node[amenity=cafe][wheelchair!~"."]({{bbox}});
  node[amenity=bank][wheelchair!~"."]({{bbox}});
);
out;
```

## Context-Based Queries

### 9. Find roads connecting to higher classification
```
way[highway=unclassified]({{bbox}})->.unclass;
(
  way[highway~"primary|secondary"]({{bbox}});
)->.major;
way.unclass(around:10, way.major);
out geom;
```

### 10. Find isolated amenities
```
(
  node[amenity]({{bbox}});
)->.all_amenities;
foreach.all_amenities->.current(
  (.current; - node[amenity](around:500););
  out;
);
```

## Quality Check Queries

### 11. Find suspicious speed limits
```
(
  way[highway=residential][maxspeed>50]({{bbox}});
  way[highway=living_street][maxspeed>30]({{bbox}});
  way[highway=service][maxspeed]({{bbox}});
);
out geom;
```

### 12. Find features with fixme tags
```
(
  node[fixme~"."]({{bbox}});
  way[fixme~"."]({{bbox}});
  relation[fixme~"."]({{bbox}});
);
out center;
```

## Data Completeness Queries

### 13. Find address gaps
```
way[building][addr:housenumber!~"."]({{bbox}});
out geom;
```

### 14. Find unnamed parks and squares
```
(
  way[leisure=park][name!~"."]({{bbox}});
  way[place=square][name!~"."]({{bbox}});
  way[leisure=playground][name!~"."]({{bbox}});
);
out geom;
```

### 15. Find missing surface tags on paths
```
(
  way[highway=footway][surface!~"."]({{bbox}});
  way[highway=cycleway][surface!~"."]({{bbox}});
  way[highway=path][surface!~"."]({{bbox}});
);
out geom;
```

## Usage Tips

1. Replace `{{bbox}}` with actual coordinates: `[south,west,north,east]`
2. Add timeout for large queries: `[timeout:30]` at the beginning
3. Limit results: add `(._; )->.result; .result out 100;` to limit to 100 features
4. Get only count: replace `out` with `out count`
5. Export as GeoJSON: use external tools or the MCP server's conversion

## Example with MCP Server

When using these queries with the MCP server:

```python
# In Claude with MCP
"query_overpass": {
  "query": "way[highway=unclassified]",
  "bbox": [51.5, -0.13, 51.51, -0.12]
}
```

The server automatically:
- Adds bbox prefix
- Ensures output format
- Converts to GeoJSON
- Handles errors gracefully