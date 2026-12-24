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
def _text(m):
    attrs = dict(ATTR.findall(m.group(1)))
    raw = html.unescape(re.sub(r'<[^>]+>', '', m.group(2)))
    if not raw.strip():
        return ''
    entry = _pick(attrs.get('font-family', ''), raw)
    tt, f, gs, upem, cmap, cache = entry
    buf = hb.Buffer(); buf.add_str(raw); buf.guess_segment_properties()
    hb.shape(f, buf, {})
    order = tt.getGlyphOrder()
    size = float(attrs.get('font-size', '16')); k = size / upem
    total = sum(p.x_advance for p in buf.glyph_positions)
    x = float(attrs.get('x', '0')); y = float(attrs.get('y', '0'))
    anchor = attrs.get('text-anchor', 'start')
    x0 = x - total * k / 2 if anchor == 'middle' else x - total * k if anchor == 'end' else x
    parts, pen_x = [], 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        d = _glyph(entry, order[info.codepoint])
        if d:
            gx, gy = pen_x + pos.x_offset, pos.y_offset
            parts.append(f'<path transform="translate({gx} {gy})" d="{d}"/>')
        pen_x += pos.x_advance
    keep = ''.join(f' {a}="{attrs[a]}"' for a in ('fill', 'opacity', 'stroke', 'stroke-width') if a in attrs)
    return f'<g{keep} transform="translate({x0:.1f} {y:.1f}) scale({k:.5f} {-k:.5f})">{"".join(parts)}</g>'

def outline(svg: str) -> str:
    return re.sub(r'<text\b([^>]*)>(.*?)</text>', _text, svg, flags=re.S)
