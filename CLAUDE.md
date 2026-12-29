# S2S Media

For any AYYA video, read `ayya-talking-head-v1/STYLE.md` first: it holds the approved edit style, who AYYA and ARS are, and the text / caption rule.

## Which tool for which job (user's decision, 2026-12-29)

Pick per element, and keep the two kinds of source in separate folders.

- **HyperFrames** (npm `hyperframes`, HTML to MP4): text, name cards, captions, cards, charts, number counters, and any template reused across clients.
- **three.js + Blender**: 3D camera moves, motion blur, objects such as TMT bars, notes and products, and work around a cut-out speaker.
- One video may use both. Render the HyperFrames parts as clips, then join them with the 3D parts.
