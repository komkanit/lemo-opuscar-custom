# Mini Food ASMR · 微缩美食 ASMR · อาหารจิ๋ว ASMR — Style Prompt

Made from a blank page; techniques from Manga Panels (`manga-panels`) in Lemo-Opuscar (pictures from an image generator), the macro miniature look after Tilt-Shift Miniature (`tilt-shift`); the moving shots come from Google Flow (Veo).
Default size: 1080×1920.

> A tiny Thai drink or dessert made by one real hand with miniature tools, filmed as a short macro reel: about eight seconds, seven beats with a hard cut on each, one long satisfying beat in the middle, and the end on the moment the drink or dish is at its best. Real food at real size in toy-sized vessels, soft daylight, a calm set behind in creamy bokeh. No music, no words: only crisp close sounds of pouring, cutting, ice and spoons.
> References (grammar only): miniature-cooking ASMR reels (one locked macro camera at a low angle, a cut on every step, the hand's fingertips big next to tiny cups). Copy no account, frame, prop set or sound.

## 1. Essence, and what it is not

- **Miniature tools, real food, a real hand.** The cups, bowls, jugs, knives and spoons are toy-sized; the food and drink are real and at real size (rice grains, ice cubes and leaves look big in them); one adult hand with a soft nude manicure does everything, so its fingertips show the scale.
- **The rhythm is the style** (rule): **4 clips × 2 beats = 7 beats in about 8–9 s**, a hard cut on every beat, every beat ≈1.0 s except **one long beat (2.2–2.4 s)** for the most satisfying process (whisk, pull, scoring), and a short last beat.
- **Every beat is an action already happening.** No set-ups, no reaching in: the pour is already pouring, the knife is already in the fruit.
- **The end is the peak.** A drink ends mid-action, while the milk is still breaking into streaks; a dessert ends on the finished dish alone, the hand gone.
- **Sound carries it.** One crisp close sound per beat; no music, no voice.

Not a recipe video (no text, no voice-over, no steps explained, no measuring), not a long cooking video (no beat over 2.4 s, nothing shown twice), not stop-motion or a cartoon (real continuous motion from video, real food), not a product ad (no logo, no packshot, no slogan), not a music reel.

## 2. Materials & rendering

**Every shot is a real-looking moving macro clip** (rule): a ChatGPT still is the first frame, Google Flow animates it, our code cuts, crops and mixes. Code never draws food, hands or sets.

**Pipeline, per film:**
1. **Treatment**: the dish's steps in recipe order, mapped onto the beat map (§5): which 4 clips, which 2 beats in each, which beat is the long one, and the ending.
2. **Four first frames** in one ChatGPT chat (`images.json`, `core/assets/chatgpt_images.py`, TECHNIQUE.md §11): each is the clip's **first beat already in action** (the stream already landing, the knife already in the cheek). One style suffix for the whole film (the set preset, §11, plus the camera and light below). **Show the four stills to the user before Flow** (the user asked for this) and redo what they mark.
3. **Flow** (Google Flow, flow.google.com): a new project; Video · **Frames** · 9:16 · **Veo 3.1 - Lite** · x1 = **10 credits a clip, 40 a film**. Tell the user the cost and the account before generating (several accounts: `/u/0` main PLUS with 1080p, `/u/2` romteera02 and `/u/3` romteera03 with 50 free credits a day and 720p only). Only the start frame; one prompt per clip describing **both** beats in order (`demo/flow/prompts.txt`):
   *Static macro shot of a miniature drink/dessert being made [in <set>], the camera is locked off and never moves, soft window daylight. <beat 1 action>. Then <beat 2 action>. One hand only, natural, five fingers, fingers keep their shape. Nothing spills. Calm, satisfying, realistic. No text.*
4. **Download** each clip (1080p Upscaled where the account allows it, else 720p Original), find the exact moments with frame strips (§9), cut (`demo/tools/cut.py`), sounds (`demo/tools/sfx_eleven.py`), mix (`mix.py`), mux (`mux.py`).

**Still prompts:**
- **Style suffix** (adapt the set, keep the rest): *Photorealistic miniature food/drink macro photograph, a frame from a satisfying miniature-cooking ASMR video. A real adult woman's hand with a soft natural nude manicure works with tiny miniature tools; her fingertips look big next to the tiny cups, which shows the miniature scale. Camera: extreme macro lens about 25 degrees above <the tabletop>, locked off, the main vessel centred in the lower half of the frame, the far edge of the table in the top quarter, very shallow depth of field. Setting: <set preset>, seen only as a soft out-of-focus background. Light: soft diffuse daylight from behind-left, gentle soft shadows falling toward the camera-right, low contrast, warm-neutral white balance. Palette: <neutral set colours>; <the food's colour> the only strong colour. No text, no letters, no logos, no labels, no signs. Tall vertical 9:16 image.*
- **Food detail**: real-size ingredients, so they look big: *sticky rice grains large, plump, glossy and translucent, each grain clearly visible; the mango ripe, glossy, juicy, deep golden*. Tack-sharp focus on the food.
- **ICE IS THE HERO** (rule, in every shot with ice): *a few big crystal-clear glossy square ice cubes with crisp edges and sharp bright highlights, the top cubes standing above the rim, tack-sharp focus on the ice*. Never crushed or cloudy ice (the user: "แตกๆ ไม่เงา").
- **Continuity**: nothing appears before its step (no cut mango in the shot before the cutting beat; only rice in the bowl before the rice goes on the leaf). Props that come later may wait blurred in the background in their earlier state.
- **Vessels as asked**: Thai iced tea in the classic handled glass mug with raised oval panels; drinks with small clear cubes, as in the matcha film.

## 3. Colour logic

| Name | Value | Use |
|---|---|---|
| SET | the preset's neutrals (pale wood and cream; light oak and warm white; white marble and teak) | everything that isn't food, low contrast, creamy bokeh |
| HERO | the dish's own colour, saturated: matcha green, Thai-tea deep orange, mango golden yellow | the only strong colour in the frame |
| WHITE | milk, coconut cream, rice, ice | glossy, never grey; keep the highlights |
| SKIN | warm natural skin, nude nails | the one hand |

Neutral-warm grade. **Match clips only by their hero colour** (rule): if Veo drifts a colour (Thai tea turning amber), shift only the saturated pixels with a saturation mask (`GRADE` in `demo/tools/cut.py`: `geq` mask + `maskedmerge`); a whole-frame hue shift turns skin and the table pink.

## 4. Type & subtitles

**None.** No title, no captions, no labels, no end card, **no watermark**. The dish is named by being recognisable.

## 5. Motion quality: the beat map

| Clip | Beat 1 | Beat 2 | Example (matcha / Thai tea / mango sticky rice) |
|---|---|---|---|
| A | 1.0 s | 1.0 s | powder → hot water / leaves → hot water / coconut milk pour → spoon folds |
| B | **long 2.2–2.4 s** | (none) | whisk / tea pulled from height / knife scores the mango |
| C | 1.0 s | 1.0 s | ice drop → milk / ice drop → tea over ice / rice off the spoon → mango laid beside |
| D | 1.0 s | 0.6–0.8 s | matcha poured → stir / milk float → short stir / coconut cream → bean sprinkle |

- **Total 8.0–8.7 s.** Recipe order, never shuffled.
- **The contact lands mid-beat** (rule): a drop or a landing happens about 0.3–0.65 s into its 1-s beat, so the eye sees it start and land (the ice cube released at ~0.35 s, landing ~0.65 s; the user: "1 วินั้นเป็นตอนที่น้ำแข็งร่วงลงแก้วพอดี").
- **Drink ending**: the stir is under 1 s and cut while the milk still breaks into streaks, never after it has blended (the user: "นมยังไม่ผสมเป็นเนื้อเดียว… ตัดจบเลย").
- **Dessert ending**: a quick garnish (≈0.35 s), then the hand's exit sped up ×3, then the clean last frame of the clip held ≈0.6 s with **no hand in frame** (the user: "จบแบบเป็นอาหารอย่างเดียว ไม่ต้องมีมือ รีบโรยรีบออก"). Check the held frame's edges for a fingertip.
- **Hot cooked dish** (stir-fry, fried, noodles; the user on pad thai v1: "ความน่ากินจะอยู่ที่ตอนผัดๆๆๆ เสียงฉ่าๆๆๆๆ … ตอนจัดจานเป็นส่วนเสริมเฉยๆ"): the beat map above is for drinks and desserts. For a dish cooked in a pan, **the pan is the hero**: about 6 of 8 beats in the wok, in recipe order (oil → protein → egg broken and scrambled → noodles in → **sauce hits the hot pan**: the money shot, a burst of sizzle and steam → **the toss, the long beat** → greens tossed in), and **plating is one short beat (≤1 s)** at the end, garnish only if it fits. The pan stays on the stove; cut around any frame where it floats.
- Motion inside a clip is Veo's own, at normal speed; only the exit may be sped up.
- **Repeated-action beat** (khanom krok, the user's choice): when the long beat is a repeated action (prying cups, scooping, cracking), it becomes **a burst of 4 quick hits, ≈0.35 s each (≈1.4 s)**, one ASMR hit per piece on the visible contact, not one slow 2.2-s take (the user: "แคะ 4 หลุม… หลุมละ 0.35 วิ"; 0.25 s was too fast). Veo won't do four quick actions in one clip: cut each piece from a separate moment (even a second clip, or a mirrored `hflip` piece for a fourth cup), and cut a single hit for each from one sound take.

## 6. Camera grammar

- **Extreme macro, about 25° above the table, locked off** in every clip. The vessel centred in the lower half; the table's far edge in the top quarter; very shallow depth of field.
- **Held crops, no moves**: each shot is scaled 1.08–1.15× around the vessel (`PUSHES` in `cut.py`, start = end, so it never moves). Tighter for small actions (ice, fold), looser for pours.
- **Hard cuts only**, one per beat. No dissolves, no speed ramps (except the dessert exit), no shake.
- The hand comes from the top or the right; a second hand only to steady a bowl or hold the fruit.

## 7. Sound palette

- **One ElevenLabs sound effect per beat** (`demo/tools/sfx_eleven.py`, the user agreed; costs characters on their plan): each prompt names the action and the material (*thick coconut milk poured from a tiny enamel jug onto warm sticky rice…*) plus the tail *extremely close microphone, kitchen ASMR food sound, crisp and detailed, no music, no voice, no room noise*. 1.5 s for a 1-s beat, 3 s for the long beat.
- **Placed on the picture**: pours and folds by their onset (`onset()`), drops and landings by their peak (`peak()`) on the frame of contact, each faded out at its cut.
- **Long beats from separate hits** when ElevenLabs gives a sparse take: about five hits, ≈0.45 s apart, one per stroke (`mix.py`, the scoring beat). Print the 0.1-s loudness of every take before using it; regenerate a take that is mostly silence.
- Flow's own audio is a steady bed; don't use it.
- **Hot pan sound**: the sizzle is the hero, not a quiet bed. A continuous loud sizzle under every pan beat that **swells** on each thing that hits the oil (protein, egg, sauce the loudest), plus the spatula's scrapes and flips **synced to each visible stroke**. A short ElevenLabs "drop into oil" take that dies in 0.5 s sounds thin and wrong (pad thai v1); one generic 4-s toss take under cut pieces doesn't match the spatula. **With Dreamina (Seedance 2.0) clips, use the clips' own audio** (the user chose it over the ElevenLabs mix on pad thai v2, 2026-12-07): Seedance makes the sound with the motion, so every scrape and sizzle lands on its frame. Cut it with each shot (10-ms fades), let the last pan shot's sound ring out ≈0.5 s under a silent plating shot, master as usual (`films/mini-pad-thai/tools/mix_native.py`). ElevenLabs stays for Veo/Flow clips, whose own audio is near silent.
- **No music, no voice.** Short silence on a hard cut is fine. Master −14 LUFS with gain + a fast limiter (`mux.py`).

## 8. Native moves

- **The drop.** Something falls into the vessel (an ice cube, a mound of rice) and lands mid-beat with one crisp sound.
- **The long satisfying beat.** One process held for 2.2–2.4 s while every other beat is 1 s: whisk, pull, scoring.
- **The pour.** A glossy stream already landing as the beat begins.
- **Cut before it blends** (drinks): end on the milk still breaking into the tea.
- **The hand leaves, the dish stays** (desserts): quick garnish, the hand out at ×3, the finished dish held with no hand.

## 9. Pitfalls of the medium

- **Credits.** Never more than 4 clips; no retries without telling the user the cost. The user pushed back on 5 clips / 50 credits.
- **Finding the beat.** Veo's actions are slow or late (a fold barely moves, the rice doesn't slide but the spoon lifts away). Make frame strips before choosing in-points: 2 fps for the whole clip, then 8 fps around the moment (`ffmpeg -ss X -t 2.5 -i clip -vf "fps=8,crop=…,scale=160:160,tile=10x2"`). `drawtext` crashes here (no fontconfig), so strips have no labels: count frames.
- **Veo colour drift** (amber Thai tea): saturation-mask grade only (§3).
- **Mushy ice, soft rice**: the ICE IS THE HERO block, big glossy grains (§2). Review sheets at 540 px per still: small sheets look soft and hide this.
- **Continuity between clips**: an object in a later state before its step; the scored mango behind the rice is already a full grid when the scoring shot showed only lines (acceptable as time passing; avoid where it confuses).
- **A second hand** appears in Veo's motion (holding the fruit, from the other side). Acceptable for one beat; never two hands from nowhere.
- **The hand comes back at the end of a clip**: pick the out-point before it.
- **Flow UI**: the "What's new" dialog (page through with the arrow, then Get started); close the Agent panel and switch the composer's agent toggle off; the upload file input isn't in the page: patch `HTMLInputElement.prototype.click`/`showPicker` to catch it, attach it to the body with an `aria-label`, then upload; the frame picker's list reorders by recent use (check the preview before Add to prompt). The "Rights to use this image" dialog: ask the user once per account before clicking I agree. Downloads are named after Veo's clip title: match by order and time.
- **1080p** is locked on free accounts (Upgrade): 720p only there.
- **ElevenLabs takes**: knife and garnish sounds come back sparse or quiet; check, rebuild from hits (§7). Add *starting immediately* to short takes, and for drops ask for *each a clear soft wet plop*.
- **Dessert ending without a freeze**: when the clip keeps running after the hand leaves (khanom krok), use the real frames for the hold instead of a frozen one.

## 10. Engine

- `demo/tools/cut.py`: `SHOTS` (id, clip, in, length, bed, optional `dict(speed=, hold=)`), `PUSHES` (held crops), `GRADE` (masked colour match); writes `$OUT/video.mp4` and `$OUT/edl.json`.
- `demo/tools/mix.py`: `sfx()` levels each take by loudness, `put()` places it (`onset`/`peak`), compress + limit; writes `$OUT/mix.wav`.
- `demo/tools/mux.py`: gain + limiter to −14 LUFS → `$OUT/test.mp4`.
- `demo/tools/sfx_eleven.py`: the `SOUNDS` dict → `sfx/*.mp3` (skips existing).
- `demo/build.sh`: cut → mix → mux (it sets `OUT`). For a new film, copy `demo/tools/` into the project: without `OUT` the tools write to the project's `build/`. Stills via `$LIB/core/assets/chatgpt_images.py`; image-generation technique from `$LIB/styles/manga-panels/STYLE.md`.

## 11. Variation space

Free in every film: the drink or dessert (Thai and others), its steps, which beat is the long one, the props and vessels, the ending (drink peak or dish held), the length within 8–9 s, and **the set**.

**Set presets** (pick one per film, or describe a new one in the same shape: tabletop, background in bokeh, palette):

| Preset | Tabletop | Background (blurred) | Palette | First used |
|---|---|---|---|---|
| Window light | pale ash wood, linen runner edge | a window with sheer curtain light, a small potted plant | pale wood, white, cream | มัทฉะลาเต้จิ๋ว (films/mini-matcha) |
| Modern Thai dessert café | pale light-oak café table | warm white walls, oak shelves, a glass counter of pastel Thai desserts, a rattan pendant lamp, a window and plant | light oak, warm white, muted pastels | ชาไทยจิ๋ว (films/mini-thai-tea) |
| Thai market stall | old weathered wooden stall counter | terracotta clay pots, little blue-and-white bowls of toppings, banana leaves, a bamboo basket, a market street in morning sun | weathered wood, terracotta, cream | ขนมครกจิ๋ว (films/mini-khanom-krok) |
| Old Thai-Chinese coffee shop (kopi tiam) | round white marble table with a dark carved wooden edge | teak plank walls with B&W family photos, a glass cabinet of enamel tiffins, a red paper lantern, a ceiling fan, wooden stools, an open shopfront | white marble, teak brown, porcelain blue, lantern red far behind | ข้าวเหนียวมะม่วงจิ๋ว (films/mini-mango-sticky-rice) |

The set's props follow it (kopi tiam: blue-and-white dragon porcelain, blue-rim enamelware, brass spoons). A series can keep one set.
