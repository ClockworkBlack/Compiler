"""Synthetic test scenes for F7 frame generation: an earlier frame, a later frame and the true middle frame.

Everything is drawn by this file (noise, gradients, boxes); there is no game material here.
"""
import numpy as np

W, H = 1280, 720


def _smooth_noise(rng, h, w, cell):
    """Value noise: random values on a coarse grid, bilinearly enlarged."""
    gh, gw = h // cell + 2, w // cell + 2
    g = rng.random((gh, gw, 3)).astype(np.float32)
    ys = np.arange(h, dtype=np.float32) / cell
    xs = np.arange(w, dtype=np.float32) / cell
    y0, x0 = ys.astype(int), xs.astype(int)
    fy, fx = (ys - y0)[:, None, None], (xs - x0)[None, :, None]
    a = g[y0][:, x0]
    b = g[y0][:, x0 + 1]
    c = g[y0 + 1][:, x0]
    d = g[y0 + 1][:, x0 + 1]
    return a * (1 - fy) * (1 - fx) + b * (1 - fy) * fx + c * fy * (1 - fx) + d * fy * fx


def world(seed, h=1400, w=2400):
    """A picture larger than the frame, with soft areas, hard edges and fine detail, like a game scene."""
    rng = np.random.default_rng(seed)
    img = 0.55 * _smooth_noise(rng, h, w, 160) + 0.30 * _smooth_noise(rng, h, w, 40) + 0.10 * _smooth_noise(rng, h, w, 8)
    for _ in range(90):  # boxes with hard edges: buildings, windows, signs
        bw, bh = int(rng.integers(20, 260)), int(rng.integers(20, 200))
        x, y = int(rng.integers(0, w - bw)), int(rng.integers(0, h - bh))
        colour = rng.random(3).astype(np.float32)
        img[y:y + bh, x:x + bw] = 0.25 * img[y:y + bh, x:x + bw] + 0.75 * colour
    img += 0.03 * (rng.random((h, w, 1)).astype(np.float32) - 0.5)  # grain
    return np.clip(img, 0, 1)


def sample(img, xs, ys):
    """Bilinear look-up of img at float coordinates (arrays of the output shape)."""
    h, w = img.shape[:2]
    xs = np.clip(xs, 0, w - 1.001)
    ys = np.clip(ys, 0, h - 1.001)
    x0, y0 = xs.astype(int), ys.astype(int)
    fx, fy = (xs - x0)[..., None], (ys - y0)[..., None]
    return (img[y0, x0] * (1 - fx) * (1 - fy) + img[y0, x0 + 1] * fx * (1 - fy)
            + img[y0 + 1, x0] * (1 - fx) * fy + img[y0 + 1, x0 + 1] * fx * fy)


def view(img, ox, oy, zoom=1.0):
    """The frame the camera sees at offset (ox, oy) of the world, with an optional zoom about the frame centre."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    xs = (xs - W / 2) / zoom + W / 2 + ox
    ys = (ys - H / 2) / zoom + H / 2 + oy
    return sample(img, xs, ys)


def hud(frame):
    """A fixed overlay: a mini-map box with a border, bars and small text-like marks."""
    f = frame.copy()
    f[560:700, 20:200] = 0.15
    f[560:563, 20:200] = 1.0
    f[697:700, 20:200] = 1.0
    f[560:700, 20:23] = 1.0
    f[560:700, 197:200] = 1.0
    f[600:604, 60:160] = (0.2, 0.9, 0.3)
    for i in range(14):  # "text": thin white strokes
        x = 1000 + i * 16
        f[30:52, x:x + 3] = 1.0
        f[30:33, x:x + 10] = 1.0
    f[80:86, 1000:1220] = (0.9, 0.2, 0.2)
    return f


def sprite(frame, cx, cy, size, colour):
    """A box with a darker rim and a light stripe, drawn over the frame at a float position."""
    f = frame.copy()
    x0, y0 = int(round(cx - size / 2)), int(round(cy - size / 2))
    x1, y1 = x0 + size, y0 + size
    x0c, y0c, x1c, y1c = max(x0, 0), max(y0, 0), min(x1, W), min(y1, H)
    if x1c <= x0c or y1c <= y0c:
        return f
    f[y0c:y1c, x0c:x1c] = np.array(colour, dtype=np.float32) * 0.6
    f[max(y0 + 4, 0):min(y1 - 4, H), max(x0 + 4, 0):min(x1 - 4, W)] = colour
    f[max(y0 + size // 3, 0):min(y0 + size // 3 + 4, H), x0c:x1c] = 1.0
    return f


def scenes():
    """Yields (name, earlier, later, truth) as float32 arrays in 0..1."""
    w1 = world(1)
    w2 = world(2)
    for dx in (4, 16, 40, 90):
        yield f"pan{dx}", view(w1, 300, 200), view(w1, 300 + dx, 200), view(w1, 300 + dx / 2, 200)
    yield "pan_diag", view(w1, 300, 200), view(w1, 312, 208), view(w1, 306, 204)
    yield "pan_odd", view(w1, 300, 200), view(w1, 313, 200), view(w1, 306.5, 200)
    # 12 px a frame lies between two steps of the middle search stages; up and down must do as well as across.
    yield "pan12", view(w1, 300, 200), view(w1, 312, 200), view(w1, 306, 200)
    yield "pan_up12", view(w1, 300, 200), view(w1, 300, 212), view(w1, 300, 206)
    yield "pan_up40", view(w1, 300, 200), view(w1, 300, 240), view(w1, 300, 220)
    yield "still", view(w1, 300, 200), view(w1, 300, 200), view(w1, 300, 200)
    yield "hud_pan24", hud(view(w1, 300, 200)), hud(view(w1, 324, 200)), hud(view(w1, 312, 200))
    yield "hud_pan60", hud(view(w1, 300, 200)), hud(view(w1, 360, 200)), hud(view(w1, 330, 200))

    base = view(w1, 300, 200)

    def with_sprites(bg, t):
        f = sprite(bg, 200 + 40 * t, 300, 96, (0.9, 0.3, 0.2))
        f = sprite(f, 900 - 24 * t, 250 + 16 * t, 64, (0.2, 0.4, 0.9))
        return sprite(f, 640, 500 - 60 * t, 48, (0.95, 0.9, 0.2))

    yield "sprites", with_sprites(base, 0), with_sprites(base, 1), with_sprites(base, 0.5)
    yield ("sprites_pan16", with_sprites(view(w1, 300, 200), 0), with_sprites(view(w1, 316, 200), 1),
           with_sprites(view(w1, 308, 200), 0.5))
    yield "zoom4", view(w1, 300, 200, 1.00), view(w1, 300, 200, 1.04), view(w1, 300, 200, 1.02)
    # A cut between unrelated pictures of different brightness, as from indoors to daylight.
    bright = np.clip(1.0 - 0.8 * w2, 0, 1)
    yield "cut", view(w1, 300, 200) * 0.6, view(bright, 700, 500), view(bright, 700, 500)
    # Two unrelated pictures that look alike: hard to tell from fast motion; a mix for one frame is acceptable.
    yield "cut_soft", view(w1, 300, 200), view(w2, 700, 500), view(w2, 700, 500)

    flat = np.full((H, W, 3), 0.35, dtype=np.float32)

    def post(t):  # a thin bright post crossing a plain area faster than its own width
        return sprite(flat, 400 + 50 * t, 360, 12, (0.9, 0.9, 0.9))

    yield "thin_fast", post(0), post(1), post(0.5)


def car(frame, cx=640, cy=520):
    """A large object that stays put on the screen while the scene moves behind it, as in a chase camera:
    a body with a darker roof, windows, two wheels and a bright light."""
    f = frame.copy()
    x0, y0 = cx - 170, cy - 90
    f[y0 + 60:y0 + 170, x0:x0 + 340] = (0.75, 0.12, 0.10)
    f[y0:y0 + 70, x0 + 60:x0 + 280] = (0.45, 0.07, 0.06)
    f[y0 + 12:y0 + 58, x0 + 76:x0 + 162] = (0.20, 0.28, 0.36)
    f[y0 + 12:y0 + 58, x0 + 178:x0 + 264] = (0.22, 0.30, 0.38)
    f[y0 + 150:y0 + 190, x0 + 40:x0 + 100] = 0.06
    f[y0 + 150:y0 + 190, x0 + 240:x0 + 300] = 0.06
    f[y0 + 90:y0 + 104, x0 + 6:x0 + 40] = (1.0, 0.95, 0.7)
    f[y0 + 118:y0 + 122, x0:x0 + 340] = (0.95, 0.4, 0.35)
    return f


def near_layer(seed, h=1400, w=4800):
    """Things nearer than the scene, which cross the frame faster: thin posts, a sign and a tree trunk.
    Returns (colour, cover) where cover is 1 where the layer hides the scene."""
    rng = np.random.default_rng(seed)
    colour = np.zeros((h, w, 3), dtype=np.float32)
    cover = np.zeros((h, w, 1), dtype=np.float32)
    x = 100
    while x < w - 200:
        kind = int(rng.integers(0, 3))
        if kind == 0:  # a thin post
            pw = int(rng.integers(5, 11))
            colour[150:1250, x:x + pw] = float(rng.uniform(0.15, 0.5))
            cover[150:1250, x:x + pw] = 1
        elif kind == 1:  # a sign on a post
            colour[300:1250, x:x + 8] = 0.3
            cover[300:1250, x:x + 8] = 1
            colour[300:380, x - 50:x + 58] = (0.1, 0.35, 0.8)
            colour[320:326, x - 40:x + 48] = 1.0
            colour[344:350, x - 40:x + 30] = 1.0
            cover[300:380, x - 50:x + 58] = 1
        else:  # a trunk
            pw = int(rng.integers(30, 60))
            colour[100:1300, x:x + pw] = (0.30, 0.22, 0.14)
            colour[100:1300, x + pw // 3:x + pw // 3 + 3] = (0.2, 0.14, 0.09)
            cover[100:1300, x:x + pw] = 1
        x += int(rng.integers(140, 420))
    return colour, cover


def over(bg, layer, ox, oy):
    """The near layer, seen at its own offset, drawn over a frame."""
    colour, cover = layer
    c = view(colour, ox, oy)
    a = view(cover, ox, oy)
    return bg * (1 - a) + c * a


def fence(frame, offset, period=24, y0=380, y1=470):
    """A row of evenly spaced bars: the same pattern again every few pixels, the classic trap for a motion search."""
    f = frame.copy()
    xs = (np.arange(W) + offset) % period
    bars = xs < 5
    f[y0:y1, bars] = 0.82
    f[y0:y0 + 5, :] = 0.82
    f[y1 - 5:y1, :] = 0.82
    return f


def glass_hud(frame):
    """A see-through panel with fixed marks on it (a mini-map or a text box over the scene)."""
    f = frame.copy()
    f[540:700, 30:250] = 0.45 * f[540:700, 30:250] + 0.55 * np.array((0.08, 0.10, 0.12), dtype=np.float32)
    f[540:542, 30:250] = 0.9
    f[698:700, 30:250] = 0.9
    for i in range(9):
        f[560 + i * 14:563 + i * 14, 46:46 + 60 + (i * 37) % 120] = 0.95
    f[600:640, 120:160] = (0.3, 0.7, 1.0)
    for i in range(22):  # a line of "text" straight on the moving scene
        x = 420 + i * 20
        f[660:684, x:x + 3] = 1.0
        f[660:663, x:x + 12] = 1.0
        f[681:684, x:x + 12] = 1.0
    return f


def rotated(img, ox, oy, degrees):
    """The frame at an offset of the world, rolled about the frame centre."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.deg2rad(degrees)
    x, y = xs - W / 2, ys - H / 2
    xr = x * np.cos(r) - y * np.sin(r)
    yr = x * np.sin(r) + y * np.cos(r)
    return sample(img, xr + W / 2 + ox, yr + H / 2 + oy)


def game_scenes():
    """Scenes built like a driving or walking game: a fixed object over a moving scene, nearer things crossing
    fast, repeated patterns, see-through overlays, a turning camera. Yields (name, earlier, later, truth)."""
    w1 = world(1)
    near = near_layer(5)
    for dx in (24, 56):
        yield (f"chase{dx}", car(view(w1, 300, 200)), car(view(w1, 300 + dx, 200)), car(view(w1, 300 + dx / 2, 200)))
    yield ("chase_diag", car(view(w1, 300, 200)), car(view(w1, 330, 214)), car(view(w1, 315, 207)))

    def street(t, bg_dx, near_dx, with_car):
        f = over(view(w1, 300 + bg_dx * t, 200), near, 600 + near_dx * t, 300)
        return car(f) if with_car else f

    yield "posts", street(0, 12, 48, False), street(1, 12, 48, False), street(0.5, 12, 48, False)
    yield "posts_fast", street(0, 20, 96, False), street(1, 20, 96, False), street(0.5, 20, 96, False)
    yield "street", street(0, 16, 56, True), street(1, 16, 56, True), street(0.5, 16, 56, True)
    yield ("fence16", fence(view(w1, 300, 200), 0), fence(view(w1, 316, 200), 16), fence(view(w1, 308, 200), 8))
    yield ("fence40", fence(view(w1, 300, 200), 0), fence(view(w1, 340, 200), 40), fence(view(w1, 320, 200), 20))
    yield ("glass_hud", glass_hud(view(w1, 300, 200)), glass_hud(view(w1, 332, 206)), glass_hud(view(w1, 316, 203)))
    yield ("glass_slow", glass_hud(view(w1, 300, 200)), glass_hud(view(w1, 306, 200)), glass_hud(view(w1, 303, 200)))
    yield ("turn", car(rotated(w1, 500, 300, 0.0)), car(rotated(w1, 530, 300, 2.0)), car(rotated(w1, 515, 300, 1.0)))


def worst(a, b, block=32, share=0.02):
    """The quality of the worst blocks, in dB: local faults (a halo, a torn edge) that the whole-picture figure
    averages away. The mean error of the worst `share` of block x block squares."""
    d = a[..., :3].astype(np.float64) - b[..., :3].astype(np.float64)
    e = (d * d).mean(axis=2)
    hh, ww = (e.shape[0] // block) * block, (e.shape[1] // block) * block
    m = e[:hh, :ww].reshape(hh // block, block, ww // block, block).mean(axis=(1, 3)).ravel()
    m.sort()
    k = max(1, int(round(len(m) * share)))
    mse = float(m[-k:].mean())
    return 99.0 if mse < 1e-9 else 10.0 * np.log10(255.0 * 255.0 / mse)


def to_rgba(f):
    out = np.empty((H, W, 4), dtype=np.uint8)
    out[..., :3] = np.clip(np.rint(f * 255.0), 0, 255).astype(np.uint8)
    out[..., 3] = 255
    return out


def psnr(a, b):
    """Peak signal-to-noise ratio of two uint8 RGB pictures, in dB (99 when identical)."""
    d = a[..., :3].astype(np.float64) - b[..., :3].astype(np.float64)
    mse = float(np.mean(d * d))
    return 99.0 if mse < 1e-9 else 10.0 * np.log10(255.0 * 255.0 / mse)
