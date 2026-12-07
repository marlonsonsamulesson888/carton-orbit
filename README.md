# Carton Orbit

[中文使用说明](README.zh-CN.md)

An MIT-licensed Codex skill for closed-carton review videos: six seconds of horizontal orbit, then six seconds of vertical orbit. No opening or closing animation. Output: 1920×1080, 24fps, 288 frames / 12 seconds.

## Windows one-command workflow

Requires PowerShell 7+, Blender (tested with 4.5 LTS), and FFmpeg with libx264. Copy `carton-orbit` into your Codex skills directory, or use it directly from this checkout. Prepare an approved closed textured scene with Z up, front -Y, and an active orthographic camera. Only the carton should be visible to rendering. Pack linked textures beforehand; the wrapper does not modify or save the model.

```powershell
pwsh -File ./carton-orbit/scripts/Run.ps1 -Model 'C:/work/approved-box.blend' -Artwork 'C:/work/approved-artwork.ai' -Output 'C:/work/new-review' -Blender 'C:/Program Files/Blender Foundation/Blender 4.5/blender.exe' -FFmpeg 'C:/tools/ffmpeg.exe'
```

Executable names default to `blender` and `ffmpeg` on PATH. `-Artwork` is optional and is hashed for source protection, not imported or interpreted. `-TopRoll` and `-BottomRoll` default to 0 degrees; choose per scene.

The command frames automatically, verifies fixed carton geometry for all 288 renders, checks continuous frame files, encodes and fully decodes the video, and verifies unchanged input hashes. Existing output folders are rejected. Review `顶盖核对.png` and `底面核对.png` against the approved artwork before renaming `待核对_1080p.mp4` for delivery. The initial verification status deliberately remains `awaiting_visual_review`.

Hashes and decoding cannot detect upside-down or mirrored text. Fix UV mirroring in a model copy; camera roll only changes the viewing direction. Fixed geometry does not prove a physically closed, collision-free carton.

## Manual rendering (other platforms)

Supply the fresh frame directory, center XYZ, orthographic width in scene units, and top/bottom roll in degrees:

```sh
blender -b --disable-autoexec carton.blend --python-exit-code 1 -P carton-orbit/scripts/render.py -- frames 0 0 0.145 0.78 0 0
ffmpeg -n -framerate 24 -start_number 0 -i frames/frame_%04d.png -c:v libx264 -pix_fmt yuv420p -movflags +faststart review.mp4
ffmpeg -v error -xerror -i review.mp4 -f null -
```

Review frame 0180 for the lid and 0252 for the underside. The manual path requires you to handle equivalent source, frame, and geometry checks yourself.

## Privacy and license

MIT applies to this repository's code and documentation; Blender and FFmpeg retain their own licenses. No network upload is performed by these scripts. Keep customer artwork, models, textures, videos, and generated reports outside the repository. The old bundled ZIP has been removed to avoid distributing a stale skill; use GitHub's **Code → Download ZIP** or clone the repository instead.
