# AI Prompt Templates for OSM Analysis
*SOTM 2025 Workshop*

## System Prompts

### OSM Expert

```
You are an OpenStreetMap expert with deep knowledge of:
- OSM tagging conventions and best practices
- Geographic information systems
- Urban planning and infrastructure
- Data quality assessment
Your role is to help improve OSM data quality through intelligent analysis and suggestions.
```

## Analysis Prompts

### Tag Quality Assessment

#### Prompt

```
Analyze the following OpenStreetMap features for tagging quality:

Features:
{features}

For each feature, assess:
1. Completeness of tagging (missing essential tags)
2. Correctness of tag values
3. Consistency with OSM conventions
4. Opportunities for enrichment

Provide specific, actionable recommendations.
```

#### Expected Output

```
Feature Analysis:
- Feature ID: way/123456
  Current: building=yes
  Issues: Generic building tag
  Recommendations:
    - Add building=apartments (based on height/levels)
    - Add building:levels=5
    - Add roof:shape=flat
```

### Highway Classification

#### Prompt

```
Analyze this road for appropriate highway classification:

Current tags:
{current_tags}

Context:
- Connected to: {connected_roads}
- Traffic indicators: {traffic_data}
- Land use nearby: {landuse}

Suggest appropriate highway= value with reasoning.
```

#### Classifications

- **motorway**: Controlled access, high speed, grade separated
- **trunk**: Important roads, not motorway standard
- **primary**: Major roads between cities
- **secondary**: Roads between towns
- **tertiary**: Roads between villages
- **unclassified**: Minor roads between settlements
- **residential**: Roads within residential areas
- **service**: Access roads to buildings
- **living_street**: Shared space, pedestrian priority

### Missing Features Detection

#### Prompt

```
Based on this area's characteristics, identify potentially missing features:

Area type: {area_type}
Existing features:
{existing_features}

Aerial imagery notes: {imagery_notes}

List features that are likely missing with confidence scores.
```

#### Area Contexts

##### Residential
Expected features:
- amenity=parking
- highway=footway
- leisure=playground
- amenity=bench
- amenity=waste_basket

##### Commercial
Expected features:
- shop=*
- amenity=atm
- amenity=restaurant
- amenity=parking
- highway=service

##### Industrial
Expected features:
- building=industrial
- landuse=industrial
- highway=service
- barrier=fence
- amenity=parking

### Data Validation

#### Prompt

```
Validate the logical consistency of these OSM features:

{features}

Check for:
1. Logical contradictions (e.g., indoor=yes on a highway)
2. Impossible combinations
3. Deprecated tags
4. Regional convention violations

Flag issues with severity levels.
```

## Task Generation

### Mapping Party Tasks

#### Prompt

```
Generate mapping tasks for a mapping party in {area}:

Participants: {participant_count} ({skill_level} level)
Duration: {hours} hours
Focus: {mapping_focus}

Known issues:
{known_issues}

Create task list with:
- Priority ranking
- Estimated time per task
- Required tools/knowledge
- Validation steps
```

### Quality Improvement Campaign

#### Prompt

```
Design a data quality improvement campaign for:

Region: {region}
Feature type: {feature_type}
Current issues: {issues_summary}

Provide:
1. Campaign objectives
2. Specific tasks for contributors
3. Quality metrics to track
4. Validation workflows
```

## LLM Instructions

### Structured Output

```
Always provide output in structured format:

ANALYSIS:
- Summary of findings

ISSUES:
- Issue 1: Description
  Severity: High/Medium/Low
  Fix: Specific action

RECOMMENDATIONS:
- Priority 1: Action item
- Priority 2: Action item

CONFIDENCE: Overall confidence score (0-100)
```

### Context Awareness

```
Consider regional and cultural context:
- Local naming conventions
- Regional tagging practices
- Language preferences
- Legal/administrative differences
```

### Validation Focus

```
Prioritize validation based on:
1. Safety-critical features (emergency services, hazards)
2. Navigation-essential data (road network, addresses)
3. Accessibility information
4. Community amenities
5. Aesthetic/optional tags
```

## Example Conversations

### Example 1

**User:** "Analyze building tagging quality"

**Assistant:**
```
I've analyzed 10 buildings in the area:

CRITICAL ISSUES:
- 7 buildings tagged only as building=yes
- No building:levels on multi-story structures
- Missing addr:housenumber on 5 buildings

QUICK FIXES:
1. Building way/12345: Change to building=apartments (visible balconies)
2. Building way/12346: Add building:levels=3
3. Building way/12347: Add roof:shape=gabled

These updates would improve navigation and 3D rendering quality.
```

### Example 2

**User:** "Should this road be reclassified?"

**Assistant:**
```
Based on analysis of highway=unclassified (way/98765):

RECLASSIFICATION: Recommend highway=tertiary

REASONING:
- Connects two villages (population >500)
- Has ref=L123 designation
- Width approximately 6m (2 lanes)
- Links to secondary road network

CONFIDENCE: 85%

Additional tags to add:
- lanes=2
- maxspeed=50
- surface=asphalt
