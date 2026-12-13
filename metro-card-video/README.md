# How does a metro card actually work? (Episode 01)
Code-driven 1080x1920 / 30fps / 45s explainer.
- `scene.html` – whole animation as a pure function of time (canvas 2D + pseudo-3D)
- `render.js` – Playwright frame renderer (`node render.js <dir> --workers 4`)
- `tts.py` – Kokoro voiceover lines; `audio.py` – procedural music + SFX + mix
- Encode: `ffmpeg -framerate 30 -i frames/f_%05d.png -i audio.wav -c:v libx264 -b:v 62M -pix_fmt yuv420p -c:a aac -b:a 320k out.mp4`
Fare values (₹500 / ₹60 / ₹440) are illustrative only.
