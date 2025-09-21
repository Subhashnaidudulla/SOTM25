# OSM MCP Server - Beginner's Quick Start Guide 🚀

## What is This?

This is an AI assistant that helps you work with OpenStreetMap (OSM) - the free, editable map of the world. You can ask it questions in plain English, and it will help you find and analyze map data.

---

## 🎯 Setup in 5 Minutes

### Step 1: Check Python
Open Terminal/Command Prompt and type:
```bash
python3 --version
```
You should see something like: `Python 3.9.0` (needs to be 3.8 or higher)

### Step 2: Install Requirements
```bash
pip install mcp requests
```

### Step 3: Get the Files
Download the workshop files to a folder called `SOTM25` on your Desktop.

### Step 4: Install Cline in VS Code
1. Open VS Code
2. Click Extensions icon (or press `Ctrl+Shift+X`)
3. Search for "Cline"
4. Click Install

### Step 5: Configure Cline
1. In VS Code, press `Ctrl+Shift+P`
2. Type "Preferences: Open User Settings (JSON)"
3. Add this configuration (update the path to match your system):

```json
{
  "cline.mcpServers": {
    "osm-assistant": {
      "command": "python3",
      "args": ["/Users/YOUR_USERNAME/Desktop/SOTM25/osm_mcp_server.py"],
      "timeout": 300
    }
  }
}
```

---

## 🗺️ Your First Map Query

### Open Cline
1. In VS Code, press `Ctrl+Shift+P`
2. Type "Cline: Open Chat"
3. Select it to open the Cline panel

### Try These Simple Commands

#### Find Restaurants
```
Use OSM MCP to find restaurants in bbox [17.4, 78.4, 17.45, 78.45]
```

**What you'll see:**
- A list of restaurants in that area
- Their names and cuisines (if tagged)
- Missing information that could be added

#### Find Schools
```
Use OSM MCP to find all schools near Hyderabad center
```

#### Check Data Quality
```
Use OSM MCP to find roads without names in my area
```

---

## 📍 Understanding Bounding Boxes

A bounding box (bbox) defines a rectangular area on the map:

```
[min_latitude, min_longitude, max_latitude, max_longitude]
```

### How to Get Your Bbox:

1. Go to [OpenStreetMap.org](https://openstreetmap.org)
2. Navigate to your area
3. Look at the URL - it shows coordinates
4. Or use [Bounding Box Tool](http://boundingbox.klokantech.com/)

### Example Bounding Boxes:

| City | Bounding Box |
|------|--------------|
| Hyderabad Center | `[17.35, 78.45, 17.40, 78.50]` |
| Delhi Center | `[28.61, 77.20, 77.25]` |
| Mumbai Center | `[19.07, 72.87, 19.10, 72.90]` |
| Small Neighborhood | `[17.40, 78.40, 17.41, 78.41]` |

---

## 🎯 10 Example Prompts to Try

### 1. Find Missing Data
```
Use OSM MCP to find buildings without proper tags in bbox [17.4, 78.4, 17.42, 78.42]
```

### 2. Analyze Amenities
```
Use OSM MCP to analyze what amenities are missing in my neighborhood
```

### 3. Find Healthcare
```
Use OSM MCP to find all hospitals and clinics in Hyderabad
```

### 4. Check Roads
```
Use OSM MCP to find unclassified highways that need classification
```

### 5. Emergency Facilities
```
Use OSM MCP to find emergency facilities like fire stations and police
```

### 6. Water Sources
```
Use OSM MCP to find drinking water points in the area
```

### 7. Public Transport
```
Use OSM MCP to find bus stops and train stations
```

### 8. Green Spaces
```
Use OSM MCP to find parks and gardens in my area
```

### 9. Create a Task
```
Use OSM MCP to create a mapping task for improving data in my area
```

### 10. Generate Report
```
Use OSM MCP to generate a quality report for mapping in Hyderabad
```

---

## 🚨 For Disaster Response

During emergencies, these tools help coordinate mapping:

### Find Emergency Resources
```
Use OSM MCP to find emergency facilities in disaster area [bbox]
```

### Assess Damage
```
Use OSM MCP to assess road damage after earthquake
```

### Plan Evacuation
```
Use OSM MCP to identify evacuation routes from flood zone
```

---

## ❓ Common Questions

### Q: What is OpenStreetMap?
**A:** It's like Wikipedia for maps - anyone can edit and improve it. It's free and used by many organizations for humanitarian work.

### Q: What is a bbox?
**A:** A bounding box - it defines a rectangular area on the map using coordinates.

### Q: Can I edit the map?
**A:** Yes! But first, create an account at [OpenStreetMap.org](https://openstreetmap.org) and learn the basics.

### Q: What's MCP?
**A:** Model Context Protocol - it lets AI assistants like Cline interact with external tools and data sources.

### Q: Is this free?
**A:** Yes! OpenStreetMap data is free and open source.

---

## 🔧 Troubleshooting

### "MCP server not found"
- Check your file path in the configuration
- Make sure the path uses forward slashes (/) or escaped backslashes (\\\\)

### "No results found"
- Try a larger bounding box
- Make sure the coordinates are correct (latitude between -90 and 90, longitude between -180 and 180)

### "Timeout error"
- The query might be too large - try a smaller area
- Check your internet connection

---

## 📚 Learn More

### Beginner Resources
- [LearnOSM.org](https://learnosm.org) - Step-by-step tutorials
- [OSM Beginners Guide](https://wiki.openstreetmap.org/wiki/Beginners%27_guide)
- [MapRoulette](https://maproulette.org) - Easy mapping tasks

### Video Tutorials
- Search "OpenStreetMap tutorial" on YouTube
- [HOT Training Videos](https://www.youtube.com/hotosm)

### Practice Areas
1. Start with your own neighborhood
2. Map your daily commute route
3. Add your favorite local shops and restaurants

---

## 🏁 Next Steps

1. **Practice**: Try all 10 example prompts
2. **Explore**: Change the bbox to your local area
3. **Learn**: Read about OSM tags and conventions
4. **Contribute**: Make your first edit on OpenStreetMap
5. **Join**: Find your local OSM community

---

## 💡 Tips for Success

- **Start Small**: Query small areas first (0.01 x 0.01 degrees)
- **Be Specific**: "restaurants" is better than "food places"
- **Check First**: Always verify data before editing
- **Ask Questions**: The OSM community is very helpful
- **Have Fun**: Mapping is rewarding and helps others!

---

## 🆘 Need Help?

- **Workshop Support**: Ask the instructor
- **OSM Forum**: [community.openstreetmap.org](https://community.openstreetmap.org)
- **OSM Wiki**: [wiki.openstreetmap.org](https://wiki.openstreetmap.org)
- **Local Community**: Find your local OSM group

---

**Remember:** Every edit you make to OpenStreetMap helps millions of people navigate the world better!

---

*Happy Mapping! You're now part of the global OSM community! 🌍*