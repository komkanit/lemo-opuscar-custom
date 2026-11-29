"""split.py <keyed.png> <prefix>: save each connected opaque piece (largest first, left→right per row) as <prefix>N.png"""
import sys, numpy as np
from PIL import Image
from scipy.ndimage import label, find_objects, binary_dilation
im = Image.open(sys.argv[1]); a = np.asarray(im)[..., 3] > 40
lab, n = label(binary_dilation(a, iterations=3))
objs = [(s, k + 1) for k, s in enumerate(find_objects(lab)) if (s[0].stop - s[0].start) * (s[1].stop - s[1].start) > 1500]
objs.sort(key=lambda o: (o[0][0].start // 200, o[0][1].start))
for j, (s, k) in enumerate(objs):
    y0, y1, x0, x1 = max(0, s[0].start - 6), s[0].stop + 6, max(0, s[1].start - 6), s[1].stop + 6
    piece = np.asarray(im)[y0:y1, x0:x1].copy(); piece[..., 3] = piece[..., 3] * (lab[y0:y1, x0:x1] == k)
    Image.fromarray(piece).save(f"{sys.argv[2]}{j}.png"); print(j, x0, y0, x1 - x0, y1 - y0)
