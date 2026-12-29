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
- Sales, newest (draft 3, user liked it): ARS logo on top, a running rupee counter with the chart under it, rupee notes rain down. The counter never stops on a figure, because no real sales number is known. Notes stay off the logo and the counter.
- "We get / Greater / Sales" (draft 4, waiting for the user's view): speaker not shown, three 3D words slam in one by one, shaky hand-held camera, notes fall on the last word. Modelled on the user's Mangzo reel from memory of their description; the reel itself was not seen.
- Graphics above the speaker's head: once, at the start. After that use full-screen b-roll.
- Lists (Technical, Manpower, Gifts): ARS on top, a branch runs down, the camera follows it one by one, items multiply. No speaker.
- No steel rods as a chart, no characters. Motion graphics only.
- Editing happens in chat with code, not in Invideo.

## Wall behind the speaker (decided by the user)
- No green grade and no blur. Keep the real room, the AYYA wall logo must be clearly visible.
- `mkD.py` does this. Words on the bright wall are dark teal / orange, not white.
- To do for the next clip: place the frame without the 232 px downward shift in full shots (the top edge gets stretched), and keep big words off the wall logo.

## Files
`mkF.py` builds the current draft (it runs `mkA`, `mkC`, `mkE` in turn), `mixF.py` its sound. `sales.js` holds the unused 3D bar and donut versions.

## Would improve the next version
- Original ARS and AYYA logo files (PNG or SVG). The draft uses logos rebuilt from a 300 px image.
- Real photos: dealer shop, godown, ARS team, gifts.
- The music bed the user wants. The draft has voice and effects only.
