"""Generate the film's ASMR sounds with ElevenLabs Sound Effects (the user agreed, 2026-12-05) — mini mango sticky rice.
Writes sfx/<id>.mp3; skips sounds already there (delete one to make it again)."""
import json, os, sys, urllib.request
from pathlib import Path

FILM = Path(__file__).resolve().parent.parent
LIB = Path(os.environ.get('LIB') or 'D:/lemo-opuscar-custom/lemo-opuscar-custom')
key = os.environ.get('ELEVENLABS_API_KEY')
if not key:
    for line in (LIB / '.env').read_text().splitlines():
        if line.strip().startswith('ELEVENLABS_API_KEY='):
            key = line.split('=', 1)[1].strip().strip('"\'')
if not key: sys.exit('no ELEVENLABS_API_KEY')

TAIL = ', extremely close microphone, kitchen ASMR food sound, crisp and detailed, no music, no voice, no room noise'
SOUNDS = {
    'pour':  (1.5, 'thick coconut milk poured from a tiny enamel jug onto warm sticky rice in a porcelain bowl, a soft smooth glossy pour, gentle wet soaking'),
    'fold':  (1.5, 'a small brass spoon folding sticky glutinous rice in a porcelain bowl, soft wet sticky squelch, a light tap of the spoon on porcelain'),
    'score': (3.0, 'continuous close-up sound of a sharp knife slowly slicing through soft ripe juicy mango flesh, five wet juicy slices one after another evenly through the whole clip, each a soft wet squishy cut ending in a light tap on a wooden board'),
    'rice':  (1.5, 'a soft mound of sticky rice sliding off a spoon onto a banana leaf, a gentle wet soft plop, a tiny spoon tap'),
    'mango': (1.5, 'a juicy cut mango cheek gently laid down on a banana leaf, a soft wet pat and a little juicy squish'),
    'cream': (1.5, 'thick coconut cream poured slowly over sticky rice, a smooth viscous silky pour, soft and creamy'),
    'beans': (1.5, 'a pinch of tiny crunchy toasted seeds sprinkled from fingertips onto food, a clear crisp light pattering shower of little dry grains, starting immediately'),
}
out = FILM / 'sfx'; out.mkdir(exist_ok=True)
for sid, (dur, text) in SOUNDS.items():
    f = out / f'{sid}.mp3'
    if f.exists(): print('have', f.name); continue
    body = json.dumps({'text': text + TAIL, 'duration_seconds': dur, 'prompt_influence': 0.6}).encode()
    req = urllib.request.Request('https://api.elevenlabs.io/v1/sound-generation', data=body, method='POST',
                                 headers={'xi-api-key': key, 'Content-Type': 'application/json', 'Accept': 'audio/mpeg'})
    with urllib.request.urlopen(req, timeout=120) as r:
        f.write_bytes(r.read())
    print('made', f.name, f.stat().st_size, 'bytes')
json.dump({k: {'dur': v[0], 'prompt': v[1] + TAIL} for k, v in SOUNDS.items()}, open(out / 'prompts.json', 'w', encoding='utf-8'), indent=1)
