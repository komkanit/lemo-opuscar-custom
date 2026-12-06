# ข้าวเหนียวมะม่วงจิ๋ว · Mini Mango Sticky Rice — how the demo film was made

One example among many. Don't reuse its story, arc, shots, props or timings.

8.7 s, 1080×1920 (from 720p Flow clips), 24 fps. No music, no voice, no text. Set: the old Thai-Chinese coffee shop (kopi tiam) preset.

## Story

Coconut milk poured onto sticky rice in a dragon porcelain bowl and folded; a knife scores a mango cheek (the long beat); the rice is set down on a banana leaf in a bamboo tray and the hedgehog mango laid beside it; coconut cream poured over; a quick pinch of mung beans; the hand leaves and the dish stays.

## Shots

| s | Clip (in) | Beat |
|---|---|---|
| 0.0–1.0 | A 0.15 | coconut milk streams onto the rice |
| 1.0–2.0 | A 4.3 | the brass spoon folds the rice |
| 2.0–4.2 | B 1.2 | the knife scores the mango (long beat) |
| 4.2–5.2 | C 2.0 | the spoon lifts off, the rice mound left on the leaf |
| 5.2–6.2 | C 5.5 | the mango lifted and laid beside the rice (lands ~0.55) |
| 6.2–7.2 | D 0.2 | thick coconut cream over the rice |
| 7.2–7.55 | D 5.85 | a pinch of mung beans |
| 7.55–8.7 | D 6.2→end ×3, then hold 0.6 | the hand leaves; the finished dish held, no hand |

Held crops 1.08–1.15 (`PUSHES` in `tools/cut.py`); no colour grade needed.

## Pictures and clips

Four ChatGPT first frames in one chat (`images.json`, `stills/`): the kopi tiam style suffix, each frame already in action. The first try was in the modern Thai café set; the user changed the set before Flow from their own references. Flow on romteera03, a new project, Frames · 9:16 · Veo 3.1 - Lite · x1, 40 credits, no retries (`flow/prompts.txt`), 720p downloads (1080p locked).

## Sound

Seven ElevenLabs effects (`sfx/prompts.json`): pour, fold, score, rice, mango, cream, beans. The first score and beans takes were mostly silence; beans was remade, and the long scoring beat is five knife hits from two takes laid ~0.45 s apart (`tools/mix.py`). −14.5 LUFS.

## Files

`build.sh` (cut → mix → mux into `$OUT`), `tools/cut.py`, `tools/mix.py`, `tools/mux.py`, `tools/sfx_eleven.py`, `flow/` (the four Veo clips), `sfx/`, `stills/`, `images.json`, `CREDITS`.

Other films in this style: มัทฉะลาเต้จิ๋ว (`films/mini-matcha`, window-light set, 1080p) and ชาไทยจิ๋ว (`films/mini-thai-tea`, modern Thai dessert café, v2 with the ice-drop and short-stir fixes).
