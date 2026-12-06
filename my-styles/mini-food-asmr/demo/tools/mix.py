"""Mini Food ASMR demo (ข้าวเหนียวมะม่วงจิ๋ว): ElevenLabs ASMR sounds (sfx/*.mp3, made by sfx_eleven.py) placed on the cut, no music,
Reads $OUT/edl.json; writes $OUT/mix.wav (no Flow audio bed: every shot has bed 0)."""
import json, os, subprocess, sys
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
FILM = os.path.dirname(HERE)
LIB = os.environ.get('LIB') or 'D:/lemo-opuscar-custom/lemo-opuscar-custom'
OUT = os.environ.get('OUT') or os.path.join(FILM, 'build')  # build.sh sets OUT; in a film project: FILM/build
sys.path.insert(0, LIB)
from core.audio.sfx import SR, compress, limit

edl = json.load(open(os.path.join(OUT, 'edl.json'), encoding='utf-8'))
DUR = edl['dur']; N = int((DUR + .5) * SR)
S = {s['id']: s['at'] for s in edl['shots']}
L = {s['id']: s['len'] for s in edl['shots']}
mix = np.zeros((N, 2))


def load(path, ss=0.0, t=None):
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(ss)] + (['-t', str(t)] if t else []) + ['-i', path, '-vn', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, dtype=np.float32).reshape(-1, 2).astype(float)


def sfx(name):
    """loaded and levelled by loudness, not by peak: the RMS of its active part (within 30 dB of its loudest) → 0.1"""
    x = load(os.path.join(FILM, 'sfx', name + '.mp3'))
    w = int(.05 * SR); r = np.sqrt(np.array([np.mean(x[i:i + w] ** 2) for i in range(0, len(x) - w, w)]))
    act = r[r > r.max() * 10 ** (-30 / 20)]
    return x * (.1 / (np.sqrt(np.mean(act ** 2)) + 1e-9))


def env(x, win=.01):
    w = int(win * SR); m = np.abs(x).max(1)
    return np.array([m[i:i + w].max() for i in range(0, len(m) - w, w)])


def onset(x, thr_db=-14):                 # time of the first hit within thr_db of the loudest
    e = env(x); thr = e.max() * 10 ** (thr_db / 20)
    return np.argmax(e >= thr) * .01


def peak(x):
    return np.argmax(env(x)) * .01


def fade(x, fin=.01, fout=.08):
    n = len(x); a = np.ones(n)
    i = int(fin * SR); o = int(fout * SR)
    if i: a[:i] = np.linspace(0, 1, i)
    if o: a[-o:] = np.minimum(a[-o:], np.linspace(1, 0, o))
    return x * a[:, None]


def put(x, at, g=1.0, start=0.0, length=None, fout=.08):
    """place x so that its sample `start` (s) lands at film time `at`; optionally cut to `length` s"""
    x = x[int(start * SR):]
    if length: x = x[:int(length * SR)]
    x = fade(x, .005, fout)
    i = int(at * SR)
    if i < 0: x = x[-i:]; i = 0
    j = min(N, i + len(x)); mix[i:j] += x[:j - i] * g


NAMES = ('pour', 'fold', 'score', 'rice', 'mango', 'cream', 'beans')
pour, fold, score, rice, mango, cream, beans = (sfx(n) for n in NAMES)
put(pour,  S['pour'] - onset(pour) + .02, .85, length=L['pour'] + .1, fout=.1)
put(fold,  S['fold'] - onset(fold) + .05, 2.0, length=L['fold'] + .05, fout=.08)
# the long beat: ElevenLabs gave sparse slices, so lay five knife cuts about every 0.45 s, one per stroke
score_old = sfx('score_old')
for at, x, st, ln, g in [(.10, score, .72, .32, 1.1), (.55, score_old, 2.28, .32, .8), (1.00, score, 1.72, .36, 1.0),
                         (1.45, score_old, 1.88, .3, .7), (1.88, score, .72, .32, .9)]:
    put(x, S['score'] + at, g, start=st, length=ln, fout=.06)
put(rice,  S['rice'] + .65 - peak(rice), 1.25, length=1.2, fout=.2)
put(mango, S['mango'] + .55 - peak(mango), 2.2, length=1.1, fout=.15)
put(cream, S['cream'] - onset(cream) + .02, .75, length=L['cream'] + .05, fout=.08)
put(beans, S['beans'] + .04, 1.2, start=max(0, onset(beans) - .02), length=.85, fout=.35)  # v2: the pinch, then the last beans settle under the hand's exit

# the Flow clips' own audio, quietly, under the frying shots
for s in edl['shots']:
    if s.get('bed', 0) <= 0: continue
    y = load(os.path.join(FILM, s['src']), s['in'], s['len'])
    if not len(y): continue
    y *= min(.03 / (np.sqrt(np.mean(y ** 2)) + 1e-9), 20)
    put(y, s['at'], s['bed'], fout=.05)

for ch in range(2):
    mix[:, ch] = compress(mix[:, ch], thr=.35, ratio=2.5)
mix *= .85 / (np.abs(mix).max() + 1e-9)
for ch in range(2):
    mix[:, ch] = limit(mix[:, ch], .9)
mix = mix[:int(DUR * SR)]
sf.write(os.path.join(OUT, 'mix.wav'), mix.astype(np.float32), SR)
print('mix.wav', round(len(mix) / SR, 2), 's; onset/peak', {n: (round(onset(x), 2), round(peak(x), 2)) for n, x in zip(NAMES, (pour, fold, score, rice, mango, cream, beans))})
