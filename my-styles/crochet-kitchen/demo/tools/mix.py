"""ไข่ดาวไหมพรม (with hands): kitchen foley from $OUT/events.json + a small kalimba / nylon-guitar tune. Writes $OUT/mix.wav."""
import json, os, sys
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
FILM = os.path.dirname(HERE)
LIB = os.environ.get('LIB') or 'D:/lemo-opuscar-custom/lemo-opuscar-custom'
OUT = os.environ.get('OUT') or os.path.join(FILM, '..', 'build')
sys.path.insert(0, LIB)
from core.audio.sfx import SR, t_, noise, bp, lp, hp, env_exp, norm, clack, thump, whoosh, compress, limit
from core.audio import pluck as P

ev = json.load(open(os.path.join(OUT, 'events.json'), encoding='utf-8'))
DUR = ev['dur']; EV = ev['ev']
N = int(DUR * SR) + SR
rng = np.random.default_rng(7)
fx = np.zeros((N, 2)); mus = np.zeros((N, 2))


def put(buf, x, at, g=1.0, pan=0.0):
    i = int(at * SR)
    if i >= N: return
    x = x[:N - i] * g
    l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    buf[i:i + len(x), 0] += x * l; buf[i:i + len(x), 1] += x * r


def tok(v=1.0):          # egg shell on the pan rim: hard, short, a little hollow
    d = .12; tt = t_(d)
    x = hp(noise(d), 2500) * env_exp(d, .002) + sum(a * np.sin(2 * np.pi * f * tt) * env_exp(d, tau) for f, a, tau in [(1850, .7, .012), (3400, .4, .007), (620, .5, .02)])
    return norm(x) * v


def crack(v=1.0):        # shell breaking: a cluster of tiny crunches
    d = .22; out = np.zeros(int(d * SR))
    for k in range(9):
        s = int((k / 9) ** 1.6 * .12 * SR); c = hp(noise(.02), 1800) * env_exp(.02, .002 + rng.random() * .003) * (.5 + rng.random() * .5)
        out[s:s + len(c)] += c[:len(out) - s]
    k = tok(.5); out[:len(k)] += k * .6
    return norm(out) * v


def splat(v=1.0):        # raw egg landing in hot oil
    d = .35; tt = t_(d)
    x = lp(noise(d), 900) * env_exp(d, .04) + np.sin(2 * np.pi * 150 * tt) * env_exp(d, .03) * .4
    return norm(x) * v


def sizzle(d):           # hot-oil bed: bright crackling hiss
    n = hp(noise(d), 2200)
    crack_ = (rng.random(len(n)) > .9965) * rng.random(len(n)) * 6
    crack_ = hp(np.convolve(crack_, np.exp(-np.arange(80) / 12), 'same'), 3000)
    mod = 1 + .35 * np.convolve(rng.standard_normal(len(n)), np.ones(2400) / 2400, 'same') * 30
    return lp(n * .35 * np.clip(mod, .3, 2) + crack_ * .5, 11000)


def scrape(d):           # spatula sliding across the pan
    n = bp(noise(d), 1400, 4200)
    jit = np.clip(np.convolve(rng.standard_normal(len(n)), np.ones(300) / 300, 'same') * 25 + 1, .2, 2)
    e = np.minimum(1, t_(d)[:len(n)] / .08) * np.minimum(1, (d - t_(d)[:len(n)]) / .12)
    return n * jit * e * .6


def rustle(v=1.0):      # knit sleeve brushing past: soft, low cloth noise
    d = .55; tt = t_(d)
    return norm(bp(noise(d), 300, 2500) * np.sin(np.pi * tt / d) ** 2 * (1 + .5 * np.sin(2 * np.pi * 7 * tt))) * v


def soft_plop(v=1.0):    # crochet egg dropping onto crochet rice: soft, woolly
    return norm(thump(1, 95) * .8 + lp(noise(.35), 600) * env_exp(.35, .03) * .6) * v


siz_end = 10.5
for e in EV:
    t = e['t']; ty = e['type']
    if ty == 'land': put(fx, soft_plop(.35), t, 1, .25)
    elif ty == 'tap': put(fx, tok(.55), t, 1, .2)
    elif ty == 'crack': put(fx, crack(.75), t, 1, .05)
    elif ty == 'drop': put(fx, splat(.6), t, 1, 0)
    elif ty == 'sizzle':
        d = e['until'] - t + .8; x = sizzle(d)
        tt = t_(d)[:len(x)]
        env = np.minimum(1, tt / .25) * np.interp(tt, [0, .5, 3, d - 1.2, d - .6, d], [1.0, .75, .55, .55, .2, 0])
        put(fx, x * env, t, .32, 0)
    elif ty == 'rustle': put(fx, rustle(.22), t, 1, .15)
    elif ty == 'flare': d = 1.4; put(fx, sizzle(d) * np.sin(np.pi * np.clip(t_(d) / d, 0, 1)) ** 2 * 1.0, t - .2, .3, 0)
    elif ty == 'scrape': put(fx, scrape(e['until'] - t), t, .35, .2)
    elif ty == 'lift': put(fx, whoosh(.5, .1), t + .2, 1, -.3)
    elif ty == 'plop': put(fx, soft_plop(.6), t, 1, 0)

# small tune: kalimba melody over nylon-guitar chords, 100 bpm; stops for the cut, lands a little arpeggio on the plate
B = 60 / 100
chords = [['C3', 'G3', 'E4'], ['A2', 'E3', 'C4'], ['F2', 'C3', 'A3'], ['G2', 'D3', 'B3']]
mel = ['E5', 'G5', 'A5', 'G5', 'E5', 'D5', 'C5', 'D5', 'E5', 'G5', 'E5', 'D5', 'C5', 'A4', 'C5', 'D5']
for bar in range(4):
    t0 = bar * 4 * B
    if t0 > 9.2: break
    for k in range(2): put(mus, P.strum('nylon_guitar', chords[bar], 1.6, .45), t0 + k * 2 * B, .5, -.25)
    for k in range(4):
        tt = t0 + k * B
        if tt < 9.5: put(mus, P.pluck('kalimba', mel[bar * 4 + k], 1.2, .55 + .1 * (k == 0)), tt, .55, .25)
# plate: happy arpeggio after the plop
for k, p in enumerate(['C5', 'E5', 'G5', 'C6']): put(mus, P.pluck('kalimba', p, 1.8, .6), 10.85 + k * .14, .6, .2)
put(mus, P.strum('nylon_guitar', ['C3', 'G3', 'C4', 'E4'], 3.0, .5), 10.85, .55, -.2)
for k, p in enumerate(['G5', 'E5', 'C5', 'D5', 'E5', 'C5']): put(mus, P.pluck('kalimba', p, 1.6, .5), 11.9 + k * B, .6, .25)
put(mus, P.strum('nylon_guitar', ['F2', 'C3', 'A3', 'C4'], 1.8, .45), 11.9, .5, -.2)
put(mus, P.strum('nylon_guitar', ['C3', 'G3', 'C4', 'E4'], 2.4, .45), 11.9 + 3 * B, .5, -.2)

mus *= np.interp(np.arange(N) / SR, [0, 9.4, 9.67, 10.8, DUR], [1, 1, 0, 1, 1])[:, None]
for c in range(2): fx[:, c] = compress(fx[:, c], thr=.3, ratio=3)
out = fx + mus * .8
fade = np.clip((DUR + .3 - np.arange(N) / SR) / .5, 0, 1); out *= fade[:, None]
out = out[:int((DUR + .3) * SR)]
out /= np.abs(out).max()
out = np.stack([limit(out[:, c], ceil=.45) for c in range(2)], 1) / .45 * .9   # tame the few hot transients (~7 dB)
os.makedirs(OUT, exist_ok=True)
sf.write(os.path.join(OUT, 'mix.wav'), out.astype(np.float32), SR)
print('mix.wav', round(len(out) / SR, 2), 's')
