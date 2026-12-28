import math
from mascot import character, sparkle, hemp_leaf, uid, st, FACES, glove
from layouts import esc, fit

def svg(body, bg="#ffffff", w=1000, h=1000):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'<style>{FACES}</style><rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>')

def text(x, y, s, size, font, fill, maxw=900, spacing=0, extra=""):
    return fit(f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}" text-anchor="middle" '
               f'letter-spacing="{spacing}" {extra}>{esc(s)}</text>', x, y, maxw)

def arc(cx, cy, r, s, size, font, fill, top=True, spacing=4):
    i = uid("a")
    d = f"M {cx-r},{cy} A {r},{r} 0 0 1 {cx+r},{cy}" if top else f"M {cx-r},{cy} A {r},{r} 0 0 0 {cx+r},{cy}"
    return (f'<defs><path id="{i}" d="{d}"/></defs><text font-family="{font}" font-size="{size}" fill="{fill}" letter-spacing="{spacing}">'
            f'<textPath href="#{i}" startOffset="50%" text-anchor="middle">{esc(s)}</textPath></text>')

def rays(cx, cy, r0, r1, n, color, w=10, a0=0, a1=360):
    out = []
    for k in range(n):
        a = math.radians(a0 + (a1 - a0) * k / n)
        out.append(f'<line x1="{cx+r0*math.cos(a):.0f}" y1="{cy+r0*math.sin(a):.0f}" x2="{cx+r1*math.cos(a):.0f}" y2="{cy+r1*math.sin(a):.0f}" '
                   f'stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>')
    return "".join(out)

def char(c, body, pose, mood, x, y, s, **kw):
    return f'<g transform="translate({x},{y}) scale({s})">{character(c, body, pose, mood, **kw)}</g>'

# palettes
BROWN = dict(ink="#2b1a12", body="#f6ecdd", coffee="#2b1a12", glove="#ffffff", shoe="#e5582b", tongue="#e5582b")
GREEN = dict(ink="#1f2a17", body="#8fb07a", coffee="#1f2a17", glove="#ffffff", shoe="#e6b833", tongue="#e07a5f")
ORANGE = dict(ink="#1d1410", body="#e5582b", coffee="#1d1410", glove="#ffffff", shoe="#e5582b", tongue="#f2a07e")
CREAM = dict(ink="#1d1410", body="#f3ecd6", coffee="#1d1410", glove="#ffffff", shoe="#2f8a83", tongue="#e07a5f")


def logo1():
    """The Bean Buddha: a relaxed coffee-bean mascot lifting a steaming mug overhead, like the original Buddha lifting a bean."""
    ink, bg = "#2b1a12", "#f6ecdd"
    c = dict(BROWN, body="#c98b4f")
    g = rays(500, 150, 120, 200, 15, ink, 9, 200, 340 + 140/14)
    g += char(c, "bean", "cheer", "open", 500, 430, 0.68, lid=0.35)
    # mug held overhead between the two raised gloves
    g += (f'<g transform="translate(500,190)" {st(c, 8)}>'
          f'<path d="M60,-30 c46,-2 46,64 0,60" fill="none" stroke-width="22"/><path d="M60,-30 c46,-2 46,64 0,60" fill="none" stroke="#f6ecdd" stroke-width="8"/>'
          f'<path d="M-70,-50 H70 V40 Q70,64 46,64 H-46 Q-70,64 -70,40 Z" fill="#f6ecdd"/>'
          f'<ellipse cx="0" cy="-50" rx="70" ry="14" fill="{ink}"/>'
          f'<path d="M-30,-70 c-14,-16 14,-26 0,-44 M10,-70 c-14,-16 14,-26 0,-44" fill="none" stroke-width="7"/></g>')
    g += text(500, 860, "BUDDHA BEANS", 120, "Cooper", ink, 920, 2)
    g += text(500, 935, "COFFEE CO.", 56, "Bowlby", "#e5582b", 600, 12)
    g += text(170, 560, "EST.", 48, "FrauncesI", ink) + text(830, 560, "2018", 48, "FrauncesI", ink)
    return svg(g, bg)


def logo2():
    """Circle badge: walking teacup inside a ring of type."""
    ink, bg, ring = "#1d1410", "#e6b833", "#1d1410"
    g = f'<circle cx="500" cy="500" r="440" fill="{ring}"/><circle cx="500" cy="500" r="330" fill="{bg}" stroke="#f3ecd6" stroke-width="10"/>'
    g += arc(500, 500, 365, "BUDDHA BEANS COFFEE CO.", 60, "Cooper", "#f3ecd6", True, 4)
    g += arc(500, 500, 400, "• HEMP INFUSED • EST. 2018 •", 46, "Bowlby", "#f3ecd6", False, 8)
    g += char(ORANGE, "teacup", "wave", "open", 500, 470, 0.5)
    g += sparkle(250, 380, 22, dict(ink=ink)) + sparkle(760, 420, 26, dict(ink=ink))
    return svg(g, "#f3ecd6")


def logo3():
    """Stacked wordmark with the mug mascot peeking over the top, gloves gripping the letters."""
    ink, bg, fill = "#1f2a17", "#e9f0d9", "#4f8a3c"
    g = char(dict(GREEN, body="#f3ecd6"), "mug", "wave", "open", 500, 300, 0.5, shades=True)
    g += f'<rect x="80" y="470" width="840" height="190" rx="30" fill="{bg}"/>'
    base = 'font-family="Cooper" font-size="190" text-anchor="middle" letter-spacing="4"'
    g += fit(f'<text x="510" y="640" {base} fill="{ink}">BUDDHA</text><text x="500" y="630" {base} fill="{fill}" stroke="{ink}" stroke-width="10" paint-order="stroke">BUDDHA</text>', 500, 630, 880)
    g += fit(f'<text x="510" y="830" {base} fill="{ink}">BEANS</text><text x="500" y="820" {base} fill="#e6b833" stroke="{ink}" stroke-width="10" paint-order="stroke">BEANS</text>', 500, 820, 760)
    g += text(500, 920, "COFFEE CO. • EST. 2018", 44, "Bowlby", ink, 700, 8)
    return svg(g, bg)


def logo4():
    """Retro sunrise arch emblem (from the Wake & Bake sunrise), mascot cup rising with the sun."""
    ink, bg, sun, ray = "#2b1a12", "#fbe3c8", "#f6c453", "#e5582b"
    cid = uid("arch")
    shape = "M170,700 V420 a330,330 0 0 1 660,0 V700 Z"
    g = f'<clipPath id="{cid}"><path d="{shape}"/></clipPath><g clip-path="url(#{cid})"><rect width="1000" height="1000" fill="#fff4e4"/>'
    g += "".join(f'<path d="M500,640 L{500+700*math.cos(math.radians(a)):.0f},{640+700*math.sin(math.radians(a)):.0f} L{500+700*math.cos(math.radians(a+7)):.0f},{640+700*math.sin(math.radians(a+7)):.0f} Z" fill="{ray}"/>' for a in range(180, 360, 14))
    g += f'<circle cx="500" cy="640" r="200" fill="{sun}"/>'
    g += char(dict(CREAM, body="#f3ecd6", shoe="#e5582b"), "teacup", "cheer", "open", 500, 540, 0.42)
    g += f'</g><path d="{shape}" fill="none" stroke="{ink}" stroke-width="14"/>'
    g += f'<rect x="120" y="700" width="760" height="130" rx="20" fill="{ink}"/>'
    g += text(500, 795, "BUDDHA BEANS", 96, "Bagel", "#fbe3c8", 700, 2)
    g += text(500, 900, "COFFEE CO. • EST 2018", 46, "Bowlby", ray, 700, 10)
    return svg(g, bg)


def logo5():
    """Postage-stamp seal: crossed hemp leaf and coffee bean behind a smiling bean face, scalloped edge."""
    ink, bg, accent = "#241733", "#efe4f5", "#7b5aa6"
    n, R1, R2 = 40, 440, 410
    pts = []
    for k in range(n * 2):
        r = R1 if k % 2 == 0 else R2
        a = math.radians(k * 180 / n)
        pts.append(f"{500+r*math.cos(a):.0f},{500+r*math.sin(a):.0f}")
    g = f'<polygon points="{" ".join(pts)}" fill="{accent}"/>'
    g += f'<circle cx="500" cy="500" r="385" fill="{bg}" stroke="{ink}" stroke-width="8"/><circle cx="500" cy="500" r="265" fill="none" stroke="{ink}" stroke-width="4"/>'
    g += arc(500, 500, 290, "BUDDHA BEANS", 62, "Cooper", ink, True, 8)
    g += arc(500, 500, 330, "SMALL BATCH • COFFEE CO.", 38, "Bowlby", accent, False, 6)
    g += hemp_leaf(500, 470, 1.0, "#7b5aa6", ink, -35)
    g += char(dict(BROWN, body="#c98b4f", ink=ink), "bean", "peace", "smile", 500, 470, 0.38, lid=0.4)
    g += sparkle(290, 500, 16, dict(ink=ink)) + sparkle(710, 500, 16, dict(ink=ink))
    return svg(g, bg)


LOGOS = [("The Bean Buddha", logo1), ("Circle Badge", logo2), ("Peekaboo Wordmark", logo3), ("Sunrise Arch", logo4), ("Purple Seal", logo5)]
