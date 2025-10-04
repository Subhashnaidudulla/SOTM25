# OSM Disaster Response Tools - User Guide

## Quick Start for Emergency Mappers

This guide helps OSM contributors respond effectively during disasters using the MCP server's specialized tools.

## 🚨 Available Disaster Response Tools

### 1. **Find Emergency Facilities**
Quickly locate critical infrastructure in affected areas.

**Example Commands for Cline:**
```
"Use OSM MCP to find all emergency facilities in the earthquake zone [17.2,78.3,17.6,78.6]"

"Find medical facilities and shelters in flood-affected Hyderabad"

"Locate water sources for disaster relief in bbox [17.2,78.3,17.6,78.6]"
```

**Facility Types:**
- `medical` - Hospitals, clinics, healthcare centers
- `shelter` - Emergency shelters, evacuation centers, community halls
- `water` - Drinking water points, wells, tanks
- `emergency_services` - Fire stations, police, emergency response
- `all` - All emergency facilities

### 2. **Assess Road Damage**
Identify roads requiring damage assessment after disasters.

**Example Commands:**
```
"Assess road damage in cyclone area, before: 2025-01-15, after: 2025-01-18"

"Find potentially damaged roads after earthquake in Hyderabad region"

"Identify blocked evacuation routes after flooding"
```

**Key Tags to Add:**
- `impassable=yes/no`
- `flood_prone=yes`
- `damaged=yes` + `damage:date=2025-01-18`
- `smoothness=very_bad/impassable`
- `temporary:access=no`

### 3. **Identify Evacuation Routes**
Map and validate evacuation paths for emergency planning.

**Example Commands:**
```
"Identify evacuation routes from flood zone [17.2,78.3,17.6,78.6]"

"Find safe evacuation paths avoiding bridges and low areas"

"Map primary evacuation routes to emergency shelters"
```

**Route Priorities:**
- Wide roads with multiple lanes
- Elevated roads avoiding flood zones
- Direct routes to shelters/safe zones
- Alternative routes if primary blocked

### 4. **Rapid Damage Assessment**
Generate mapping priorities based on disaster type.

**Example Commands:**
```
"Generate rapid damage assessment for earthquake in Hyderabad"

"Create flood damage mapping tasks for affected region"

"Prioritize cyclone damage assessment tasks"
```

**Disaster Types:**
- `earthquake` - Building collapse, infrastructure damage
- `flood` - Inundation areas, blocked roads, affected buildings
- `cyclone` - Wind damage, debris, power infrastructure
- `wildfire` - Burned areas, evacuation zones, firebreaks
- `landslide` - Blocked roads, unstable slopes, affected buildings

### 5. **Identify Missing Critical Infrastructure**
Find unmapped emergency facilities crucial for response.

**Example Commands:**
```
"Identify missing critical infrastructure for earthquake response"

"Find unmapped helipads and assembly points in disaster area"

"Locate missing water sources and communication towers"
```

**Critical Features:**
- Helipads (look for 'H' markings)
- Assembly points (schools, parks)
- Water sources (wells, tanks, springs)
- Communication towers

### 6. **Generate HOT Tasking Manager Project**
Create coordinated mapping projects for humanitarian response.

**Example Commands:**
```
"Generate HOT project for Nepal earthquake response, hashtag #NepalEarthquake2025"

"Create tasking manager project for Chennai floods mapping"

"Setup coordinated mapping for wildfire response in California"
```

### 7. **Generate Situation Report**
Create standardized reports for coordination.

**Example Commands:**
```
"Generate situation report for current mapping progress"

"Create sitrep with 150 buildings mapped, 25km roads assessed"

"Generate coordination report for disaster response team"
```

## 📋 Mapping Priorities by Disaster Type

### Earthquake Response
1. **Immediate (0-24 hours)**
   - Hospitals and medical facilities
   - Collapsed buildings
   - Blocked roads and bridges
   - Emergency assembly points

2. **Short-term (24-72 hours)**
   - Shelters and IDP camps
   - Water sources
   - Helicopter landing zones
   - Damage extent mapping

### Flood Response
1. **Immediate (0-24 hours)**
   - Evacuation routes (elevated)
   - Emergency shelters
   - Flooded areas extent
   - Blocked roads/bridges

2. **Short-term (24-72 hours)**
   - Clean water sources
   - Medical facilities status
   - Power infrastructure
   - Relief distribution points

### Cyclone/Hurricane Response
1. **Immediate (0-24 hours)**
   - Emergency shelters
   - Medical facilities
   - Debris-blocked roads
   - Power line damage

2. **Short-term (24-72 hours)**
   - Building damage assessment
   - Communication infrastructure
   - Water contamination risks
   - Supply distribution routes

## 🏷️ Essential Emergency Tags

### Building Status
```
building:condition=collapsed/damaged/intact
damage:date=2025-01-18
earthquake:damage=yes
roof:damaged=yes
operational_status=closed/reduced/normal
```

### Road Status
```
impassable=yes/no
blocked=debris/flood/landslide
temporary:access=emergency_only
flood_prone=yes
surface:condition=destroyed/damaged/passable
```

### Facility Status
```
operational_status=operational/closed/damaged
capacity:beds=50
capacity:persons=200
emergency=assembly_point
evacuation:center=yes
drinking_water=yes/no
```

### Temporal Tags
```
survey:date=2025-01-18
damage:date=2025-01-18
check_date=2025-01-18
source=survey;post-disaster imagery
```

## 🔄 Workflow for Emergency Mapping

### Phase 1: Initial Assessment (0-6 hours)
1. Run `find_emergency_facilities` to locate critical infrastructure
2. Use `rapid_damage_assessment` to prioritize mapping
3. Execute `identify_missing_critical` to find gaps

### Phase 2: Detailed Mapping (6-24 hours)
1. Map hospitals, schools, and shelters in detail
2. Assess and tag road conditions
3. Identify and mark evacuation routes
4. Document water sources

### Phase 3: Coordination (24-72 hours)
1. Generate HOT Tasking Manager project
2. Create situation reports
3. Validate ground-truth data
4. Update facility operational status

### Phase 4: Recovery Support (72+ hours)
1. Map temporary facilities
2. Document supply distribution points
3. Track infrastructure repairs
4. Update access routes

## 💡 Pro Tips for Disaster Mappers

### Imagery Comparison
- Always compare pre/post disaster imagery
- Look for: collapsed roofs, debris, flooding, road damage
- Note the imagery date in changeset comments

### Changeset Comments
```
#DisasterName response mapping
source=post-disaster imagery;ground survey
disaster:type=earthquake/flood/cyclone
```

### Quality Over Speed
- Better to map fewer features accurately
- Always add operational status when known
- Use `fixme=` tags for uncertain features

### Coordination
- Check for existing HOT projects before starting
- Use standard hashtags for changesets
- Join disaster-specific Slack/Discord channels
- Coordinate with local mappers when possible

## 📱 Mobile Mapping Apps

For ground surveys during disasters:
- **OsmAnd** - Offline maps and POI collection
- **StreetComplete** - Easy tag updates
- **Vespucci** - Advanced mobile editor
- **Maps.me** - Quick POI additions

## 🔗 Resources

- [HOT Tasking Manager](https://tasks.hotosm.org)
- [OSM Disaster Wiki](https://wiki.openstreetmap.org/wiki/Disaster_mapping)
- [Humanitarian OSM Team](https://www.hotosm.org)
- [LearnOSM Coordination](https://learnosm.org/en/coordination/)

## ⚡ Example: Earthquake Response Workflow

```bash
# Day 1 - Initial Assessment
"Find all emergency facilities in earthquake zone [17.2,78.3,17.6,78.6]"
"Identify missing critical infrastructure for earthquake"
"Generate rapid damage assessment for earthquake"

# Day 2 - Detailed Mapping
"Assess road damage, before: 2025-01-15, after: 2025-01-17"
"Identify evacuation routes to emergency shelters"
"Find buildings with collapse risk for immediate evacuation"

# Day 3 - Coordination
"Generate HOT project for earthquake response #CityNameEarthquake"
"Generate situation report with current mapping statistics"
"Create priority list for ground survey teams"
```

## 🚀 Quick Command Reference

| Task | Command Example |
|------|----------------|
| Find hospitals | "Find medical facilities in disaster area" |
| Check roads | "Assess road damage after earthquake" |
| Map shelters | "Find emergency shelters and capacity" |
| Water sources | "Locate drinking water points" |
| Evacuation | "Identify evacuation routes" |
| Damage assessment | "Rapid damage assessment for flood" |
| Missing features | "Find unmapped critical infrastructure" |
| HOT project | "Generate HOT tasking manager project" |
| Status report | "Generate situation report" |

## 📞 Emergency Contacts

When mapping, add these tags for emergency services:
```
emergency:phone=+91-xxx-xxx-xxxx
contact:emergency=yes
24/7=yes/no
operator=Red Cross/Government/NGO
```

---

**Remember:** Your mapping work saves lives. Every accurately mapped feature helps emergency responders reach those in need faster.

*Stay safe, map carefully, and coordinate with others!*