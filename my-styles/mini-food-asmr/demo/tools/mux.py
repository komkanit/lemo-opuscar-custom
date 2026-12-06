"""Mux $OUT/video.mp4 + $OUT/mix.wav at about -14 LUFS → $OUT/test.mp4.
The foley is all sharp transients, so loudnorm alone can't reach the target under the peak ceiling:
gain up, then a fast limiter, then measure again and trim the gain."""
import os, re, subprocess

FILM = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.environ.get('OUT') or os.path.join(FILM, 'build')  # build.sh sets OUT; in a film project: FILM/build
wav = os.path.join(B, 'mix.wav')


def lufs(path, af=None):
    cmd = ['ffmpeg', '-hide_banner', '-nostats', '-i', path] + (['-af', af + ',ebur128=peak=true'] if af else ['-af', 'ebur128=peak=true']) + ['-f', 'null', '-']
    err = subprocess.run(cmd, capture_output=True, text=True).stderr
    s = err[err.rfind('Summary'):]
    return float(re.search(r'I:\s+(-?[\d.]+)', s).group(1)), float(re.search(r'Peak:\s+(-?[\d.]+)', s).group(1))


g = -14 - lufs(wav)[0]
chain = lambda g: f'volume={g:.2f}dB,alimiter=limit=0.84:attack=1:release=40:level=false'
for _ in range(3):
    i, pk = lufs(wav, chain(g))
    if abs(i + 14) < .3: break
    g += -14 - i
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(B, 'video.mp4'), '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                '-af', chain(g), '-ar', '48000', '-c:a', 'aac', '-b:a', '256k', '-shortest', os.path.join(B, 'test.mp4')], check=True)
print(f'gain {g:+.1f} dB → {i:.1f} LUFS, peak {pk:.1f} dBFS')
