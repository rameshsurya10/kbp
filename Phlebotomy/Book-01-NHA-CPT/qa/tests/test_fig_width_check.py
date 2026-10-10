"""qa/fig_width_check.py: placed {width=} must equal the design width."""
import json
import sys
from pathlib import Path

BOOK = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BOOK / 'qa'))
import fig_width_check as fwc  # noqa: E402


def setup(tmp_path, md, svg_w=468):
    figs = tmp_path / 'figures'
    (figs / 'src').mkdir(parents=True)
    (figs / 'src' / 'a.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {svg_w} 100"/>')
    (figs / 'design-widths.json').write_text(json.dumps({'widths_in': {'a.svg': 6.5, 'b.png': 6.9}}))
    page = tmp_path / 'ch.md'
    page.write_text(md)
    return [str(page)], str(figs / 'design-widths.json')


def test_exact_width_passes(tmp_path):
    files, w = setup(tmp_path, '![F](../figures/src/a.svg "F"){width=6.5in}\n'
                               '![G](../figures/servier/b.png){width=6.9in}\n')
    assert fwc.check(files, w) == []


def test_narrow_width_fails(tmp_path):
    files, w = setup(tmp_path, '![F](../figures/src/a.svg "F"){width=6.2in}\n')
    out = fwc.check(files, w)
    assert len(out) == 1 and 'too narrow' in out[0]


def test_wide_width_fails(tmp_path):
    files, w = setup(tmp_path, '![F](../figures/src/a.svg){width=6.9in}\n')
    assert 'too wide' in fwc.check(files, w)[0]


def test_missing_width_and_unknown_figure_fail(tmp_path):
    files, w = setup(tmp_path, '![F](../figures/src/a.svg)\n![X](../figures/src/x.svg){width=5in}\n')
    out = fwc.check(files, w)
    assert len(out) == 2
    assert 'no {width' in out[0] and 'no design width' in out[1]


def test_wrong_unit_fails(tmp_path):
    files, w = setup(tmp_path, '![F](../figures/src/a.svg){width=90%}\n')
    assert 'unit' in fwc.check(files, w)[0]


def test_viewbox_mismatch_fails(tmp_path):
    files, w = setup(tmp_path, '', svg_w=400)
    out = fwc.check(files, w)
    assert len(out) == 1 and 'viewBox' in out[0]


def test_real_design_table_matches_svgs():
    w = BOOK / 'figures' / 'design-widths.json'
    assert fwc.check([], str(w)) == []
