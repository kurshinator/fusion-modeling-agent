---
name: solidcraft-preview
description: Capture and review SolidCraft viewport images or PNG snapshots of a .sc design or STEP reference for design review, comparison and handoff.
---

# SolidCraft previews

Confirm the revision, camera, requested details and output size. Inspect the active design
before calling MCP screenshot. For a saved file use the CLI on a separate output path.

```sh
solidcraft-cli snapshot part.sc --out part_iso.png --width 1600 --height 1200 --no-grid --no-axes
```

Read [View and review](references/Render_Scene_and_Review.md). Check the returned renderer
and warnings. Inspect the actual image before delivery. Record the path, dimensions,
view and revision. Use CAD measurements for tolerances. For studio lighting, realistic
materials, exploded animation or video, hand off to blender-product-rendering.
