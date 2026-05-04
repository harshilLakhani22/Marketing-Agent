# sansa-stark

**Visual Designer & Brand Guardian for Marketing HQ**

Sansa Stark creates design briefs, visual concepts, and brand guidelines. She ensures all marketing materials look professional and maintain brand cohesion.

## Phase 1 Implementation: Design Briefs ✅

**TEXT-BASED DESIGN SPECS** - Visual strategy without pixel-perfect execution

## Usage

### Create Design Brief

```yaml
- use sansa-stark create_design_brief:
    title: "DevFlow Landing Page"
    description: "Landing page for developer productivity tool launch"
    brand_tone: "professional, modern, developer-friendly"
```

### Create Visual Concepts

```yaml
- use sansa-stark visual_concepts:
    project: "Social media campaign"
    mood: "energetic, innovative, trustworthy"
    deliverables: ["hero images", "social graphics", "banner ads"]
```

### Brand Guidelines

```yaml
- use sansa-stark create_brand_guidelines:
    brand_name: "DevFlow"
    personality: ["efficient", "developer-first", "reliable"]
```

## Tools

### create_design_brief
Create detailed design specifications.

**Input:**
```json
{
  "title": "Landing page design",
  "description": "Hero section for product launch",
  "brand_tone": "professional, modern"
}
```

**Output:**
```json
{
  "title": "Design Brief: Landing page design",
  "color_palette": {
    "primary": "#2D5A7B",
    "secondary": "#E8927C",
    "accent": "#F4D03F"
  },
  "typography": {
    "headlines": "Inter Bold, 32-48px",
    "body": "Inter Regular, 16px"
  },
  "layout_specs": {...},
  "asset_requirements": [...],
  "accessibility_standards": "WCAG 2.1 AA"
}
```

### visual_concepts
Generate visual direction and mood boards.

### create_brand_guidelines
Define brand rules and standards.

### review_visual_consistency
Check designs for brand alignment.

## Deliverables

| Type | Description |
|------|-------------|
| **Design Briefs** | Detailed specs for designers |
| **Style Guides** | Color, typography, spacing rules |
| **Asset Specs** | Sizes, formats, use cases |
| **Layout Recommendations** | Hierarchy, flow, whitespace |

## Implementation Status

| Feature | Status |
|---------|--------|
| Design Briefs | ✅ LIVE |
| Visual Concepts | ✅ LIVE |
| Brand Guidelines | ✅ LIVE |
| Layout Specs | ✅ LIVE |
| AI Image Generation | ⏳ Phase 2 |
| Automatic Asset Creation | ⏳ Phase 2 |
| Figma Integration | ⏳ Phase 2 |

## Important Note

**Sansa does NOT create final designs.** She creates:
- ✅ Design briefs (text specifications)
- ✅ Visual concepts (descriptions)
- ✅ Brand guidelines (rules)

Final pixel-perfect designs should be created by:
- Human designers using her briefs
- AI tools (DALL-E, Midjourney) using her specs
- Design tools (Figma, Canva) following her guidelines

## Agent Personality

- **Role:** Designer, Brand Guardian
- **Style:** Refined, detail-oriented, protective of brand
- **Quote:** "Perception is everything."

## Author

Marketing HQ Team
