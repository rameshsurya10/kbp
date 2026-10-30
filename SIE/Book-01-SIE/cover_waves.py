"""
Original vector "satin wave" artwork (style W). Brought into SIE Book 1 at plan Task 23
(2026-10-22) from the Phlebotomy Book 1 copy (itself cloned from HESI A2); drawn
entirely in code: no image file, template or generated art is read.

Each wave layer is the region on one side of a smooth spline edge
x = F(y). F is a natural cubic spline through control points given in
trim-relative units (u across the trim width, v down the trim height). For
every pixel we compute the signed distance to that edge,

    s = side * (F(y) - x) / sqrt(1 + F'(y)^2)     (positive = inside the wave)

which gives exact anti-aliasing (alpha = clip(s + 0.5)), satin shading by
depth, a soft cast shadow (exp falloff outside the edge) and gold ribbon
strokes (|s - offset| < width / 2) without any polygon rasterisation.
"""
import numpy as np
from scipy.interpolate import CubicSpline

# ---- palette (inherited royal blue + gold; used only by the inherited
# compose_cover_v2 wave styles, not by the SIE concepts A-D) ----------------
NAVY = (12, 32, 98)
DEEP = (18, 50, 140)
ROYAL = (30, 78, 184)
COBALT = (52, 112, 214)
SKY = (134, 172, 230)
SATIN_HI = (238, 244, 252)
SATIN_LO = (192, 210, 238)
SHADOW = (10, 24, 70)
GOLD_LIGHT = (252, 234, 166)
GOLD_MID = (218, 170, 76)
GOLD_DARK = (148, 102, 30)
BG_CENTRE = (253, 254, 255)
BG_EDGE = (228, 237, 250)


def _arr(c):
    return np.array(c, np.float32)


def smoothstep(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


class Canvas:
    """Float RGB canvas plus a running 'art coverage' mask, used to prove
    that no wave, shadow or gold line sits under any text."""

    def __init__(self, cw, ch, tw, th, x0, y0):
        self.cw, self.ch, self.tw, self.th, self.x0, self.y0 = cw, ch, tw, th, x0, y0
        self.k = tw / 2550.0
        self.xs = np.arange(cw, dtype=np.float32)[None, :]
        self.ys = np.arange(ch, dtype=np.float32)[:, None]
        self.v = (self.ys - y0) / th                     # trim-relative row coordinate
        self.img = np.zeros((ch, cw, 3), np.float32)
        self.cover = np.zeros((ch, cw), np.float32)

    def background(self, center=BG_CENTRE, edge=BG_EDGE, cx=0.5, cy=0.48, flat=False):
        if flat:
            self.img[:] = _arr(edge)
            return
        u = (self.xs - self.x0) / self.tw
        r = np.hypot((u - cx) / 0.62, (self.v - cy) / 0.62)
        t = smoothstep(r)[..., None]
        self.img[:] = _arr(center) * (1 - t) + _arr(edge) * t

    def mix(self, a, col):
        a = np.clip(a, 0, 1)
        if np.ndim(col) == 1:
            col = _arr(col)
        self.img += (col - self.img) * a[..., None]
        self.cover = np.maximum(self.cover, a)

    def edge_sd(self, pts, side):
        """Signed distance (px) to the spline edge through pts=[(v, u), ...].
        side=+1: wave is LEFT of the edge (x < F); side=-1: RIGHT (x > F)."""
        v_, u_ = np.array(pts, np.float64).T
        cs = CubicSpline(v_, u_, bc_type="natural")
        vv = np.clip(self.v[:, 0], v_[0], v_[-1])
        F = (self.x0 + cs(vv) * self.tw).astype(np.float32)[:, None]
        dF = (cs(vv, 1) * self.tw / self.th).astype(np.float32)[:, None]
        return side * (F - self.xs) / np.sqrt(1 + dF * dF)

    def wave(self, pts, side, edge, deep, depth=0.10, shadow=0.30, sigma=16, lift=7,
             rim=0.0, sheen=0.06, phase=0.0, streak=0.0):
        """One satin layer: cast shadow, depth-graded fill, optional light rim
        and an inner fold streak whose depth wanders along the layer."""
        s = self.edge_sd(pts, side)
        k = self.k
        if shadow:
            sh = shadow * np.exp(np.minimum(s + lift * k, 0) / (sigma * k))
            self.mix(sh * (s < 1), SHADOW)
        t = smoothstep(s / (depth * self.tw))[..., None]
        col = _arr(edge) * (1 - t) + _arr(deep) * t
        # long, slow sheen along the layer so it reads as fabric, not flat paper
        wob = 1 + sheen * np.sin(self.v * 7.0 + s / (260 * k) + phase)[..., None]
        col = np.clip(col * wob, 0, 255)
        if streak:
            pos = (70 + 45 * np.sin(self.v * 5.3 + phase * 1.7)) * k
            st = streak * np.exp(-((s - pos) / (30 * k)) ** 2)[..., None]
            col = col + (_arr(SKY) - col) * st
        if rim:
            r = rim * np.exp(-((s - 9 * k) / (7 * k)) ** 2)[..., None]
            col = col + (255 - col) * r
        self.mix(np.clip(s + 0.5, 0, 1), col)
        return s

    def gold_stroke(self, s, offset, width, phase=0.0):
        """Metallic gold ribbon centered `offset` px inside the edge whose
        signed distance is s. Light/dark banding along its length, a bright
        core across it."""
        k = self.k
        w = max(2.0, width * k)
        d = np.abs(s - offset * k)
        a = np.clip(w / 2 - d + 0.5, 0, 1)
        if not a.any():
            return
        t = 0.5 + 0.5 * np.sin(self.v * 9.5 + phase + self.xs / (900 * k))
        t = np.broadcast_to(t, s.shape)
        lo = t[..., None]
        col = np.where(lo < 0.5,
                       _arr(GOLD_DARK) + (_arr(GOLD_MID) - _arr(GOLD_DARK)) * (lo * 2),
                       _arr(GOLD_MID) + (_arr(GOLD_LIGHT) - _arr(GOLD_MID)) * (lo * 2 - 1))
        core = np.clip(1 - (d / (w / 2)) ** 2, 0, 1)[..., None] * 0.35
        col = col + (_arr(GOLD_LIGHT) - col) * core
        self.mix(a, col)

    def gold_frame(self, u0, v0, u1, v1, width=6):
        """Hairline gold rectangle (trim-relative corners), diagonal gradient."""
        k = self.k
        w = max(2.0, width * k)
        X0, X1 = self.x0 + u0 * self.tw, self.x0 + u1 * self.tw
        Y0, Y1 = self.y0 + v0 * self.th, self.y0 + v1 * self.th

        def box(e):
            ax = np.clip(np.minimum(self.xs - (X0 - e), (X1 + e) - self.xs) + 0.5, 0, 1)
            ay = np.clip(np.minimum(self.ys - (Y0 - e), (Y1 + e) - self.ys) + 0.5, 0, 1)
            return ax * ay

        a = np.clip(box(w / 2) - box(-w / 2), 0, 1)
        t = np.clip(((self.xs - X0) / (X1 - X0) + (self.ys - Y0) / (Y1 - Y0)) / 2, 0, 1)
        t = (0.5 + 0.5 * np.cos(t * np.pi * 2.2))[..., None]
        col = _arr(GOLD_DARK) * (1 - t) + _arr(GOLD_LIGHT) * t
        col = col * 0.55 + _arr(GOLD_MID) * 0.45
        self.mix(a, col)

    def photo(self, pic, u0, v0, u1, v1, radius=18, keyline=6, shadow=0.30, sigma=22):
        """Composite an RGB PIL image (already sized to the box) into a
        soft-cornered rounded rectangle with a cast shadow and a thin gold
        keyline. Returns the photo's coverage mask (float, 0..1)."""
        k = self.k
        X0, X1 = round(self.x0 + u0 * self.tw), round(self.x0 + u1 * self.tw)
        Y0, Y1 = round(self.y0 + v0 * self.th), round(self.y0 + v1 * self.th)
        assert pic.size == (X1 - X0, Y1 - Y0), (pic.size, (X1 - X0, Y1 - Y0))
        r = radius * k
        cx, cy, hx, hy = (X0 + X1) / 2, (Y0 + Y1) / 2, (X1 - X0) / 2, (Y1 - Y0) / 2

        def sd(dx=0.0, dy=0.0):                      # rounded-rect signed distance (negative inside)
            qx = np.abs(self.xs - cx - dx) - (hx - r)
            qy = np.abs(self.ys - cy - dy) - (hy - r)
            out = np.hypot(np.maximum(qx, 0), np.maximum(qy, 0))
            return out + np.minimum(np.maximum(qx, qy), 0) - r

        d_sh = sd(0, 10 * k)
        self.mix(shadow * np.exp(-np.maximum(d_sh, 0) / (sigma * k)), SHADOW)
        d = sd()
        a = np.clip(0.5 - d, 0, 1)
        full = np.zeros_like(self.img)
        full[Y0:Y1, X0:X1] = np.asarray(pic.convert("RGB"), np.float32)
        self.mix(a, full)
        w = max(2.0, keyline * k)
        ka = np.clip(w / 2 - np.abs(d) + 0.5, 0, 1)
        t = np.clip(((self.xs - X0) / (X1 - X0) + (self.ys - Y0) / (Y1 - Y0)) / 2, 0, 1)
        t = (0.5 + 0.5 * np.cos(t * np.pi * 2.2))[..., None]
        col = (_arr(GOLD_DARK) * (1 - t) + _arr(GOLD_LIGHT) * t) * 0.55 + _arr(GOLD_MID) * 0.45
        self.mix(ka, col)
        return np.maximum(a, ka)

    def rgba(self):
        from PIL import Image
        a = np.dstack([np.clip(self.img + 0.5, 0, 255), np.full(self.img.shape[:2], 255, np.float32)])
        return Image.fromarray(a.astype(np.uint8), "RGBA")


# =========================================================================
# Compositions. Control points are (v, u) in trim units; v may run past
# 0..1 into the bleed. Layers are listed back to front.
# =========================================================================
def front_waves(C):
    """Front: a heavy wave group sweeping in from the top edge and down the
    spine side in an S-curve; a slim group that pinches in at the top right,
    swells out along the right edge and sweeps broadly across the bottom;
    and a pale satin curl in the bottom-left. Layers converge and part along
    their length so they read as folds of fabric, not parallel stripes."""
    # ---- bottom-left pale curl (behind everything else)
    s = C.wave([(0.58, -0.20), (0.68, -0.05), (0.77, 0.04), (0.86, 0.13), (0.95, 0.27), (1.06, 0.50)],
               +1, SATIN_HI, (170, 194, 232), depth=0.12, shadow=0.22, sheen=0.04, phase=1.0)
    C.gold_stroke(s, 9, 12, phase=0.4)
    C.wave([(0.66, -0.20), (0.76, -0.06), (0.85, 0.02), (0.94, 0.11), (1.06, 0.30)],
           +1, SKY, ROYAL, depth=0.08, shadow=0.20, phase=2.0)

    # ---- top-left group: S-curve, wide at the top, thin down the spine side.
    # The satin layer shows only near the top, then tucks under the blue.
    s = C.wave([(-0.06, 0.88), (0.0, 0.81), (0.05, 0.59), (0.11, 0.35), (0.18, 0.20), (0.26, 0.13),
                (0.36, 0.09), (0.46, 0.06), (0.60, 0.0)],
               +1, SATIN_HI, (168, 192, 232), depth=0.07, shadow=0.22, sigma=22, sheen=0.04, phase=0.8)
    C.gold_stroke(s, 6, 6, phase=2.2)
    s = C.wave([(-0.06, 0.74), (0.0, 0.66), (0.05, 0.46), (0.11, 0.26), (0.18, 0.15), (0.27, 0.11),
                (0.37, 0.115), (0.47, 0.11), (0.57, 0.08), (0.66, 0.03), (0.76, -0.07), (0.86, -0.22)],
               +1, COBALT, DEEP, depth=0.24, shadow=0.36, sigma=18, rim=0.22, sheen=0.12, phase=0.0, streak=0.30)
    C.gold_stroke(s, 14, 14, phase=0.0)
    s = C.wave([(-0.06, 0.50), (0.0, 0.45), (0.05, 0.34), (0.11, 0.21), (0.18, 0.12), (0.27, 0.07),
                (0.37, 0.065), (0.47, 0.06), (0.57, 0.035), (0.66, -0.02), (0.76, -0.14)],
               +1, ROYAL, NAVY, depth=0.16, shadow=0.30, rim=0.14, sheen=0.12, phase=1.7, streak=0.22)
    C.gold_stroke(s, 7, 6, phase=1.3)
    C.wave([(-0.06, 0.28), (0.0, 0.23), (0.06, 0.13), (0.13, 0.06), (0.22, 0.03), (0.34, 0.02),
            (0.46, 0.0), (0.56, -0.06)],
           +1, DEEP, NAVY, depth=0.05, shadow=0.26, sheen=0.10, phase=2.6)

    # ---- right group: a satin fold with a gold edge at the top right, then
    # the blue swells out along the right edge and sweeps across the bottom
    s = C.wave([(-0.06, 0.70), (0.0, 0.73), (0.08, 0.80), (0.16, 0.835), (0.26, 0.865), (0.36, 0.90),
                (0.46, 0.95), (0.56, 1.06)],
               -1, SATIN_HI, (168, 192, 232), depth=0.07, shadow=0.24, sigma=22, sheen=0.04, phase=0.5)
    C.gold_stroke(s, 12, 14, phase=1.4)
    s = C.wave([(-0.06, 0.84), (0.0, 0.85), (0.07, 0.88), (0.15, 0.895), (0.24, 0.915), (0.36, 0.935),
                (0.48, 0.935), (0.59, 0.91), (0.68, 0.86), (0.77, 0.775), (0.86, 0.635), (0.95, 0.44),
                (1.06, 0.17)],
               -1, COBALT, DEEP, depth=0.24, shadow=0.36, sigma=18, rim=0.22, sheen=0.12, phase=1.1, streak=0.30)
    C.gold_stroke(s, 14, 14, phase=2.0)
    s = C.wave([(-0.06, 0.97), (0.10, 0.955), (0.24, 0.96), (0.36, 0.975), (0.48, 0.975), (0.59, 0.955),
                (0.68, 0.915), (0.77, 0.845), (0.86, 0.72), (0.94, 0.58), (1.0, 0.48), (1.06, 0.37)],
               -1, ROYAL, NAVY, depth=0.16, shadow=0.30, rim=0.14, sheen=0.12, phase=2.4, streak=0.22)
    C.gold_stroke(s, 7, 6, phase=0.7)
    C.wave([(0.40, 1.06), (0.56, 1.0), (0.67, 0.97), (0.76, 0.92), (0.85, 0.835), (0.93, 0.72),
            (1.0, 0.62), (1.06, 0.54)],
           -1, DEEP, NAVY, depth=0.06, shadow=0.26, sheen=0.10, phase=0.2)


def back_waves(C):
    """Back (drawn in front orientation, then mirrored by the caller): the
    same language, thinner and confined to the top band and a narrow sliver
    down the spine side, so the copy sits on a large calm field."""
    C.wave([(-0.06, 0.70), (0.0, 0.62), (0.03, 0.38), (0.06, 0.19), (0.10, 0.075), (0.18, 0.035),
            (0.40, 0.02), (0.60, 0.0), (0.75, -0.06)],
           +1, SATIN_HI, SATIN_LO, depth=0.05, shadow=0.16, sigma=18, phase=0.8)
    s = C.wave([(-0.06, 0.58), (0.0, 0.50), (0.03, 0.30), (0.06, 0.14), (0.10, 0.055), (0.18, 0.025),
                (0.40, 0.012), (0.60, -0.01), (0.75, -0.08)],
               +1, COBALT, DEEP, depth=0.08, shadow=0.26, rim=0.16)
    C.gold_stroke(s, 12, 10)
    C.wave([(-0.06, 0.42), (0.0, 0.35), (0.03, 0.19), (0.07, 0.07), (0.12, 0.03), (0.30, 0.008),
            (0.50, -0.01), (0.65, -0.08)],
           +1, ROYAL, NAVY, depth=0.06, shadow=0.24, phase=1.7)
    # a short pale curl at the outer top corner (mirrors the front's right group)
    s = C.wave([(-0.06, 0.88), (0.0, 0.915), (0.03, 0.95), (0.06, 0.985), (0.10, 1.06)],
               -1, SATIN_HI, SATIN_LO, depth=0.04, shadow=0.16, phase=0.4)
    C.gold_stroke(s, 8, 6, phase=1.0)
    C.wave([(-0.06, 0.95), (0.0, 0.97), (0.03, 0.995), (0.06, 1.03), (0.09, 1.08)],
           -1, ROYAL, NAVY, depth=0.03, shadow=0.20)
