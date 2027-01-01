"""Level 3, Unit 6: pictures u6_*."""
from b3kit import *


def leave():
    """A young scientist leaves with a suitcase; a plane takes off behind."""
    from travel import bag
    g = sky("#BFD9EE", "#F3EBDD") + cloud(120, 80, 0.8) + cloud(540, 150, 0.6) + '<rect y="380" width="640" height="100" fill="#C9B79A"/>'
    g += '<g transform="translate(430 120) rotate(-16)"><path d="M-110,0 Q-110,-22 -70,-22 H78 Q116,-18 120,0 Q116,16 78,18 H-80 Q-110,18 -110,0 Z" fill="#FFFFFF" stroke="#C7D2DA" stroke-width="3"/><path d="M-106,-10 L-128,-58 H-102 L-70,-20 Z" fill="#2F6DB5"/><path d="M-10,8 L-58,62 H-28 L40,10 Z" fill="#DDE6EC" stroke="#C7D2DA" stroke-width="3"/><path d="M-60,-6 h130" stroke="#2F6DB5" stroke-width="8" stroke-dasharray="9 9"/></g>'
    return svg(g + person("man3", 250, 500, 1.08, "stand", 1, turn=1) + bag(120, 424, 0.75))


def lab():
    """A scientist in a laboratory with glass vessels and a microscope."""
    g = '<rect width="640" height="480" fill="#E3EEF2"/><rect x="400" y="60" width="200" height="130" rx="8" fill="#FFFFFF" stroke="#B9CBD4" stroke-width="6"/><path d="M424,160 L462,120 L500,140 L572,84" fill="none" stroke="#2E7D6B" stroke-width="7"/>'
    g += person("doc", 220, 490, 1.06, "stand", 1, turn=1)
    g += '<rect y="384" width="640" height="26" fill="#F7FAFB" stroke="#B9CBD4" stroke-width="3"/><rect y="410" width="640" height="70" fill="#8FA9B5"/>'
    for cx, c in ((400, "#E58B2A"), (470, "#3B8FC2")):
        g += f'<path d="M{cx - 9},300 h18 v30 l26,48 q2,6 -5,6 h-60 q-7,0 -5,-6 l26,-48 Z" fill="#FFFFFF" fill-opacity=".8" stroke="#8FA9B5" stroke-width="4"/><path d="M{cx - 20},356 h40 l12,24 h-64 Z" fill="{c}"/>'
    g += '<path d="M540,384 h70 M556,384 q56,-20 30,-76" fill="none" stroke="#33424C" stroke-width="13"/><rect x="556" y="262" width="24" height="76" rx="8" transform="rotate(-20 568 300)" fill="#33424C"/><rect x="536" y="350" width="46" height="8" fill="#33424C"/>'
    return svg(g)


M = {"u6_leave": leave(), "u6_lab": lab()}
