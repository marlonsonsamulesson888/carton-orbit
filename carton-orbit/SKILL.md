---
name: carton-orbit
description: Render an approved closed Blender carton as a horizontal orbit followed by a vertical orbit in a 1080p MP4, with top and underside review frames.
---

Use an approved textured Blender scene in its closed pose. Confirm the actual geometry uses Z up and front -Y, with an active orthographic camera. Only carton meshes should be visible to rendering; exclude floors and unrelated objects from the scene bounds. Keep source artwork and model unchanged, and use a fresh output directory.

On Windows PowerShell 7+, run the bundled `scripts/Run.ps1` with `-Model`, `-Output`, optional `-Artwork`, and optional executable paths `-Blender`/`-FFmpeg`. See [Chinese instructions](../README.zh-CN.md) in the repository, or `Get-Help scripts/Run.ps1` parameters. The wrapper automatically frames the mesh, calls `render.py`, checks all 288 geometry snapshots remain fixed, encodes 24fps 1920x1080 H.264, decodes the full video and compares input SHA256 hashes. It never saves the model or advances a folding timeline.

Review the actual front, sides, back, lid (frame 0180), and underside (frame 0252) against approved artwork. A fixed mesh is not proof of physical closure or collision safety. Decode and hash checks do not verify text. Correct mirrored artwork on UVs in a separate model copy; camera roll only changes presentation. Set `-TopRoll` and `-BottomRoll` per project, never from an unrelated box.

The output remains `待核对_1080p.mp4` with `awaiting_visual_review` until Codex or the operator actually views the rendered evidence. After review, write a local visual-review record identifying the reference, viewed frames and observations, then rename the video for delivery. If direction cannot be established, keep it unverified. Do not ask for intermediate confirmation when approved inputs and scope are already supplied.

For manual or non-Windows rendering, use `scripts/render.py` as documented in the repository README and perform equivalent source protection and review checks. This skill produces closed-carton review videos, not structural or production validation.
