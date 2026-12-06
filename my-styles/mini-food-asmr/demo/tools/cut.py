"""ข้าวเหนียวมะม่วงจิ๋ว: cut the 4 Flow clips into one ~8 s 1080×1920 film with the mini-matcha beat map
(one beat per step, a hard cut about every second, the mango scoring the one long beat; locked-off frames, no moves).
Writes build/video.mp4 and build/edl.json (shot start times, read by mix.py)."""
import json, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
FILM = os.path.dirname(HERE)
OUT = os.environ.get('OUT') or os.path.join(FILM, 'build')  # build.sh sets OUT; in a film project: FILM/build
os.makedirs(OUT, exist_ok=True)
FPS = 24

# id, source clip, in (s), length (s), Flow audio bed level
SHOTS = [
    ('pour',  'a_rice',  0.15, 1.0, 0),  # coconut milk streams onto the rice in the dragon bowl
    ('fold',  'a_rice',  4.3,  1.0, 0),  # the brass spoon folds the glossy rice
    ('score', 'b_mango', 1.2,  2.2, 0),  # the knife scores the mango cheek (the long beat)
    ('rice',  'c_plate', 2.0,  1.0, 0),  # the spoon lifts off at ~0.6-0.9, the rice mound left on the leaf
    ('mango', 'c_plate', 5.5,  1.0, 0),  # the hedgehog mango lifted and laid beside the rice (lands ~0.55)
    ('cream', 'd_cream', 0.2,  1.0, 0),  # thick coconut cream over the rice
    ('beans', 'd_cream', 5.85, 0.35, 0), # a quick pinch of mung beans (v2: the user wants a fast sprinkle, then food only)
    ('exit',  'd_cream', 6.2,  1.73, 0, dict(speed=3.0, hold=.6)),  # the hand leaves at 3x, then the clean last frame held
]
# held crops (no moves): vessel centred in the lower half, as in the matcha film
PUSHES = {
    'pour':  dict(start=0, end=0, zoom=1.1,  cx=.52, cy=.55),
    'fold':  dict(start=0, end=0, zoom=1.15, cx=.5,  cy=.6),
    'score': dict(start=0, end=0, zoom=1.12, cx=.5,  cy=.6),
    'rice':  dict(start=0, end=0, zoom=1.1,  cx=.5,  cy=.6),
    'mango': dict(start=0, end=0, zoom=1.1,  cx=.5,  cy=.6),
    'cream': dict(start=0, end=0, zoom=1.08, cx=.5,  cy=.57),
    'beans': dict(start=0, end=0, zoom=1.08, cx=.5,  cy=.57),
    'exit':  dict(start=0, end=0, zoom=1.08, cx=.5,  cy=.57),
}
GRADE = {}


def src(name):
    p = os.path.join(FILM, 'flow', name + '_1080.mp4')
    return p if os.path.exists(p) else os.path.join(FILM, 'flow', name + '_720.mp4')


edl = {'fps': FPS, 'shots': []}
args, chains, t = [], [], 0.0
for k, (sid, name, a, n, bedv, *opt) in enumerate(SHOTS):
    o = opt[0] if opt else {}
    p = src(name)
    args += ['-ss', f'{a:.3f}', '-t', f'{n:.3f}', '-i', p]
    f = f'[{k}:v]' + (f"setpts=PTS/{o['speed']}," if o.get('speed') else '') + f'fps={FPS},scale=1080:1920:flags=lanczos,setsar=1'
    if sid in GRADE:
        f += ',' + GRADE[sid].replace('[o]', f'[o{k}]').replace('[g]', f'[g{k}]').replace('[m]', f'[m{k}]').replace('[g2]', f'[g2{k}]').replace('[m2]', f'[m2{k}]')
    PUSH = PUSHES.get(sid)
    if PUSH:
        N0, N1 = PUSH['start'] * FPS, max(1, (PUSH['end'] - PUSH['start']) * FPS)
        e = f"(clip((on-{N0})/{N1},0,1)*clip((on-{N0})/{N1},0,1)*(3-2*clip((on-{N0})/{N1},0,1)))" if PUSH['end'] > PUSH['start'] else '1'
        z = f"(1+{PUSH['zoom'] - 1}*{e})"
        f += (f",scale=2160:3840:flags=lanczos,zoompan=z='{z}':d=1:fps={FPS}:s=1080x1920"
              f":x='clip({PUSH['cx']}*iw-iw/zoom/2,0,iw-iw/zoom)':y='clip({PUSH['cy']}*ih-ih/zoom/2,0,ih-ih/zoom)'")
    n_out = n / o.get('speed', 1)
    if o.get('hold'): f += f",tpad=stop_mode=clone:stop_duration={o['hold']}"
    n_out += o.get('hold', 0)
    f += f',trim=duration={n_out:.3f},setpts=PTS-STARTPTS[v{k}]'
    chains.append(f)
    edl['shots'].append({'id': sid, 'src': os.path.relpath(p, FILM).replace('\\', '/'), 'in': a, 'len': round(n_out, 3), 'at': round(t, 3), 'bed': bedv})
    t += n_out
edl['dur'] = round(t, 3)
fc = ';'.join(chains) + ';' + ''.join(f'[v{k}]' for k in range(len(SHOTS))) + f'concat=n={len(SHOTS)}:v=1:a=0[v]'
cmd = ['ffmpeg', '-v', 'error', '-y'] + args + ['-filter_complex', fc, '-map', '[v]', '-r', str(FPS),
       '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-pix_fmt', 'yuv420p', os.path.join(OUT, 'video.mp4')]
subprocess.run(cmd, check=True)
json.dump(edl, open(os.path.join(OUT, 'edl.json'), 'w', encoding='utf-8'), indent=1)
print('video.mp4', edl['dur'], 's;', [(s['id'], s['at']) for s in edl['shots']], [s['src'] for s in edl['shots']])
