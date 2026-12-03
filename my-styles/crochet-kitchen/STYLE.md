# Crochet Kitchen Stop-motion · 钩针厨房定格动画 · ครัวไหมพรมสต็อปโมชัน — Style Prompt

Made from a blank page; techniques from Brick Toy (`brick-toy`) in Lemo-Opuscar (stop-motion on a real tabletop, macro photography).
Default size: 1080×1920.

> Amigurumi crochet food and cookware on a real bamboo board, cooked by a real pair of hands, filmed straight down like a home-made stop-motion: the maker crocheted every piece, then moved and swapped them one photo at a time. Short food-ASMR clips: the hands bring each ingredient in from the bottom edge, do one cooking action after another, and the film ends on the finished dish held still. No words on screen, no smoke, no bubbles: only things you could crochet and move by hand, and the sounds of a kitchen.
> References (grammar only): overhead cooking Shorts (one locked top-down camera, hands from the bottom edge, every step shown); hand-made crochet-food stop-motion and amigurumi play food; macro product photos of yarn in soft daylight. Copy no channel, character, pattern, brand or music.

## 1. Essence, and what it is not

- **Crochet food, real everything else.** Food, pans, plates, utensils and the burner are amigurumi crochet with every stitch visible; the board, the counter, the light and the hands are real.
- **Home-made stop-motion.** Pieces move on twos (12 fps) and land a little off each time, as if nudged by a finger; a change of state (raw → cooked, whole → cut) is a **replacement**: one crocheted piece is swapped for another between two frames.
- **The maker's hands do the cooking.** Every action is done by the same pair of hands, sleeves on, entering from the bottom edge.
- **The dish is the ending.** The last shot is the finished food, held still for about two seconds.

Not a 3D render (no CG yarn, no smooth simulation), not a cartoon (no faces on food, no talking), not a recipe card (no text, no ingredient titles, no voice-over), not a magic transformation (no dissolves, sparkles, smoke, steam or bubbles: nothing that could not be crocheted and placed by hand).

## 2. Materials & rendering

**Everything is a photograph, moved by code** (rule). Pictures are generated stills (✦ below) composited in a Canvas 2D page:

- **Plates**: the empty set seen from straight above, 9:16, at least 1.1× the frame (1188×2112) so the camera can push in: the bamboo board on a white quartz counter, with the crochet cookware already in place (a pan on a burner, a plate). One plate per location; a new location is a hard cut.
- **Pieces**: each prop alone on flat pure green `#00FF00`, keyed with `demo/tools/key.py` (soft edge, green spill removed). Several small pieces on one sheet are split with `demo/tools/split.py`.
- **Hand poses**: one image per pose, **the prop already in the hand** (holding the egg, cracking it, holding the spatula), arm and sleeve running off the bottom edge. Never composite a hand onto a separate prop: the grip never reads.
- **Matching states**: the next state of a piece is an **edit** of the previous image (ChatGPT's own "Edit generated image": "keep the exact outline, size, position…") so the outlines line up when they are swapped. Same for a hand pose that changes only what it holds.
- **Shadows** are drawn in code (canvas shadow) from the plates' light, upper left: tight and dark for a piece on the board, longer and softer the higher it is (hands about 0.55 of the way up).
- **Hands must sit on the surface, never float** (rule; the user's note: hands looked "ลอยๆ"):
  - *Stitch scale*: size each hand image so the yarn of the prop it holds has about the same stitch size as the plate it touches. A macro close-up therefore needs big hands (≈0.95–1.0 world px per hand-image px on a 1188×2112 close plate, against ≈0.55 on a wide one).
  - *Contact*: while a hand presses (wiping, scrubbing, placing), drop its drop shadow to almost nothing (height ≈0.03) and draw a tight dark pool under the footprint of the cloth / brush / piece, pushed 14–20 world px away from the light (lower right), alpha ≈0.4–0.5, soft edge from 0.78 to 1.07 of the footprint radius. Keep its per-step nudge small (≈0.7 px) while it presses.
  - *Grade*: draw every hand through `ctx.filter = 'brightness(0.93) contrast(0.94) saturate(0.88) sepia(0.07)'` so it takes the plate's softer, warmer light.
  - *In the air in front of an eye-level room*: no cast shadow (it would land on things far behind it).

  ```js
  function contact(x, y, rx, ry, rot, a = .45) {      // world coords, footprint radii
    ctx.save();
    ctx.translate(OX + (x + 14) * Z, OY + (y + 20) * Z); ctx.rotate(rot); ctx.scale(1, ry / rx);
    const g = ctx.createRadialGradient(0, 0, rx * Z * .78, 0, 0, rx * Z * 1.07);
    g.addColorStop(0, `rgba(40,30,20,${a})`); g.addColorStop(1, 'rgba(40,30,20,0)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(0, 0, rx * Z * 1.07, 0, Math.PI * 2); ctx.fill();
    ctx.restore();
  }
  ```
- **The sleeve runs off frame**: the bottom rows of a hand image are stretched downward past the frame edge (`put(…, { ext })` in `demo/page/film.js`), so an arm is never cut by its image edge.
- **Two hands in one image** may be split down the middle of the image and moved apart separately (the crack).

### Image generation (✦)

**An image generator is required**: ChatGPT through Claude in Chrome (`core/assets/chatgpt_images.py`, TECHNIQUE.md §11) is the user's tool; another image app works the same way with our prompts and file names. Code never draws a stand-in for food, cookware or hands.

**Pipeline**, one ChatGPT chat per film (later images see the earlier ones, so the hand, sleeve, board and light stay the same):
1. The location plates (the first one sets board, counter and light; the next say "same counter, same board, same camera and daylight as the first image of this chat").
2. Each ingredient and tool on green, in its first state.
3. Each later state as an edit of the earlier one.
4. Hand poses on green: the first sets the hand and sleeve, the next say "the same hand and sleeve as the first hand image"; a pose that only changes what it holds is an edit of the earlier pose.
5. Count fingers and arms in every hand image (from the shoulders, not the hands); fix with an edit.
6. No text, letters or logos in any image.

- **Style suffix** (in `images.json`): *Handmade amigurumi crochet made of matte cotton yarn, every single-crochet stitch clearly visible, neat and cute, real macro product photograph, soft bright daylight from the upper left, true natural colours.*
- **Hands**: *Realistic adult hand with warm light-tan skin, short clean nails, natural relaxed pose, natural proportions; a plain oatmeal-beige knit sweater sleeve that runs straight off the bottom edge; exactly one arm, one hand, five fingers.*
- **Green**: *Background: flat solid pure green (#00FF00), completely empty, no shadow on the background.*

## 3. Colour logic

| Name | Value | Use |
|---|---|---|
| BOARD | light bamboo `#D9A766`–`#E8BD7E` | the ground of every shot |
| COUNTER | white quartz `#ECE8E2` | the frame's edges |
| COOKWARE | charcoal yarn `#3A3B40`, pale blue `#A9CBE3` | pans dark (food reads on them), plates light |
| FOOD | true colours, saturated | the dish must be named at a glance: egg white = bright white, yolk = deep orange, browned = golden-brown edges |
| HANDS | warm skin, oatmeal-beige sleeve `#D9C5AA` | the only non-crochet element that moves |

Neutral-warm grade, no colour cast; a soft warm vignette (about 22 % at the corners). Food colours never wash out: if a yolk or a tomato goes salmon, the image is wrong, not the grade.

## 4. Type & subtitles

**None.** No title, no captions, no ingredient labels, no end card, no watermark unless the user asks for one for a given channel. The dish is named by being recognisable.

## 5. Motion quality

- **Pieces on twos**: every moving thing steps at 12 fps (`q(t)`), with a fresh per-step nudge (≈±1.4 world px, ±0.3°) while it is being handled, and a smaller one (≈±0.5 px) while it rests.
- **Hands move bigger and rougher** than pieces (nudge ≈±2.6 px): enter on an ease-out, leave on an ease-in, always through the bottom edge.
- **Replacements are hard swaps** between two frames, never a cross-fade. A growing piece (an egg spreading out) grows in 5–6 visible size steps.
- **Exposure flicker** ±1.4 % per step, as real frames shot under a lamp.
- Contact beats (a tap, a drop) hold a step or two still on contact so the sound lands on a still frame.

## 6. Camera grammar

- **Straight top-down, locked**, the food in the middle third and a little low (anchor at 47 % of the height), the board's handle-hole at the top edge.
- One slow smooth push (≈3 %) across a shot, every frame (not stepped).
- **Hard cuts only**, one per change of location (pan → plate). A film has two or three locations at most.
- The first frame is already moving (a hand is entering).

## 7. Sound palette

Kitchen foley, made in code and placed on the frame it belongs to (`window.EV` → `demo/tools/mix.py`): taps of shell on rim, the crack, a raw egg landing, a hot-oil sizzle bed that swells at a replacement, a spatula scraping, the soft woolly plop of crochet on crochet, a knit sleeve rustling past when a hand comes in. Under it a small tune on kalimba and nylon guitar (C–Am–F–G), mixed low, dropping out across the cut and landing a bright arpeggio on the finished dish. No voice. Master −14 LUFS; a look-ahead limiter before the mux (sharp foley transients otherwise keep the film under target).

## 8. Native moves

- **Hands from the bottom edge.** Every ingredient arrives in the maker's hand; every tool leaves the same way.
- **The swap.** A state change is one replacement between two frames, the new piece an edit of the old one, so only the change itself jumps.
- **Two hands part.** A two-handed action (cracking, tearing, pulling apart) is one image split down the middle and moved apart.
- **Slide under, carry off.** A utensil is drawn under the food it slides beneath, then the pose with the food on it carries it out.
- **The held dish.** The film ends on the finished plate, untouched, about two seconds.

## 9. Pitfalls of the medium

- **Hands from ChatGPT**: extra fingers, a third arm, a hand from nowhere. Count every image. Hands come out a little from the front rather than straight down; that reads fine as a hand lifted above the board.
- **The prop in the hand never matches the prop on the board exactly.** Keep hand frames short and moving; for the most exact match, make the hand pose an edit of the piece's own image.
- **Image edges**: an arm or sleeve cut by its image edge, or a hand image too narrow for the frame (a two-hand image's sides must lie off screen). Stretch the bottom rows; scale so the sides fall outside.
- **Layer order**: a utensil sliding under food must be drawn below it; when it leaves after putting food down, again below.
- **Scale**: crochet cookware is toy-sized, hands are life-sized; keep one world scale per location (all hand images share it) or the hands change size between poses. A new, closer location needs a bigger hand scale (match the stitches, §2).
- **Floating hands**: a hand too small for the plate's stitches, an offset drop shadow while it should be pressing, or a hand brighter and crisper than the room reads as pasted on. Fix all three (§2, *Hands must sit on the surface*).
- **Unreadable food**: wrong colours or loose pieces (see the brick-food lesson): one solid piece in true colours.
- **Mix loudness**: short hard transients (pops, taps) keep loudnorm below target; limit before muxing.
- **Don't add what isn't crochet**: no smoke, steam, bubbles, sparkles, text. If the story needs heat, the sound carries it.

## 10. Engine

- `demo/page/film.js`: the whole picture, Canvas 2D. `put()` draws an image so a given image pixel lands on a world point (world = plate pixels), with shadow height, per-step nudge, strip crop (two hands) and sleeve extension; `camera()` the push; `shotA()`/`shotB()` one location each; the flicker and vignette at the end of `render()`; `window.EV` the sound cues.
- `demo/tools/key.py` (green key), `demo/tools/split.py` (one sheet → pieces), `demo/tools/take.sh` (ingest a ChatGPT download), `demo/tools/mix.py` (foley + tune from the cues).
- `demo/build.sh`: events → mix → frames → mux, everything written to `$OUT`.
- Techniques from Brick Toy: `$LIB/styles/brick-toy/STYLE.md` and `DEMO.md` (stop-motion stepping, macro tabletop, food readability).

## 11. Variation space

Free in every film: the dish and its steps, the number of locations (pan, pot, chopping board, plate, bowl, lunch box), which tools and how many hands, the counter and board (keep one per film), the length (10–30 s), the tune, whether the ending is a plate, a bowl or a bite taken by the hand. A set of films can share one plate or one hand image chat.
