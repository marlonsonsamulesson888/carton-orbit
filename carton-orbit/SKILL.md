---
name: carton-orbit
description: Render a closed packaging model from Blender as a horizontal orbit followed by a vertical orbit in a 1080p MP4. Use for carton review videos where the front, sides, back, lid and underside need to be shown.
---

Use the approved textured Blender scene. Establish the model center, size, upright axis and front direction from the actual geometry. The renderer expects Z up and front facing -Y. Choose the orthographic width so the full carton stays within the 16:9 frame.

Compare rendered front, side, back, top and bottom frames against the approved artwork. Fix mirrored artwork on its UVs. Use camera roll for upside-down presentation when the artwork itself is placed correctly. Keep source artwork and Blender files read-only and write to a fresh output directory.

Run scripts/render.py with Blender in background mode as shown in the repository README. Then encode the numbered frames at 24 fps and decode the full result. Inspect the top and bottom keyframes before handing off. This workflow presents a closed carton and does not validate its structure.

