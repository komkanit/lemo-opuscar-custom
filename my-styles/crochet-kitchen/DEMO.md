# ไข่ดาวไหมพรม · Crochet Fried Egg — how the demo film was made

One example among many. Don't reuse its story, arc, shots, props or timings.

14 s, 1080×1920, 24 fps (pieces on twos). No voice, no text; kitchen foley and a small tune.

## Story

A hand brings a crochet egg to a crochet pan and taps it twice on the rim; two hands crack it and the raw egg spreads out; it fries (one swap to the cooked piece); a spatula slides under it and carries it off; cut to a plate of crochet rice, the egg is tipped on, the spatula slides out, and the plate is held.

## Shots

| s | Location | What happens |
|---|---|---|
| 0–1.6 | pan | hand-egg enters from the bottom (already moving at frame 1), two taps on the rim |
| 1.6–3.4 | pan | over the pan; swap to hands-crack, split in two and parted; the raw egg grows in 6 steps under them; the hands leave |
| 3.4–7.0 | pan | the egg alone, sizzling; hard swap raw → fried at 5.5 |
| 7.0–9.3 | pan | hand-spatula slides in under the egg (drawn below it); swap to hand-spatula-egg, carried off the bottom |
| 9.67 | — | hard cut |
| 9.67–11.75 | plate | hand-spatula-egg comes in over the rice, tips; swap: the egg on the rice, hand-spatula slides out from under it |
| 11.75–14 | plate | the dish held |

## Pictures

8 ChatGPT images in one chat (`images.json`, log in `page/images/images.log.json`): two plates (pan on a burner, a plate of rice, the second "same board and light as the first"), raw egg on green, fried egg as its edit, three hand poses (egg; two hands with the shell halves; spatula) and the spatula pose with the egg as its edit. Plates re-saved as JPEG; pieces keyed with `tools/key.py`; the eggs scaled to 640 px wide.

Placement: world = plate pixels, camera Z 1.30 → 1.34 with the pan's centre at 47 % of the height. Each hand image has one anchor pixel (the egg in the hand, the gap between the shells, the spatula head) in `A` in `film.js`; all hands share one scale (`HK = 0.92` world per image pixel), and the egg images are sized to the egg on the spatula (`EGGW = 458`).

## Sound

`tools/mix.py` reads the cues (`window.EV`, exported to `$OUT/events.json`): sleeve rustles at each hand entry, two shell taps, the crack, the raw egg landing, a sizzle bed 2.1–9 s with a swell at the swap, a spatula scrape, a soft plop on the rice. Tune: C–Am–F–G on nylon guitar with a kalimba melody at 100 bpm, out across the cut, a C arpeggio on the plop and a short F–C close. Foley compressed, the mix through a look-ahead limiter, mastered to −14 LUFS by `mux.sh`.

## Files

- `build.sh`: events → mix → frames → mux into `$OUT` (default `../build`).
- `page/film.js`: everything on screen. `page/index.html` loads it.
- `tools/`: `key.py`, `split.py`, `take.sh`, `mix.py`.
