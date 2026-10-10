#!/usr/bin/env python3
"""Extract ONE illustration (a set of shapes on one slide) from a Servier
deck into its own single-slide .pptx, sized exactly to those shapes'
union bounding box, so rendering it gives JUST the illustration -- no
slide background, title, logo or wedge (ruling: no whole-slide rendering,
no masking).

v2 (fix round 3 bugfix): the original approach copied shape XML via
copy.deepcopy() into a brand-new blank Presentation(). That silently drops
any PICTURE shape's image data, because a picture's <a:blip r:embed="rIdN"/>
is a relationship ID that only resolves inside the ORIGINAL slide's/
presentation's .rels + media parts -- a fresh Presentation() has neither,
so the picture renders as nothing. Pure-vector AutoShapes/groups (no
external relationship) still rendered fine, which is why this went
unnoticed on figures built from vector-only art (mitosis, meiosis, etc.)
but silently dropped 6 of protein-synthesis's WMF picture shapes (the
charged-tRNA crosses and the growing-polypeptide bead chain).

Fix: keep working INSIDE the source presentation (theme/rels/media all
stay intact) -- delete every other slide, delete every unwanted shape on
the kept slide, override just that slide's own background to solid white
(the wedge/logo/footer come from the slide LAYOUT/MASTER, not the slide;
overriding p:bg on the slide suppresses the inherited layout background),
resize the presentation canvas to the shapes' union bbox, and shift the
kept shapes into it. Nothing is copied across files, so every relationship
(images, theme colors) keeps working exactly as authored.

v3 (fix round 4, sibling-book Task 6):
- The canvas is sized from each shape's ROTATED bounding box. python-pptx
  reports the unrotated frame; a rotated group (the Neural-cells neuron is
  rot=-57.9 deg) renders outside it and was being truncated.
- showMasterSp="0" on the kept slide hides every layout/master shape (the
  licence footer line appeared once the canvas was large enough).
- pipeline() pads the canvas, renders, then trims white borders and RAISES
  if any ink touches the canvas edge (= truncated art). Never ship a render
  that fails this check.
"""
import copy
import subprocess
import sys
import pathlib
from lxml import etree
from pptx import Presentation
from pptx.oxml.ns import qn

EMU_PER_IN = 914400

WHITE_BG_XML = (
    '<p:bg xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" '
    'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
    '<p:bgPr><a:solidFill><a:srgbClr val="FFFFFF"/></a:solidFill><a:effectLst/></p:bgPr>'
    '</p:bg>'
)


def list_shapes(pptx_path, slide_idx):
    p = Presentation(pptx_path)
    slide = p.slides[slide_idx]
    for i, shape in enumerate(slide.shapes):
        img_ext = None
        try:
            img_ext = shape.image.ext
        except Exception:
            pass
        print(i, shape.shape_type, repr(shape.name), 'L=%d T=%d W=%d H=%d' % (shape.left, shape.top, shape.width, shape.height),
              'in: L=%.2f T=%.2f W=%.2f H=%.2f' % (shape.left/EMU_PER_IN, shape.top/EMU_PER_IN, shape.width/EMU_PER_IN, shape.height/EMU_PER_IN),
              img_ext)


def _shape_xfrm_off(el):
    spPr = el.find(qn('p:spPr'))
    if spPr is None:
        spPr = el.find(qn('p:grpSpPr'))
    if spPr is None:
        xfrm = el.find('.//' + qn('a:xfrm'))
    else:
        xfrm = spPr.find(qn('a:xfrm'))
    return xfrm.find(qn('a:off'))


def _shape_bbox(shape):
    """Axis-aligned bbox (EMU) of a shape AS RENDERED, i.e. after its own
    rotation. python-pptx's left/top/width/height are the UNROTATED frame;
    a rotated group (e.g. the Neural-cells neuron, rot=-57.9 deg) renders
    well outside that frame, so sizing the canvas from it truncates the art."""
    import math
    l, t, w, h = shape.left, shape.top, shape.width, shape.height
    rot = 0.0
    try:
        rot = shape.rotation
    except Exception:
        pass
    if not rot:
        return l, t, l + w, t + h
    a = math.radians(rot)
    W = abs(w * math.cos(a)) + abs(h * math.sin(a))
    H = abs(w * math.sin(a)) + abs(h * math.cos(a))
    cx, cy = l + w / 2, t + h / 2
    return int(cx - W / 2), int(cy - H / 2), int(cx + W / 2), int(cy + H / 2)


def extract_shapes_to_pptx(src_pptx, slide_idx, shape_idxs, out_pptx, pad_emu=0):
    """Keep ONLY the given shapes (by index on the source slide) of ONE slide
    from the source deck, in place, so every relationship (embedded pictures,
    theme colors) stays valid. Deletes all other slides and all other shapes
    on the kept slide, overrides that slide's background to solid white
    (suppressing the inherited layout wedge/logo/footer), and resizes the
    canvas to the kept shapes' union bounding box, padded by pad_emu."""
    p = Presentation(src_pptx)
    slide = p.slides[slide_idx]
    all_shapes = list(slide.shapes)
    shapes = [all_shapes[i] for i in shape_idxs]

    boxes = [_shape_bbox(s) for s in shapes]
    min_l = min(b[0] for b in boxes)
    min_t = min(b[1] for b in boxes)
    max_r = max(b[2] for b in boxes)
    max_b = max(b[3] for b in boxes)
    union_w = max_r - min_l
    union_h = max_b - min_t

    # remove every other slide (leaves the target slide's part + theme/media
    # untouched; unreferenced parts left in the package are harmless).
    # IMPORTANT: snapshot the slide-id list ONCE before removing anything --
    # re-querying list(xml_slides) inside the loop after each removal shifts
    # every remaining element's index, which (silently) deletes the wrong
    # slide, including sometimes the target itself.
    xml_slides = p.slides._sldIdLst
    for i, sld in enumerate(list(xml_slides)):
        if i != slide_idx:
            xml_slides.remove(sld)

    # remove every unwanted shape on the kept slide
    keep = set(shape_idxs)
    for i, s in enumerate(all_shapes):
        if i not in keep:
            el = s._element
            el.getparent().remove(el)

    # shift kept shapes into the new (0,0)-anchored canvas
    for s in shapes:
        off = _shape_xfrm_off(s._element)
        new_x = int(off.get('x')) - min_l + pad_emu
        new_y = int(off.get('y')) - min_t + pad_emu
        off.set('x', str(new_x))
        off.set('y', str(new_y))

    # override this slide's background to solid white (removes the
    # layout/master-inherited template wedge without touching the theme)
    cSld = slide._element.find(qn('p:cSld'))
    bg = cSld.find(qn('p:bg'))
    if bg is not None:
        cSld.remove(bg)
    cSld.insert(0, etree.fromstring(WHITE_BG_XML))
    # hide every LAYOUT/MASTER shape (logo, footer licence line, wedge).
    # Without this, a canvas large enough to hold rotated art also shows
    # the master's footer text ("All SMART images are licensed ...").
    slide._element.set('showMasterSp', '0')

    p.slide_width = union_w + 2 * pad_emu
    p.slide_height = union_h + 2 * pad_emu
    p.save(out_pptx)
    return union_w + 2 * pad_emu, union_h + 2 * pad_emu


def render(pptx_path, dpi=300):
    pptx_path = pathlib.Path(pptx_path)
    outdir = pptx_path.parent
    subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', str(outdir), str(pptx_path)],
                    check=True, capture_output=True)
    pdf_path = outdir / (pptx_path.stem + '.pdf')
    prefix = outdir / pptx_path.stem
    subprocess.run(['pdftoppm', '-png', '-r', str(dpi), str(pdf_path), str(prefix)], check=True)
    pngs = sorted(outdir.glob(pptx_path.stem + '-*.png'))
    return pngs[0] if pngs else None


def trim_white(png_path, out_path, margin=12, thresh=245):
    """Crop a render to its non-white content plus `margin` px. Refuses
    (raises) if ink touches any canvas edge: that means the canvas was too
    small and the art is truncated -- fix the extraction, never ship it."""
    import numpy as np
    from PIL import Image
    im = Image.open(png_path).convert('RGB')
    a = np.asarray(im)
    ink = a.min(axis=2) < thresh
    edges = {'top': ink[0].sum(), 'bottom': ink[-1].sum(), 'left': ink[:, 0].sum(), 'right': ink[:, -1].sum()}
    if any(edges.values()):
        raise RuntimeError(f'{png_path}: art touches canvas edge {edges} -- truncated')
    ys, xs = ink.any(axis=1).nonzero()[0], ink.any(axis=0).nonzero()[0]
    box = (max(0, xs[0] - margin), max(0, ys[0] - margin),
           min(im.width, xs[-1] + 1 + margin), min(im.height, ys[-1] + 1 + margin))
    im.crop(box).save(out_path)
    return out_path, box


def pipeline(src_pptx, slide_idx, shape_idxs, out_png, dpi=300, pad_in=0.3, workdir=None):
    """Extract -> render -> trim. Raises if the art touches the canvas edge."""
    workdir = pathlib.Path(workdir or pathlib.Path(out_png).parent)
    workdir.mkdir(parents=True, exist_ok=True)
    tmp = workdir / (pathlib.Path(out_png).stem + '_extract.pptx')
    extract_shapes_to_pptx(src_pptx, slide_idx, shape_idxs, str(tmp), pad_emu=int(pad_in * EMU_PER_IN))
    png = render(tmp, dpi)
    return trim_white(png, out_png)


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'list':
        list_shapes(sys.argv[2], int(sys.argv[3]))
    elif cmd == 'pipeline':
        # pipeline SRC.pptx SLIDE_IDX 0,2,3 OUT.png [DPI]
        src, slide_idx, idxs, out = sys.argv[2], int(sys.argv[3]), [int(x) for x in sys.argv[4].split(',')], sys.argv[5]
        dpi = int(sys.argv[6]) if len(sys.argv) > 6 else 300
        print(pipeline(src, slide_idx, idxs, out, dpi))
    else:
        sys.exit('usage: extract_shape.py list SRC SLIDE | pipeline SRC SLIDE IDXS OUT.png [DPI]')
