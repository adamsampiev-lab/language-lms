"""Level 3, Unit 7: pictures u7_*."""
from b3kit import *


def _bed(y=0):
    return (f'<rect x="60" y="{236 + y}" width="26" height="200" rx="8" fill="#7E4E2B"/><rect x="72" y="{352 + y}" width="510" height="56" rx="10" fill="#F4EEE2"/><rect x="72" y="{400 + y}" width="510" height="26" rx="6" fill="#8A5A34"/>'
            f'<path d="M92,{424 + y} V{456 + y} M560,{424 + y} V{456 + y}" stroke="#5E3A1E" stroke-width="18"/><rect x="88" y="{308 + y}" width="150" height="58" rx="26" fill="#FFFFFF" stroke="#DDD5C4" stroke-width="3"/>')


def _sleeper(mouth):
    """A man asleep on his side of the bed, head on the pillow, under a blanket."""
    hx, hy = 186, 300
    face = (f'<ellipse cx="{hx}" cy="{hy}" rx="46" ry="42" fill="#F2BE8E"/><path d="M{hx - 44},{hy + 8} Q{hx - 58},{hy - 50} {hx - 4},{hy - 50} Q{hx + 28},{hy - 50} {hx + 34},{hy - 30} Q{hx - 6},{hy - 36} {hx - 26},{hy + 2} Z" fill="#5A3A28"/>'
            f'<path d="M{hx - 30},{hy + 20} Q{hx - 12},{hy + 52} {hx + 22},{hy + 36} Q{hx + 42},{hy + 24} {hx + 42},{hy + 8} Q{hx + 18},{hy + 24} {hx - 30},{hy + 10} Z" fill="#5A3A28"/>'
            f'<path d="M{hx - 8},{hy - 6} q8,7 16,0 M{hx + 18},{hy - 8} q8,6 15,-1" fill="none" stroke="#3A2A20" stroke-width="4" stroke-linecap="round"/>{mouth}')
    return face + '<path d="M222,352 Q250,284 330,290 Q450,276 560,318 Q584,330 582,376 L582,404 H214 Q206,372 222,352 Z" fill="#2F6DB5"/><path d="M222,352 Q250,284 290,288 L286,404 H214 Q206,372 222,352 Z" fill="#DCE8F4"/><path d="M360,300 Q352,350 362,404 M470,300 Q462,350 472,404" stroke="#26599A" stroke-width="4" fill="none"/>'


def _night():
    return '<rect width="640" height="480" fill="#33456B"/><rect y="436" width="640" height="44" fill="#26344F"/><rect x="404" y="52" width="176" height="150" rx="6" fill="#16213A" stroke="#8A5A34" stroke-width="10"/><path d="M520,92 a30,30 0 1 0 22,48 a24,24 0 0 1 -22,-48" fill="#F7E3A1"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="3.5" fill="#FFF6D6"/>' for x, y in ((436, 90), (462, 150), (440, 176), (486, 110)))


def sleep():
    m = '<path d="M204,322 q9,6 17,-2" fill="none" stroke="#8C3B2E" stroke-width="4" stroke-linecap="round"/>'
    return svg(_night() + _bed() + _sleeper(m) + '<text x="262" y="236" font-family="Arial" font-weight="700" font-size="34" fill="#DCE8F4">z</text><text x="292" y="200" font-family="Arial" font-weight="700" font-size="46" fill="#DCE8F4">z</text>')


def snore():
    m = '<ellipse cx="212" cy="323" rx="10" ry="8" fill="#6B2A22"/>'
    return svg(_night() + _bed() + _sleeper(m) + '<path d="M248,300 q26,-20 50,-2 M252,268 q36,-28 70,-2 M258,236 q46,-36 90,-2" fill="none" stroke="#F7E3A1" stroke-width="7" stroke-linecap="round"/>')


def dream():
    m = '<path d="M204,322 q9,6 17,-2" fill="none" stroke="#8C3B2E" stroke-width="4" stroke-linecap="round"/>'
    c = '<circle cx="250" cy="240" r="9" fill="#FFFFFF"/><circle cx="270" cy="216" r="14" fill="#FFFFFF"/><path d="M300,190 Q262,176 282,138 Q272,92 322,88 Q344,44 400,62 Q446,34 488,66 Q546,64 544,112 Q580,146 540,176 Q520,212 474,196 Q430,220 388,198 Q334,216 300,190 Z" fill="#FFFFFF"/><path d="M316,182 L372,110 L410,156 L440,122 L500,182 Z" fill="#7FB58A"/><circle cx="470" cy="96" r="16" fill="#F2B93B"/><path d="M340,104 q10,-10 18,0 q10,-10 18,0" fill="none" stroke="#33456B" stroke-width="4"/>'
    return svg('<rect width="640" height="480" fill="#33456B"/><rect y="436" width="640" height="44" fill="#26344F"/>' + _bed() + _sleeper(m) + c)


M = {"u7_sleep": sleep(), "u7_snore": snore(), "u7_dream": dream()}
