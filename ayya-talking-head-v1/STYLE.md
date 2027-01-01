# AYYA talking head: edit style and rules (memory)

Status: **DRAFT**. Final only after the client approves.

## Who is who (for understanding only: never write "Distributor" or "Manufacturer" on screen)
- **ARS** = steel **manufacturer**. Technical people, manpower and gifts are ARS's.
- **AYYA Steel** = **distributor** of steel brands. It does not make steel.
- Order flow: customer asks -> dealer buys -> it comes from the distributor (AYYA).
- This clip: "We don't promote ARS, ARS promotes everyone." ARS creates the demand, so ARS sales come by themselves, and AYYA gets great sales too.

## Before any design
1. Read the full transcript and write down what the speaker means.
2. Only then choose animation and elements. Every element must show that meaning.

## Text and captions are different things
- **Text** = words that belong to an animation or element. Keep it.
- **Captions** = a separate department. The user adds them. Use only where needed.
- Do not repeat on a card what the text below already says.

## Style the user likes (version 1)
- three.js, 1080x1920 layout, 25 fps. Never use anything from the old rejected "version 2" (3D icon tiles). A new clip in this same style is what the user now calls version 2.
- Palette: cream, orange #FF7A1A, teal #072B2A / #0A5A54. Change only if the client asks.
- Playfair Display Bold for key words, Poppins for small text. Words come from blur and rise, no typewriter.
- Line icons draw themselves. The spoken card gets an orange ring, the others dim.
- Sales: ARS tile rides a rising line over a bar chart, "New order" chips push it up. Approved look.
- Sales, newest (draft 5): ARS logo on top, one whole number counts up smoothly and lands (shine, small star, same number large and faint behind), label under it, chart below, notes falling at the sides. The number is a marked sample until the client gives a real one.
- "We get / Greater / Sales" (draft 4, waiting for the user's view): speaker not shown, three 3D words slam in one by one, shaky hand-held camera, notes fall on the last word. Modelled on the user's Mangzo reel from memory of their description; the reel itself was not seen.
- Graphics above the speaker's head: once, at the start. After that use full-screen b-roll.
- Lists (Technical, Manpower, Gifts): ARS on top, a branch runs down, the camera follows it one by one. No speaker. No small icons around the card: the spoken card only glows and lifts a little.
- No steel rods as a chart, no characters. Motion graphics only.
- Editing happens in chat with code, not in Invideo.

## Rules added at draft 6
- No cross, no tick: they look childish. One card goes dim, the other lights up and lifts.
- One single word on a card or element (Technical, Manpower, Gifts). The rest is for captions.
- ARS logo: only "ARS", no "550D TMT BARS".
- Real-looking objects. TMT bars and rupee notes are rendered in Blender (`blender/`). The note is our own design, not a copy of a real one. Stock previews carry watermarks: never use them unlicensed.
- Placing an order: row with the product, a cursor clicks Order, it turns to Ordered.
- Quick previews: 480p is fine when the user asks to see it fast.

- B-roll background (draft 7): deep teal stage, warm light, fine dots, slow specks. No stripes.
- Motion: smooth curves and a smoothed camera path. Hold the full ARS branch long enough to read, then glide into the ARS card, which becomes the sales shot. No hard cut there.

## Draft 8: trial in the manner of render.rrush reel DhLYL_AT1T- (waiting for the user's view)
- Animation ideas only, our own palette, fonts and layout. Built by `mkJ.py` + `talk.js`, sound `mixJ.py`, props `blender/props.py`. Draft 7 (`mkI.py`) stays as it is.
- Speaker stays on screen. Real-looking props rise in front of him and he goes dim: TMT bundle, order row, customer-dealer-AYYA line that fills, gears, helmets, gifts, counter. A note covers the lens as the cut to the three words.
- Real wall, no blur. Warm or teal glow only at the bottom, never over his face.

## Reference: yo_creative_academy reel DhFcEglDS3w (user likes it)
- 13-16 s, four points: one glass icon tile behind the head at a time. It pops from the right, holds, slides up and out left while the next one comes. Smooth, motion blur, soft glow. Good for lists such as content, marketing, editing, delivery.
- 35-48 s, counter: cream panel drops in from the top (about a third of the frame) while the speaker moves down. The number counts 6, 92, 253, 300+ with ease in and out, lands, a light runs over it, a small star pops. Next number counts from the last one. Thin progress line under the panel.
- Camera: light zoom in on the speaker, then out again, about every 2 seconds. Whip with blur between sections.

## Wall behind the speaker (decided by the user)
- No green grade and no blur. Keep the real room, the AYYA wall logo must be clearly visible.
- `mkD.py` does this. Words on the bright wall are dark teal / orange, not white.
- To do for the next clip: place the frame without the 232 px downward shift in full shots (the top edge gets stretched), and keep big words off the wall logo.

## Files
`mkI.py` builds the current draft (it runs the earlier `mk*.py` in turn), `mixI.py` its sound. The sales number: `END`, `SUF`, `LABEL`, `SAMPLE` in `money.js`. Set `SAMPLE` to false only when the client gave a real number. `sales.js` holds the unused 3D bar and donut versions.

## Would improve the next version
- Original ARS and AYYA logo files (PNG or SVG). The draft uses logos rebuilt from a 300 px image.
- Real photos: dealer shop, godown, ARS team, gifts.
- The music bed the user wants. The draft has voice and effects only.
