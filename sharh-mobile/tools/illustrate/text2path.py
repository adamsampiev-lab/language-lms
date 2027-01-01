"""Turn <text> in a picture into glyph outlines (harfbuzz shaping + the app's fonts), so the SVG can be
shown as a plain <img> and still has the right Arabic letters, without loading any font."""
import os, re, html
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

NM = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'node_modules', '@fontsource')
FILES = {
    'naskh': [f'{NM}/noto-naskh-arabic/files/noto-naskh-arabic-arabic-700-normal.woff2', f'{NM}/noto-naskh-arabic/files/noto-naskh-arabic-latin-700-normal.woff2'],
    'ruqaa': [f'{NM}/aref-ruqaa/files/aref-ruqaa-arabic-700-normal.woff2'],
    'figtree': [f'{NM}/figtree/files/figtree-latin-700-normal.woff2'],
}
_fonts = {}
def _font(path):
    if path not in _fonts:
        tt = TTFont(path)
        data = open(path, 'rb').read()
        # harfbuzz wants the plain font: save the decompressed copy
        import io
        buf = io.BytesIO(); tt.flavor = None; tt.save(buf)
        face = hb.Face(buf.getvalue()); f = hb.Font(face)
        _fonts[path] = (tt, f, tt.getGlyphSet(), tt['head'].unitsPerEm, tt.getBestCmap(), {})
    return _fonts[path]

def _pick(family, text):
    fam = 'ruqaa' if 'Ruqaa' in family else 'figtree' if 'Figtree' in family or 'sans' in family else 'naskh'
    for p in FILES[fam]:
        tt, f, gs, upem, cmap, cache = _font(p)
        if all(ord(c) in cmap or c.isspace() or 0x200c <= ord(c) <= 0x200f for c in text):
            return _font(p)
    return _font(FILES[fam][0])

def _glyph(entry, name):
    tt, f, gs, upem, cmap, cache = entry
    if name not in cache:
        pen = SVGPathPen(gs, ntos=lambda v: str(round(v)))
        gs[name].draw(pen)
        cache[name] = pen.getCommands()
    return cache[name]

ATTR = re.compile(r'([\w-]+)="([^"]*)"')
RTL = re.compile(r'[\u0600-\u06ff\u0750-\u077f\ufb50-\ufdff\ufe70-\ufeff]')
RUNS = re.compile(r'(?P<num>[0-9\u0660-\u0669]+(?:[.:,/][0-9\u0660-\u0669]+)*)|(?P<ltr>[A-Za-z\u00c0-\u024f\u0400-\u04ff][^\u0600-\u06ff0-9]*(?<![\s]))|(?P<other>.)', re.S)
FALLBACK = [f'{NM}/noto-sans/files/noto-sans-{a}-700-normal.woff2' for a in ('latin', 'cyrillic', 'latin-ext')]


def _has(entry, c):
    return ord(c) in entry[4] or c.isspace() or 0x200c <= ord(c) <= 0x200f


def _runs(raw, family, rtl):
    """[(font, text, direction)] from left to right: numbers and Latin words keep their own direction inside Arabic."""
    parts = []
    for m in RUNS.finditer(raw):
        kind = 'ltr' if m.group('other') is None or not rtl else 'rtl'
        if m.group('other') is not None and parts and parts[-1][2] == 'mix':
            parts[-1][1] += m.group()
        else:
            parts.append([None, m.group(), 'mix' if m.group('other') is not None else kind])
    out = []
    for _, text, kind in parts:
        d = ('rtl' if rtl else 'ltr') if kind == 'mix' else kind
        main = _pick(family, text)
        seg = []
        for c in text:      # a sign that the font does not have comes from another font
            f = main if _has(main, c) else next((e for e in map(_font, FILES['naskh'] + FILES['figtree'] + [p for p in FALLBACK if os.path.exists(p)]) if _has(e, c)), None)
            if f is None:
                raise ValueError(f'no font for {c!r} in {raw!r}')
            if seg and seg[-1][0] is f:
                seg[-1][1] += c
            else:
                seg.append([f, c, d])
        out += seg if d == 'rtl' or not rtl else seg[::-1]
    return out[::-1] if rtl else out


def _text(m):
    attrs = dict(ATTR.findall(m.group(1)))
    raw = html.unescape(re.sub(r'<[^>]+>', '', m.group(2))).strip()
    if not raw:
        return ''
    size = float(attrs.get('font-size', '16'))
    parts, pen_x = [], 0.0
    for entry, text, d in _runs(raw, attrs.get('font-family', ''), bool(RTL.search(raw)) or attrs.get('direction') == 'rtl'):
        tt, f, gs, upem, cmap, cache = entry
        buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties(); buf.direction = d
        hb.shape(f, buf, {})
        order, k = tt.getGlyphOrder(), size / upem
        inner = 0
        glyphs = []
        for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
            g = _glyph(entry, order[info.codepoint])
            if g:
                glyphs.append(f'<path transform="translate({inner + pos.x_offset} {pos.y_offset})" d="{g}"/>')
            inner += pos.x_advance
        parts.append(f'<g transform="translate({pen_x:.1f} 0) scale({k:.5f} {-k:.5f})">{"".join(glyphs)}</g>')
        pen_x += inner * k
    x = float(attrs.get('x', '0')); y = float(attrs.get('y', '0'))
    anchor = attrs.get('text-anchor', 'start')
    x0 = x - pen_x / 2 if anchor == 'middle' else x - pen_x if anchor == 'end' else x
    keep = ''.join(f' {a}="{attrs[a]}"' for a in ('fill', 'opacity', 'stroke', 'stroke-width') if a in attrs)
    return f'<g{keep} transform="translate({x0:.1f} {y:.1f})">{"".join(parts)}</g>'


def outline(svg: str) -> str:
    return re.sub(r'<text\b([^>]*)>(.*?)</text>', _text, svg, flags=re.S)
