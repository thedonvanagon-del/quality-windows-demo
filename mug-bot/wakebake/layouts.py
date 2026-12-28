import math
from mascot import *

PAL = {
    "hemp":    dict(ink="#1f2a17", body="#f3ecd6", coffee="#1f2a17", glove="#ffffff", shoe="#4f8a3c", tongue="#e07a5f", bg="#e9f0d9", text="#2e5a2a"),
    "sage":    dict(ink="#22301d", body="#8fb07a", coffee="#22301d", glove="#ffffff", shoe="#e5582b", tongue="#f2a07e", bg="#f3ecd6", text="#22301d"),
    "purple":  dict(ink="#241733", body="#f3e7d2", coffee="#241733", glove="#ffffff", shoe="#7b5aa6", tongue="#e88a6f", bg="#efe4f5", text="#4b2f73"),
    "sunset":  dict(ink="#2b1a12", body="#f6c453", coffee="#2b1a12", glove="#ffffff", shoe="#e5582b", tongue="#e5582b", bg="#fbe3c8", text="#2b1a12"),
    "forest":  dict(ink="#132015", body="#f3ecd6", coffee="#132015", glove="#ffffff", shoe="#e6b833", tongue="#e07a5f", bg="#2f5a34", text="#f3ecd6"),
    "brown":   dict(ink="#2b1a12", body="#f6ecdd", coffee="#2b1a12", glove="#ffffff", shoe="#f6ecdd", tongue="#d9644a", bg="#f6ecdd", text="#2b1a12"),
    "mustard": dict(ink="#1d1410", body="#e5582b", coffee="#1d1410", glove="#ffffff", shoe="#e5582b", tongue="#f2a07e", bg="#e6b833", text="#1d1410"),
    "red":     dict(ink="#b3321f", body="#f4efe6", coffee="#b3321f", glove="#ffffff", shoe="#f4efe6", tongue="#e88a6f", bg="#f4efe6", text="#b3321f"),
    "latte":   dict(ink="#3a2416", body="#f0c98c", coffee="#6b3a1e", glove="#ffffff", shoe="#d9443a", tongue="#d9443a", bg="#f8ead2", text="#6b3a1e"),
    "teal":    dict(ink="#1d1410", body="#2f8a83", coffee="#1d1410", glove="#ffffff", shoe="#e5582b", tongue="#f2a07e", bg="#f4ead8", text="#1d1410"),
}


def esc(s):
    return s.replace("&", "&amp;")


def svg(body, bg):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1000" width="1200" height="1000">'
            f'<style>{FACES}</style><rect width="1200" height="1000" fill="{bg}"/>{body}</svg>')


def fit(inner, x, y, maxw):
    return f'<g data-max="{maxw}" data-x="{x}" data-y="{y}">{inner}</g>'


def text(x, y, s, size, font, fill, maxw=1100, spacing=0, anchor="middle"):
    return fit(f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
               f'letter-spacing="{spacing}">{esc(s)}</text>', x, y, maxw)


def arc(cx, cy, r, s, font, fill, span=0.62, em=0.66, maxsize=150, spacing=2, top=True):
    """Text along the top of a circle, sized to fill `span` of the half circle."""
    i = uid("arc")
    length = math.pi * r * span
    size = min(maxsize, length / (len(s) * em))
    d = f"M {cx-r},{cy} A {r},{r} 0 0 1 {cx+r},{cy}" if top else f"M {cx-r},{cy} A {r},{r} 0 0 0 {cx+r},{cy}"
    return (f'<defs><path id="{i}" d="{d}"/></defs><text font-family="{font}" font-size="{size:.0f}" fill="{fill}" letter-spacing="{spacing}">'
            f'<textPath href="#{i}" startOffset="50%" text-anchor="middle">{esc(s)}</textPath></text>')


def ring(cx, cy, r, s, font, fill, size):
    i = uid("ring")
    d = f"M {cx},{cy+r} A {r},{r} 0 1 1 {cx+0.1},{cy+r}"
    return (f'<defs><path id="{i}" d="{d}"/></defs><text font-family="{font}" font-size="{size}" fill="{fill}" letter-spacing="3">'
            f'<textPath href="#{i}" startOffset="50%" text-anchor="middle">{esc(s)}</textPath></text>')


def char(c, body, pose, mood, x=600, y=560, s=0.66):
    kw = {}
    if isinstance(body, dict):
        kw = dict(body); body = kw.pop("body")
    extra = kw.pop("extra", "")
    return f'<g transform="translate({x},{y}) scale({s})">{extra}{character(c, body, pose, mood, **kw)}</g>'


def stars(c, spots):
    return "".join(sparkle(x, y, r, c) for x, y, r in spots)


# ---- the five layouts ----

def banner(c, body, pose, mood, small, big):
    g = char(c, body, pose, mood, 600, 345, 0.72)
    g += stars(c, ((330, 150, 26), (880, 300, 30), (930, 230, 14), (300, 380, 18)))
    g += text(600, 785, small, 50, "Cooper", c["text"], maxw=960, spacing=1)
    g += f'<rect x="130" y="820" width="940" height="140" rx="70" fill="{c["text"]}"/>'
    g += text(600, 920, big, 104, "Cooper", c["bg"], maxw=860, spacing=2)
    return svg(g, c["bg"])


def arched(c, body, pose, mood, title, left, right):
    g = arc(600, 640, 470, title, "Cooper", c["text"], span=0.70, maxsize=140)
    g += char(c, body, pose, mood, 600, 560, 0.62)
    g += text(210, 640, left[0], 44, "FrauncesI", c["text"], maxw=300) + text(210, 690, left[1], 44, "FrauncesI", c["text"], maxw=300)
    g += text(990, 640, right[0], 44, "FrauncesI", c["text"], maxw=300) + text(990, 690, right[1], 44, "FrauncesI", c["text"], maxw=300)
    g += text(210, 790, "Estd.", 50, "FrauncesI", c["text"]) + text(990, 790, "2018", 50, "FrauncesI", c["text"])
    return svg(g, c["bg"])


def ringed(c, body, pose, mood, around, bottom):
    size = min(110, 2 * math.pi * 380 * 0.70 / (len(around) * 0.5))
    g = ring(600, 470, 380, around, "Anton", c["text"], int(size))
    g += char(c, body, pose, mood, 600, 455, 0.60)
    g += text(600, 950, bottom, 56, "Fraunces", c["text"], maxw=900, spacing=3)
    return svg(g, c["bg"])


def stacked(c, body, pose, mood, l1, l2):
    g = text(600, 150, l1, 120, "Cooper", c["text"], maxw=1080, spacing=2)
    g += text(600, 270, l2, 120, "Cooper", c["text"], maxw=1080, spacing=2)
    g += char(c, body, pose, mood, 600, 560, 0.66)
    g += text(170, 620, "EST.", 54, "Cooper", c["text"]) + text(1030, 620, "2018", 54, "Cooper", c["text"])
    g += stars(c, ((190, 760, 26), (1010, 760, 26), (260, 440, 16), (940, 440, 16)))
    return svg(g, c["bg"])


def smallbig(c, body, pose, mood, small, big):
    g = text(600, 70, small, 54, "Bowlby", c["text"], spacing=4)
    g += arc(600, 800, 580, big, "Cooper", c["text"], span=0.60, maxsize=140)
    g += char(c, body, pose, mood, 600, 600, 0.64)
    g += stars(c, ((170, 520, 26), (1030, 500, 30), (220, 760, 16), (990, 760, 18)))
    return svg(g, c["bg"])
