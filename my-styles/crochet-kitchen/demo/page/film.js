// ไข่ดาวไหมพรม · with hands. Replacement stop-motion made like a real one at home: ChatGPT crochet pieces and the
// maker's hands (one hand image per pose, the prop in the hand), keyed from green, moved on twos (12 fps) with a
// per-step nudge. No bubbles, no steam, no text: everything on screen is something you could crochet and move by hand.
import { clamp, lerp, seg, eo, ei, ss, hash } from '/core/lib.js';

const W = innerWidth, H = innerHeight;
const cv = document.getElementById('c'); cv.width = W; cv.height = H;
const ctx = cv.getContext('2d');
const DUR = 14.0, CUT = 116 / 12;

const load = src => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(new Error(src)); i.src = src; });
const names = { pan: 'images/bg-pan.jpg', plate: 'images/bg-plate.jpg', raw: 'cut/egg-raw.png', fried: 'cut/egg-fried.png',
  hEgg: 'cut/hand-egg.png', hCrack: 'cut/hands-crack.png', hSp: 'cut/hand-spatula.png', hSpEgg: 'cut/hand-spatula-egg.png' };
const I = {};
await Promise.all(Object.entries(names).map(async ([k, v]) => { I[k] = await load(v); }));

// ---------- time on twos ----------
const q = t => Math.floor(t * 12 + 1e-6) / 12;
const sIdx = t => Math.floor(t * 12 + 1e-6);

// ---------- camera: world = background-plate pixels; a slow smooth push ----------
let Z = 1.3, OX = 0, OY = 0;
function camera(t) {
  const A = t < CUT;
  const [ax, ay] = A ? [565, 775] : [585, 770];
  const u = A ? t / CUT : (t - CUT) / (DUR - CUT);
  Z = (W / 1080) * lerp(1.30, 1.34, ss(u));
  OX = W / 2 - ax * Z; OY = H * 0.47 - ay * Z;
}

function nudge(id, s, amp) {
  return [(hash(s * 13.17 + id * 7.31) - .5) * 2 * amp, (hash(s * 5.71 + id * 3.93) - .5) * 2 * amp, (hash(s * 2.37 + id * 11.1) - .5) * 2 * amp * .004];
}

// draw an image so that its pixel (px,py) lands on world (x,y); k = world units per image pixel; h = height above the table
// sx0/sw crop a vertical strip of the image (to move two hands of one image apart); ext stretches the bottom rows (sleeve runs off frame)
function put(img, x, y, k, { px = img.width / 2, py = img.height / 2, rot = 0, h = 0, id = 0, s = 0, amp = 1, alpha = 1, shadow = true, sx0 = 0, sw = img.width, ext = 0 } = {}) {
  const [jx, jy, jr] = nudge(id, s, amp);
  ctx.save();
  ctx.translate(OX + (x + jx) * Z, OY + (y + jy) * Z);
  ctx.rotate(rot + jr);
  ctx.globalAlpha = alpha;
  if (shadow) {
    ctx.shadowColor = `rgba(60,36,16,${(.42 - .2 * h) * alpha})`;
    ctx.shadowBlur = (10 + 50 * h) * Z;
    ctx.shadowOffsetX = (7 + 52 * h) * Z; ctx.shadowOffsetY = (10 + 70 * h) * Z;   // light from the upper left
  }
  const kz = k * Z, dx = (sx0 - px) * kz, dy = -py * kz;
  ctx.drawImage(img, sx0, 0, sw, img.height, dx, dy, sw * kz, img.height * kz);
  if (ext > 0) ctx.drawImage(img, sx0, img.height - 6, sw, 6, dx, dy + img.height * kz - 1, sw * kz, ext * Z);
  ctx.restore();
}

// ---------- the pieces ----------
const HK = .92;                         // world units per hand-image pixel (all hand images share one hand)
const EGGW = 458;                       // world width of the raw / fried egg image (egg spans ~95 % of it, matches the egg on the spatula)
const PANC = [575, 772], RIM = [770, 590], RICE = [588, 760];
const A = { hEgg: [341, 312], hCrack: [473, 356], hSp: [465, 250], hSpEgg: [463, 242] };
const egg = (img, x, y, { sc = 1, ...o } = {}) => put(img, x, y, EGGW * sc / img.width, o);
const hand = (key, x, y, o = {}) => put(I[key], x, y, HK, { px: A[key][0], py: A[key][1], ext: 900, amp: 2.6, h: .55, ...o });

function shotA(t) {
  const s = sIdx(t), tq = q(t);
  ctx.drawImage(I.pan, OX, OY, I.pan.width * Z, I.pan.height * Z);

  // layer 1: spatula hand, under the egg while it slides in (the egg covers its head)
  if (tq >= 7.0 && tq < 8.17) {
    let x = PANC[0] + 5, y = PANC[1] + 25, rot = -.06;
    if (tq < 7.83) { const u = eo(seg(tq, 7.0, 7.83)); x = lerp(700, x, u); y = lerp(1650, y, u); rot = lerp(-.22, rot, u); }
    hand('hSp', x, y, { rot, s, id: 60 });
  }

  // layer 2: the egg in the pan: raw spreading out in steps, one replacement to fried at 5.5, lifted away at 8.17
  if (tq >= 2.08 && tq < 8.17) {
    const grow = [.35, .6, .8, .92, .98, 1];
    const gi = Math.min(grow.length - 1, Math.floor((tq - 2.08) * 6));
    egg(tq < 5.5 ? I.raw : I.fried, PANC[0], PANC[1], { sc: grow[gi], id: 20, s, amp: gi < 5 ? 1.4 : .6, rot: .03 });
  }

  // layer 3: the spatula hand carrying the egg away
  if (tq >= 8.17 && tq < 9.6) {
    const u = ei(seg(tq, 8.42, 9.33));
    hand('hSpEgg', lerp(PANC[0] + 5, 760, u), lerp(PANC[1] + 18, 1750, u), { rot: lerp(-.06, -.2, u), s, id: 60, h: .65 });
  }

  // layer 4: hand with the whole egg: in from the bottom, two taps on the rim, over the pan
  if (tq < 2.0) {
    let x, y, h = .55, rot = 0;
    if (tq < .83) { const u = eo(seg(tq, 0, .83)); x = lerp(860, RIM[0], u); y = lerp(1500, RIM[1], u); rot = lerp(.18, .05, u); }
    else if (tq < 1.58) {
      x = RIM[0]; y = RIM[1]; rot = .05;
      const tap = (a, b) => tq >= a && tq < b ? Math.sin(seg(tq, a, b) * Math.PI) : 0;
      const up = tap(.83, 1.08) + tap(1.17, 1.42);
      y -= 26 * up; h = .55 + .15 * up;
    } else { const u = ss(seg(tq, 1.58, 1.92)); x = lerp(RIM[0], PANC[0] + 10, u); y = lerp(RIM[1], PANC[1] - 70, u); rot = lerp(.05, 0, u); h = .65; }
    hand('hEgg', x, y, { rot, s, id: 40, h });
  } else if (tq < 3.42) {
    // two hands cracking: the one image split down the middle, each half pulled apart, then both leave
    let cx = PANC[0] + 10, cy = PANC[1] - 70, gap = lerp(0, 70, eo(seg(tq, 2.0, 2.33)));
    if (tq >= 2.75) { const u = ei(seg(tq, 2.75, 3.42)); cy = lerp(cy, 1750, u); gap += 140 * u; }
    const [ax, ay] = A.hCrack, img = I.hCrack;
    put(img, cx - gap / 2, cy, HK, { px: ax, py: ay, sx0: 0, sw: ax, ext: 900, amp: 2.6, h: .65, s, id: 41, rot: -.04 });
    put(img, cx + gap / 2, cy, HK, { px: ax, py: ay, sx0: ax, sw: img.width - ax, ext: 900, amp: 2.6, h: .65, s, id: 42, rot: .04 });
  }
}

function shotB(t) {
  const s = sIdx(t), tq = q(t);
  ctx.drawImage(I.plate, OX, OY, I.plate.width * Z, I.plate.height * Z);
  // after the egg is tipped off, the empty spatula slides out from under it (drawn below the egg)
  if (tq >= 10.75 && tq < 11.75) {
    const u = ei(seg(tq, 10.92, 11.75));
    hand('hSp', lerp(RICE[0] + 10, 760, u), lerp(RICE[1] + 40, 1750, u), { rot: lerp(-.12, -.22, u), s, id: 61, h: .5 });
  }
  if (tq >= 10.75) egg(I.fried, RICE[0], RICE[1], { id: 21, s, amp: tq < 11.1 ? 1.2 : .45, rot: -.05 });
  if (tq < 10.75) {
    let x = RICE[0] + 5, y = RICE[1] + 18, rot, h = .65;
    if (tq < 10.42) { const u = eo(seg(tq, CUT, 10.42)); x = lerp(780, x, u); y = lerp(1700, y, u); rot = lerp(-.25, -.06, u); }
    else { rot = lerp(-.06, -.14, seg(tq, 10.42, 10.67)); h = .5; }
    hand('hSpEgg', x, y, { rot, s, id: 61, h });
  }
}

window.DUR = DUR;
window.render = t => {
  camera(t);
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.clearRect(0, 0, W, H);
  if (t < CUT) shotA(t); else shotB(t);
  const f = (hash(sIdx(t) * 3.31 + 9) - .5) * .028;            // per-step exposure flicker
  ctx.fillStyle = f > 0 ? `rgba(255,248,236,${f})` : `rgba(20,12,4,${-f})`;
  ctx.fillRect(0, 0, W, H);
  const g = ctx.createRadialGradient(W / 2, H * .45, W * .45, W / 2, H * .5, H * .72);
  g.addColorStop(0, 'rgba(40,24,10,0)'); g.addColorStop(1, 'rgba(40,24,10,.22)');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
};

window.EV = [
  { t: 0, type: 'rustle' }, { t: 2.75, type: 'rustle' }, { t: 7.0, type: 'rustle' }, { t: 8.5, type: 'rustle' }, { t: CUT, type: 'rustle' }, { t: 11.0, type: 'rustle' }, { t: 1.08, type: 'tap' }, { t: 1.42, type: 'tap' }, { t: 2.0, type: 'crack' },
  { t: 2.08, type: 'drop' }, { t: 2.12, type: 'sizzle', until: 9.0 }, { t: 5.5, type: 'flare' },
  { t: 7.25, type: 'scrape', until: 7.83 }, { t: 8.42, type: 'lift' }, { t: CUT, type: 'cut' }, { t: 10.75, type: 'plop' },
];
window.READY = true;
