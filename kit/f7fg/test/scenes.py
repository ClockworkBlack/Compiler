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
