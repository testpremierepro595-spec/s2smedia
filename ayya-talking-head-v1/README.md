# AYYA talking head, version 1 (three.js)

Source clip (not in git): `src.mp4` = C0166_1_2.mp4. Parts used: 19.62+4.84, 40.48+6.48, 68.40+9.20, 77.58+1.88 s, 25 fps.

1. Extract the parts to `raw/%d.png` (0-559), run `rvm.py` (cut-out) and `prep.py` (frames, matte, head track).
2. Put `ars.png` and `ayya.png` (transparent logos) in `pub/`.
3. `sh b.sh` applies the changes in `mk.py` and `sales.js` to `scenes_v1.js` and bundles.
4. `node run.mjs still 1.5,18.2 out` for stills, `K=2 node run.mjs video 0 590 fr` for 4K frames.
5. `mix.py` needs `voice.wav` and writes `mix.wav`.

`scenes_v1.js` is the approved version 1. `sales.js` holds the 3D bar chart and the donut chart.
