#!/usr/bin/env python3
"""Adaptive legibility grad for photo book covers.

The Haul Pass covers originally darkened the top of the front photo with a flat
band: alpha 255 solid down through the title block, then a hard fade over a few
hundred pixels. That reads as a black rectangle pasted over the artwork — the
photo is gone where the band sits, and the fade edge is visible as a seam.

This computes the alpha per pixel row instead. For each row we measure how bright
the photo actually is *in the columns where type sits*, then apply only the alpha
that row needs to bring its background down to a legibility target. Rows where
the subject is already dark get almost nothing; bright sky gets more. The curve
is then box-blurred so there is no seam, and tapered to zero below the title so
the subject stays fully exposed.

Usage (front panel only — the back and spine are painted solid separately):

    from cover_grad import adaptive_top_alpha
    top_a = adaptive_top_alpha(np.asarray(front_photo), H, CHAR,
                               title_bot=1250, grad_end=1700) * 255

Pick `target_lum` from the lightest type that sits on the photo: offwhite reads
fine at ~100, but a mid-luminance accent (amber, lilac) needs a darker ground to
clear the WCAG 3:1 large-text threshold. Measure, don't guess — see the contrast
check in the Air Brakes rebuild.
"""
import numpy as np

# Rec. 709 luma — matches how the eye weights the channels.
_LUMA = (0.2126, 0.7152, 0.0722)


def luminance(rgb):
    """Perceived luminance (0-255) of an RGB array or 3-tuple."""
    a = np.asarray(rgb, dtype=np.float32)
    return a[..., 0] * _LUMA[0] + a[..., 1] * _LUMA[1] + a[..., 2] * _LUMA[2]


def adaptive_top_alpha(front_rgb, height, base_rgb, title_bot, grad_end,
                       target_lum=100.0, max_alpha=0.80, side_frac=0.08,
                       blur=161, percentile=92):
    """Per-row alpha (0-1, length `height`) for a top legibility grad.

    front_rgb   (h, w, 3) array of the FRONT panel of the cover, already scaled
                and cropped to final size.
    base_rgb    the scrim colour that will be composited over it (the cover's
                charcoal/navy), as an (r, g, b) tuple.
    title_bot   last row of the title block — below this the grad tapers off.
    grad_end    row by which the grad has reached zero.
    target_lum  background luminance to drive bright rows down to. Lower it when
                the type is a mid-luminance accent rather than near-white.
    max_alpha   never fully hide the photo, even under a blown-out sky.
    side_frac   fraction of panel width ignored at each edge, so margins don't
                drag the measurement around; the centre is where type lives.
    blur        box-blur window in rows (odd). This is what removes the seam.
    percentile  per-row hotspot percentile — the bright pixels type must beat.
    """
    if blur % 2 == 0:                       # np.convolve 'valid' needs odd
        blur += 1

    lum = luminance(front_rgb)
    lo = int(lum.shape[1] * side_frac)
    hi = int(lum.shape[1] * (1.0 - side_frac))
    row_hi = np.percentile(lum[:, lo:hi], percentile, axis=1)

    base_lum = float(luminance(base_rgb))
    need = (row_hi - target_lum) / np.maximum(row_hi - base_lum, 1.0)
    need = np.clip(need, 0.0, max_alpha)

    y = np.arange(height)
    need *= np.clip((grad_end - y) / float(grad_end - title_bot), 0, 1)

    pad = blur // 2
    return np.convolve(np.pad(need, pad, mode="edge"), np.ones(blur) / blur,
                       mode="valid")


def wcag_contrast(fg_rgb, bg_lum):
    """WCAG contrast ratio of an RGB colour against a grey of luminance bg_lum.

    Large display type needs >= 3:1. Use this to verify a chosen target_lum
    actually keeps the cover's type legible rather than assuming it does.
    """
    def lin(v):
        v = np.asarray(v, dtype=float) / 255.0
        return np.where(v <= 0.03928, v / 12.92, ((v + 0.055) / 1.055) ** 2.4)

    fg = lin(np.asarray(fg_rgb, dtype=float))
    lf = float(fg[0] * _LUMA[0] + fg[1] * _LUMA[1] + fg[2] * _LUMA[2])
    lb = float(lin(bg_lum))
    hi, lo = max(lf, lb), min(lf, lb)
    return (hi + 0.05) / (lo + 0.05)
