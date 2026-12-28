"""Makes every icon and the opening-animation layers from the family logo (source_data/, kept out of the repo).
Run from the project folder:  python scripts/make_logo.py      needs numpy, scipy, pillow
  docs/img/ele-body.webp, ele-ear-l.webp, ele-ear-r.webp   the elephant in three layers, so its ears can move
  docs/img/elephant.webp, logo-full.webp, skin.webp        the elephant alone, the whole logo, elephant-skin texture
  docs/icons/*.png                                         app icons"""
import pathlib, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
from scipy.spatial import cKDTree
R = pathlib.Path(__file__).resolve().parent.parent; IMG = R/'docs/img'; ICO = R/'docs/icons'; IMG.mkdir(exist_ok=True); ICO.mkdir(exist_ok=True)
F = 3000; K = F/1500                       # all coordinates below are in a 1500 px frame
src = Image.open(R/'source_data/AAKWANAAMBA_logo_transparent.png').convert('RGBA')
im = src.resize((F, F), Image.LANCZOS); a = np.array(im).astype(np.float32); rgb = a[..., :3]; al = a[..., 3]
def poly(pts, blur=0):
    m = Image.new('L', (F, F), 0); ImageDraw.Draw(m).polygon([(x*K, y*K) for x, y in pts], fill=255)
    return np.array(m.filter(ImageFilter.GaussianBlur(blur*K)) if blur else m).astype(np.float32)/255
# everything white that is connected to the sky, and the golden sun, is background
lab, _ = nd.label((rgb.min(2) > 215) & (al > 200)); sky = lab == lab[int(800*K), int(233*K)]
sun = (rgb[..., 0] - rgb[..., 2] > 60) & (al > 200); sl, n = nd.label(sun); big = nd.sum(sun, sl, range(1, n+1)); sun = np.isin(sl, [i+1 for i, s in enumerate(big) if s > 4000*K*K/4])
keep = ~(nd.binary_dilation(sky, iterations=2) | nd.binary_dilation(sun & (np.arange(F)[:, None] < 600*K), iterations=3))
outer = poly([(640,215),(860,215),(1080,225),(1215,400),(1190,540),(1040,650),(1045,850),(985,870),(975,960),(530,960),(520,870),(455,850),(460,650),(310,540),(285,400),(420,225)])
trunk = poly([(690,840),(694,900),(702,950),(712,992),(732,1015),(760,1027),(790,1019),(815,1001),(826,975),(829,940),(822,900),(806,840)], .6)
y = np.arange(F, dtype=np.float32)[:, None]/K
body = keep*outer*np.clip((948 - y)/95, 0, 1); lb, n = nd.label(body > .05); body *= lb == lb[int(500*K), int(750*K)]
m = np.maximum(nd.gaussian_filter(body, .7), trunk*(al/255))
col = rgb.copy()
def layer(mask): return Image.fromarray(np.dstack([col, np.clip(mask, 0, 1)*255]).astype(np.uint8), 'RGBA')
SEAM = [(652,228),(612,292),(590,350),(578,400),(580,470),(592,530),(606,575),(600,640),(585,694)]
earL = poly([(200,150)] + SEAM + [(520,672),(462,644),(200,640)], .8); earR = earL[:, ::-1]
cover = poly([(200,150)] + [(x-46+(20 if i in (0, 8) else 0), v) for i, (x, v) in enumerate(SEAM)] + [(515,664),(462,644),(200,640)], 7); coverR = cover[:, ::-1]
box = tuple(int(v*K) for v in (285, 215, 1215, 1035)); W = 1100
def out(img, name, w=W, q=88): c = img.crop(box); c.resize((w, round(c.height*w/c.width)), Image.LANCZOS).save(IMG/name, quality=q, method=6)
full = layer(m); out(full, 'elephant.webp'); out(layer(m*earL), 'ele-ear-l.webp'); out(layer(m*earR), 'ele-ear-r.webp')
out(layer(m*(1 - np.maximum(cover, coverR))), 'ele-body.webp')
b = src.getbbox(); lg = src.crop(b); lg.resize((900, round(900*lg.height/lg.width)), Image.LANCZOS).save(IMG/'logo-full.webp', quality=90, method=6)
# ---- app icon: the elephant walking out of a golden sun
def icon(size, corner, inset=1.0):
    S = 2048; g = np.linspace(0, 1, S)[:, None, None]; bg = np.array([58, 59, 49.])*(1-g) + np.array([26, 27, 22.])*g
    bg = Image.fromarray(np.broadcast_to(bg, (S, S, 3)).astype(np.uint8)).convert('RGBA'); d = ImageDraw.Draw(bg)
    yy, xx = np.mgrid[0:S, 0:S]; cx, cy, r = S/2, S*.47, S*.405*inset; dist = np.hypot(xx-cx, yy-cy)/r; t = np.clip(dist, 0, 1)[..., None]
    disc = np.array([255, 243, 212.])*(1-t)**1.3 + np.array([199, 150, 72.])*(1-(1-t)**1.3); gm = np.clip((1-dist)*r/2 + .5, 0, 1)
    bg.alpha_composite(Image.fromarray(np.dstack([disc, gm*255]).astype(np.uint8), 'RGBA'))
    e = full.crop(box); w = int(S*.93*inset); e = e.resize((w, round(e.height*w/e.width)), Image.LANCZOS); pos = (int(S/2-w/2), int(S*.53 - e.height/2))
    sh = Image.new('RGBA', bg.size); sh.paste((20, 18, 10, 150), pos, e.split()[3]); bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(26))); bg.alpha_composite(e, pos)
    if corner: k = Image.new('L', (S, S), 0); ImageDraw.Draw(k).rounded_rectangle((0, 0, S-1, S-1), S*.225, fill=255); bg.putalpha(k)
    return bg.resize((size, size), Image.LANCZOS)
for n, s, c, i in [('icon-1024', 1024, 1, 1), ('icon-512', 512, 1, 1), ('icon-192', 192, 1, 1), ('favicon-32', 32, 1, 1), ('icon-180', 180, 0, 1), ('store-icon-512', 512, 0, 1), ('icon-maskable-512', 512, 0, .78), ('logo-full', 2048, 1, 1)]:
    icon(s, c, i).save(ICO/f'{n}.png', optimize=True)
# ---- elephant skin: a seamless web of fine creases, stretched sideways like the real thing
T = 640; rs = np.random.default_rng(4); p = rs.uniform(0, T, (620, 2)); q = np.concatenate([p + [i*T, j*T] for i in (-1, 0, 1) for j in (-1, 0, 1)])
yy, xx = np.mgrid[0:T, 0:T].astype(float); f = 2*np.pi/T; wx = xx + 5*np.sin(yy*f*3) + 3*np.sin(yy*f*7+1); wy = yy + 6*np.sin(xx*f*2) + 3*np.sin(xx*f*5+2)
st = np.array([1, 2.0]); d, _ = cKDTree(q*st).query(np.dstack([wx, wy]).reshape(-1, 2)*st, k=2); e = (d[:, 1]-d[:, 0]).reshape(T, T)
gy, gx = np.gradient(e); line = np.exp(-(e/(np.hypot(gx, gy)*1.15 + .05))**2); tone = nd.gaussian_filter(rs.normal(0, 1, (T, T)), 30, mode='wrap'); line *= np.clip(.62 + tone/tone.std()*.28, .12, 1)
Image.fromarray(np.dstack([np.full((T, T), v) for v in (74, 66, 48)] + [line*32]).astype(np.uint8), 'RGBA').save(IMG/'skin.webp', quality=70, method=6)
Image.fromarray(np.dstack([np.full((T, T), v) for v in (233, 214, 170)] + [line*40]).astype(np.uint8), 'RGBA').save(IMG/'skin-dark.webp', quality=70, method=6)
print({f.name: f.stat().st_size//1024 for f in [*IMG.iterdir(), *ICO.iterdir()]})
