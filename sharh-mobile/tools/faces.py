"""No eyes and no mouths in the pictures of this app (owner, 2027-01-02: the client does not want them, for religious reasons).
People and animals. Eyebrows go too: without eyes they look like closed eyes. The pictures come from Yusr, so this runs
after tools/from-yusr.sh has copied them; running it again changes nothing.   python3 tools/faces.py"""
import glob, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public", "img")
N = r'-?[\d.]+'
EYE = rf'<ellipse cx="{N}" cy="{N}" rx="{N}" ry="{N}" fill="#1F1614"(?:/>|>.*?</ellipse>)'
DOT = '|'.join(f'r="{r}" fill="#{c}"' for r, c in (("5", "2A2320"), ("2.6", "1E1A17"), ("5.5", "23272D"), ("6", "15120D"), ("5", "1B1F24"), ("3", "22262B"), ("3.5", "22262B"), ("4", "22262B"), ("5", "22262B"), ("6", "22262B")))
RULES = [
    (rf'<path d="[^"]*" fill="none" stroke="#\w+" stroke-width="(?:5|4\.4)" stroke-linecap="round" stroke-linejoin="round"/>(?={EYE})', ''),  # eyebrows
    (EYE, ''),
    (r'<path d="[^"]*" fill="none" stroke="#8E3A3A"[^>]*/>', ''),  # mouth
    # people drawn by hand in single pictures
    (r'<path d="M206,282 q8,6 16,0 M232,282 q8,6 16,0"[^>]*/>', ''),  # asleep
    (rf'<path d="M{N},{N} q8,7 16,0 M{N},{N} q8,6 15,-1"[^>]*/>', ''),
    (r'<path d="M204,322 q9,6 17,-2"[^>]*/>', ''), (r'<ellipse cx="212" cy="323" rx="10" ry="8" fill="#6B2A22"/>', ''),
    (rf'<path d="M{N},{N} q7,7 14,0 M{N},{N} q7,7 14,0 M{N},{N} q8,7 16,0"[^>]*/>', ''),
    (r'<circle cx="\d+" cy="136" r="5" fill="#3A2A28"/>', ''), (r'<path d="M332,158 Q346,170 358,156"[^>]*/>', ''),  # the runner
    (r'<ellipse cx="\d+" cy="27\d" rx="[97]" ry="8" fill="#FFFDF6"/>', ''), (r'<circle cx="\d+" cy="27\d" r="4.5" fill="#1F1614"/>', ''),  # the thief
    (r'<path d="M-21,0 q6,-7 12,0 M9,0 q6,-7 12,0"[^>]*/>', ''), (r'<circle cx="-?14" cy="0" r="4.5" fill="#3A2A1A"/>', ''), (r'<path d="M-(?:10,22 Q0,12 10,22|9,18 Q0,27 9,18)"[^>]*/>', ''),  # babies
    (r'<ellipse cx="4" cy="14" rx="14" ry="10" fill="#7A2A2A"/><circle cx="-12" cy="-6" r="3.5" fill="#1E1A17"/><circle cx="14" cy="-10" r="3.5" fill="#1E1A17"/>', ''),  # at the dentist
    # a smiling face in a speech bubble -> a heart
    (rf'(<circle cx="({N})" cy="({N})" r="20" fill="#\w+"/>)<circle cx="{N}" cy="{N}" r="3" fill="#2A211B"/><circle cx="{N}" cy="{N}" r="3" fill="#2A211B"/><path d="[^"]*" stroke="#2A211B"[^>]*/>',
     r'\1<path transform="translate(\2,\3)" d="M0,11 C-16,0 -10,-11 -4,-9 Q-1,-8 0,-4 Q1,-8 4,-9 C10,-11 16,0 0,11 Z" fill="#FFFFFF"/>'),
    # animals
    (r'<circle cx="-78" cy="-8" r="8" fill="#FFFFFF"/><circle cx="-78" cy="-8" r="4" fill="#1E1A17"/>', ''),
    (r'<circle cx="130" cy="342" r="10" fill="#FFF"/>', ''), (r'<circle cx="138" cy="-172" r="8" fill="#FFF"/>', ''),
    (r'<circle cx="120" cy="-86" r="4" fill="#FFFFFF"/>', ''), (r'<circle cx="470" cy="290" r="6" fill="#2A2620"/>', ''), (r'<circle cx="462" cy="258" r="6" fill="#2A2320"/>', ''),
    (rf'<circle cx="{N}" cy="{N}" (?:{DOT})/>', ''),
    (r'<path d="M-216,-288 Q-202,-284 -190,-288"[^>]*/>', ''),  # camel
    (r'<path d="M146,-154 q4,22 -8,26 q-12,-2 -6,-24 Z"[^>]*/>', ''),  # dog
    (r'<path d="M0,22 v7 q-8,8 -14,1 M0,29 q8,8 14,1"[^>]*/>', ''), (r'<path d="M-30,-18 l20,7 M30,-18 l-20,7"[^>]*/>', ''),  # lion
    (r'<path d="M-22,-6 l8,8 M-14,-6 l-8,8"[^>]*/>', ''),  # dead fish
    (r'<path d="M470,262 q6,16 -2,20 q-10,-2 -4,-18 Z"[^>]*/>', ''),  # a donkey's tear
]
RULES = [(re.compile(a, re.S), b) for a, b in RULES]
# the word «teeth»: one tooth instead of an open mouth
TOOTH = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 480" width="640" height="480"><rect width="640" height="480" fill="#E8E4D9"/><circle cx="320" cy="240" r="200" fill="#F7F3EA"/>'
         '<path d="M320,138 C282,104 206,106 200,182 C196,236 222,262 232,316 C240,362 250,392 270,390 C294,386 288,300 320,300 C352,300 346,386 370,390 C390,392 400,362 408,316 C418,262 444,236 440,182 C434,106 358,104 320,138 Z" fill="#FFFFFF" stroke="#C9D3DB" stroke-width="7" stroke-linejoin="round"/>'
         '<path d="M240,172 C246,148 262,140 282,142" fill="none" stroke="#DCE8F0" stroke-width="12" stroke-linecap="round"/><path d="M320,138 Q336,154 358,158" fill="none" stroke="#C9D3DB" stroke-width="6" stroke-linecap="round"/></svg>')
n = 0
for f in glob.glob(os.path.join(ROOT, "**", "*.svg"), recursive=True):
    with open(f, encoding="utf-8") as h:
        old = h.read()
    new = TOOTH if f.endswith("u15_w_teeth.svg") else old
    for a, b in RULES:
        new = a.sub(b, new)
    if new != old:
        n += 1
        with open(f, "w", encoding="utf-8") as h:
            h.write(new)
print("faces:", n, "pictures changed")
