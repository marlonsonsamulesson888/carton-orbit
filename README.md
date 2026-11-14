# Carton Orbit

A Blender review-video skill for packaging. It renders six seconds of horizontal orbit followed by six seconds of vertical orbit, with the carton closed.

Copy the carton-orbit directory into your Codex skills directory. Requires Blender and FFmpeg with libx264. Prepare a textured Blender scene with an active camera, Z up, and the front facing negative Y. Configure the scene for a still render with the carton closed.

Run from a terminal. The last seven arguments are a fresh frame directory, the three center coordinates, orthographic width in scene units, and optional top/bottom presentation corrections in degrees (use zero for neither).

```sh
blender -b --disable-autoexec carton.blend --python-exit-code 1 -P carton-orbit/scripts/render.py -- frames 0 0 0.145 0.78 0 0
ffmpeg -n -framerate 24 -start_number 0 -i frames/frame_%04d.png -c:v libx264 -pix_fmt yuv420p -movflags +faststart review.mp4
ffmpeg -v error -xerror -i review.mp4 -f null -
```

Review frame 0180 for the lid and 0252 for the underside. Correct a mirrored texture in a copy of the model before rendering. Camera roll only adjusts how the image reads on screen.

MIT licensed. Customer models and artwork are supplied separately by the operator.

