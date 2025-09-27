# OSM MCP Server Workshop - Presenter's Guide 🎯

## 🕐 60-Minute Workshop Agenda

| Time | Duration | Section | Activities | Materials Needed |
|------|----------|---------|------------|------------------|
| **0:00-0:05** | 5 min | Welcome | Introductions, Workshop goals | Slides |
| **0:05-0:15** | 10 min | Concept Introduction | What is MCP, OSM, AI integration | Demo ready |
| **0:15-0:25** | 10 min | Setup & Configuration | Get everyone running | Pre-tested setup |
| **0:25-0:35** | 10 min | Basic Queries | First successful queries | Example list |
| **0:35-0:45** | 10 min | Data Quality & Tasks | Finding issues, creating tasks | Quality examples |
| **0:45-0:55** | 10 min | Disaster Response | Emergency mapping tools | Disaster scenarios |
| **0:55-1:00** | 5 min | Q&A & Wrap-up | Resources, next steps | Resource list |

---

## 🎬 Pre-Workshop Setup (30 minutes before)

### Technical Checklist
- [ ] Test all demo queries work
- [ ] Verify internet connectivity (Overpass API)
- [ ] Have backup queries ready (saved results)
- [ ] Test screen sharing/projector
- [ ] Prepare backup laptops with setup complete

### File Distribution
Share these files with participants:
- `WORKSHOP_DOCUMENTATION.md` - Main guide
- `BEGINNER_QUICK_START.md` - Setup instructions
- `EXAMPLES_AND_OUTPUTS.md` - Reference examples
- `osm_mcp_server.py` - Main server file
- `osm_disaster_tools.py` - Disaster tools
- `cline_mcp_settings.json` - Configuration template

---

## 📋 Section-by-Section Guide

### Section 1: Welcome & Introductions (5 minutes)

**Opening Script:**
> "Welcome to this workshop on AI-Powered OpenStreetMap Tools using Model Context Protocol. Today we'll learn how to use natural language to query, analyze, and improve OpenStreetMap data. By the end, you'll be able to ask an AI assistant to help you map and analyze geographic data."

**Quick Poll:**
- "Who has used OpenStreetMap before?"
- "Who has experience with Python?"
- "Who has worked with AI tools like ChatGPT?"

**Set Expectations:**
- Hands-on workshop
- Mix of beginner and advanced concepts
- Don't worry if you get stuck - we'll help

---

### Section 2: Concept Introduction (10 minutes)

**Key Concepts to Cover:**

#### What is OpenStreetMap? - 1
- Free, editable map of the world
- Used by millions of apps and organizations
- Community-driven like Wikipedia
- Critical for humanitarian response

**Demo:** Show OSM.org, zoom to local area, show edit history

#### What is Model Context Protocol (MCP)? - 5
- Why use MCPs? - 2 
- Bridge between AI and external tools(DBs{postgresql}, APIs{overpass,weather},) - 2 

#### What are AI Agents?
- Lets AI "do things" instead of just "say things" - 2

**Analogy:** "Like giving the AI 'hands' to work with tools"

#### How They Work Together
```
You say: "Find hospitals near me"
↓
AI understands intent
↓
MCP calls OSM tool
↓
Returns structured data
↓
AI presents results clearly
```

**Live Demo:** Show one successful query to build excitement

---

### Section 3: Setup & Configuration (10 minutes)

**Strategy:** Have helpers move around the room

**For Different Skill Levels:**

#### Beginners (Direct them to BEGINNER_QUICK_START.md)
1. Check Python version
2. Install Cline in VS Code
3. Copy configuration file
4. Test with simple query

#### Intermediate/Advanced
1. Review technical architecture
2. Explore server code structure
3. Understand tool registration
4. Look at Overpass query generation

**Common Issues & Solutions:**
- **Path problems**: Help with absolute paths in config
- **Permission errors**: Install with --user flag
- **VS Code issues**: Restart VS Code after installing Cline
- **Connection problems**: Test with test_overpass_simple.py

**Success Check:** Everyone gets "✓ Success!" from a simple test

---

### Section 4: Basic Queries (10 minutes)

**Progressive Examples:**

#### Level 1: Simple Discovery
```
"Use OSM MCP to find restaurants in bbox [17.4, 78.4, 17.45, 78.45]"
```
**Expected:** List of restaurants with names and cuisines

#### Level 2: Specific Queries
```
"Use OSM MCP to find schools in my neighborhood"
```
**Expected:** Educational facilities with details

#### Level 3: Analysis
```
"Use OSM MCP to find roads without names"
```
**Expected:** Data quality issues identified

**Teaching Moments:**
- Explain bounding box coordinates
- Show how to get coordinates from OpenStreetMap.org
- Discuss query response interpretation
- Point out data quality insights

**Encourage Experimentation:**
"Try changing the area or feature type - what do you discover about your local area?"

---

### Section 5: Data Quality & Mapping Tasks (10 minutes)

**Focus:** Show how AI helps identify and fix mapping issues

#### Data Quality Analysis
```
"Use OSM MCP to analyze building completeness in my area"
```

**Discussion Points:**
- Why data quality matters
- Common mapping issues
- How to prioritize improvements

#### Task Generation
```
"Use OSM MCP to create a mapping task for beginners"
```

**Show Output:**
- Structured improvement suggestions
- Time estimates
- Step-by-step instructions
- Validation checklist

**Real-World Connection:**
"This helps coordinate group mapping efforts and ensures consistent quality improvements."

---

### Section 6: Disaster Response Tools (10 minutes)

**Context Setting:**
"OSM plays critical role in disaster response - these tools help emergency mappers work more effectively."

#### Emergency Facility Mapping
```
"Use OSM MCP to find emergency facilities in earthquake zone [bbox]"
```

**Show Results:**
- Hospitals with capacity
- Fire and police stations
- Shelters and water sources
- Missing critical infrastructure

#### Damage Assessment
```
"Use OSM MCP to generate rapid damage assessment for flood"
```

**Discuss:**
- Mapping priorities during disasters
- HOT Tasking Manager integration
- Coordination with response teams

#### Real Impact Story
Share example: "During [recent disaster], OSM volunteers mapped X hospitals and Y evacuation routes in Z hours, helping coordinate response for thousands of people."

**Ethical Note:** Only use these tools for real emergencies or authorized training

---

### Section 7: Q&A & Wrap-up (5 minutes)

**Common Questions & Answers:**

**Q: "Can I use this for commercial purposes?"**
A: OSM data is free, but respect the ODbL license and contribute back improvements.

**Q: "How accurate is the AI analysis?"**
A: AI provides good starting points, but always verify with ground truth before making changes.

**Q: "What if I break something in OSM?"**
A: Don't worry! OSM has version history. Start with small edits and ask experienced mappers for help.

**Q: "How do I contribute back to this project?"**
A: Report bugs, suggest improvements, share your use cases, help with documentation.

#### Next Steps for Participants:
1. **Start Small:** Map your immediate neighborhood
2. **Join Community:** Find local OSM groups
3. **Practice Regularly:** Try different types of queries
4. **Share Knowledge:** Teach others what you learned
5. **Stay Updated:** Follow OSM and MCP developments

#### Resources to Share:
- LearnOSM.org - Tutorials for beginners
- community.openstreetmap.org - Help forum
- HOT Tasking Manager - Organized mapping projects
- Local OSM meetups and mapping parties

---

## 🎯 Key Learning Objectives

By the end, participants should be able to:
- [ ] Execute basic OSM queries through natural language
- [ ] Identify data quality issues in their area
- [ ] Generate structured mapping tasks
- [ ] Understand disaster response mapping workflows
- [ ] Configure and troubleshoot the MCP setup
- [ ] Know where to find help and continue learning

---

## 🛠 Troubleshooting During Workshop

### Technical Issues

#### "MCP Server Not Found"
1. Check file paths in configuration
2. Verify Python installation
3. Try absolute paths instead of relative
4. Restart VS Code

#### "Query Failed" or "No Results"
1. Check internet connection
2. Verify bounding box coordinates
3. Try smaller area or different feature type
4. Use backup saved examples

#### "Timeout Errors"
1. Increase timeout in settings to 300
2. Try smaller queries
3. Switch to Claude instead of Ollama
4. Use cached results for demo

### Participant Management

#### Mixed Skill Levels
- Pair experienced participants with beginners
- Have advanced exercises ready
- Direct people to appropriate documentation sections
- Use helpers to provide individual support

#### Time Management
- Have shortened versions of each section ready
- Skip deep technical details if running behind
- Focus on hands-on success over theory
- Save advanced topics for end if time permits

---

## 📊 Workshop Assessment

### Quick Success Metrics:
- [ ] % of participants who successfully run a query
- [ ] Number of questions about extending the system
- [ ] Engagement level during disaster response section
- [ ] Interest in continuing to use OSM

### Follow-up Survey Questions:
1. Would you recommend this workshop? (1-10)
2. What was most valuable?
3. What would you change?
4. Will you continue using OSM tools?
5. Any specific use cases you want to explore?

---

## 🎨 Presentation Tips

### Engaging Delivery:
- **Start with a Hook:** Show real disaster response impact
- **Use Local Examples:** Queries in participants' city
- **Interactive Polls:** Keep audience engaged
- **Live Coding:** Show actual queries working
- **Success Stories:** Share mapping impact examples

### Managing Energy:
- **Vary Pace:** Mix explanation with hands-on time
- **Check Understanding:** Ask "Any questions so far?"
- **Celebrate Success:** "Great! Everyone got results!"
- **Handle Problems Positively:** "That's a great learning opportunity"

### Backup Plans:
- **Internet Issues:** Have screenshot examples ready
- **Technical Failures:** Use participant screens for demo
- **Time Constraints:** Focus on core workflows
- **Mixed Attendance:** Adapt complexity on the fly

---

## 📋 Pre-Flight Checklist

**Day Before:**
- [ ] Test all example queries
- [ ] Verify Overpass API responsiveness
- [ ] Prepare backup materials
- [ ] Charge all devices
- [ ] Test presentation setup

**Day Of:**
- [ ] Arrive 30 minutes early
- [ ] Test internet and projection
- [ ] Set up helper stations
- [ ] Distribute materials
- [ ] Test microphone/audio
- [ ] Have emergency contact info ready

**Materials Needed:**
- [ ] Laptops with setup complete (backup)
- [ ] USB drives with all files
- [ ] Printed quick reference sheets
- [ ] Extension cords/power strips
- [ ] Name tags and markers
- [ ] Feedback forms
- [ ] Business cards/contact info

---

## 🌟 Making It Memorable

### Workshop Swag Ideas:
- Stickers with OSM logo and MCP
- Printed quick reference cards
- Local area maps showing OSM improvements
- QR codes linking to resources

### Follow-up Engagement:
- Create WhatsApp/Discord group for participants
- Schedule follow-up "mapping party" in 2 weeks
- Share recording of session (if permitted)
- Send curated list of beginner mapping tasks

### Success Stories:
Keep examples ready of:
- Disaster response impact
- Local mapping improvements
- Community mapping projects
- Career opportunities in geospatial tech

---

## 🎭 Adaptation for Different Audiences

### For Technical Audience:
- Focus more on architecture and extensibility
- Show code structure and customization
- Discuss performance optimization
- Cover integration with other GIS tools

### For Humanitarian Audience:
- Emphasize disaster response capabilities
- Show HOT Tasking Manager integration
- Discuss coordination workflows
- Share impact stories from recent disasters

### For Beginners:
- Focus on simple, successful queries
- Explain OSM concepts thoroughly
- Use local, familiar examples
- Emphasize community and contribution

### For Mixed Audience:
- Layer information (basic → advanced)
- Provide different activity levels
- Use peer teaching opportunities
- Have breakout sessions if needed

---

## 📞 Emergency Contacts

**During Workshop:**
- Technical Support: [Your contact]
- OSM Community: community.openstreetmap.org
- HOT Support: hot-disaster@openstreetmap.org

**Post-Workshop:**
- Follow-up Questions: [Your email]
- Local OSM Groups: [Local contacts]
- Continued Learning: learnosm.org

---

**Remember:** The goal is not just to teach the tool, but to inspire ongoing participation in the OpenStreetMap community! 🗺️

---

*Presenter Guide v1.0 - Last Updated: 2025-09-18*