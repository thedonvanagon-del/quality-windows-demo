"""Type-only mugs."""
import math
from mascot import FACES, hemp_leaf, sparkle, uid
from layouts import svg, text, fit, esc, arc


def shadow_text(x, y, s, size, font, fill, shadow, depth=10, outline=None, ow=0, maxw=1100, spacing=0):
    base = f'font-family="{font}" font-size="{size}" text-anchor="middle" letter-spacing="{spacing}"'
    o = (f'stroke="{outline}" stroke-width="{ow}" stroke-linejoin="round" paint-order="stroke"' if outline else "")
    g = "".join(f'<text x="{x+i}" y="{y+i}" {base} fill="{shadow}" {o.replace(outline or "_", shadow) if outline else ""}>{esc(s)}</text>'
                for i in range(depth, 0, -2))
    g += f'<text x="{x}" y="{y}" {base} fill="{fill}" {o}>{esc(s)}</text>'
    return fit(g, x, y, maxw)


def groovy(bg, colors, ink, l1, l2, small):
    """70s: stacked chunky letters over rainbow stripes."""
    stripes = "".join(f'<rect x="0" y="{620+i*48}" width="1200" height="34" fill="{c}"/>' for i, c in enumerate(colors))
    g = stripes
    g += shadow_text(600, 330, l1, 230, "Shrikhand", colors[0], ink, 14, ink, 14)
    g += shadow_text(600, 560, l2, 230, "Shrikhand", colors[2], ink, 14, ink, 14)
    g += text(600, 120, small, 52, "Righteous", ink, spacing=8)
    return svg(g, bg)


def neon(bg, c1, c2, l1, l2, small):
    glow = '<defs><filter id="gl" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="10" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'
    def n(x, y, s, size, font, col):
        base = f'font-family="{font}" font-size="{size}" text-anchor="middle"'
        return fit(f'<g filter="url(#gl)"><text x="{x}" y="{y}" {base} fill="none" stroke="{col}" stroke-width="{size*0.06:.0f}">{esc(s)}</text></g>'
                   f'<text x="{x}" y="{y}" {base} fill="none" stroke="#ffffff" stroke-width="{size*0.02:.0f}">{esc(s)}</text>', x, y, 1080)
    g = glow + f'<rect x="60" y="60" width="1080" height="880" rx="80" fill="none" stroke="{c2}" stroke-width="6" filter="url(#gl)"/>'
    g += n(600, 400, l1, 230, "Yellowtail", c1) + n(600, 640, l2, 230, "Yellowtail", c2)
    g += n(600, 830, small, 64, "Monoton", c1)
    return svg(g, bg)


def varsity(bg, fill, ink, top, mid, bottom, low=None):
    g = arc(600, 640, 470, top, "Graduate", fill, span=0.62, maxsize=150)
    g = g.replace('<text ', f'<text stroke="{ink}" stroke-width="8" paint-order="stroke" stroke-linejoin="round" ', 1)
    g += shadow_text(600, 620, mid, 250, "Graduate", fill, ink, 12, ink, 12)
    g += text(600, 800, bottom, 64, "Graduate", low or ink, spacing=10)
    g += hemp_leaf(180, 760, 0.6, fill, ink, -20) + hemp_leaf(1020, 760, 0.6, fill, ink, 20)
    return svg(g, bg)


def sunrise(bg, sun, rays_c, ink, l1, l2, small):
    cid = uid("sun")
    rays = "".join(f'<path d="M600,620 L{600+700*math.cos(math.radians(a)):.0f},{620+700*math.sin(math.radians(a)):.0f} '
                   f'L{600+700*math.cos(math.radians(a+7)):.0f},{620+700*math.sin(math.radians(a+7)):.0f} Z" fill="{rays_c}"/>'
                   for a in range(180, 360, 14))
    g = rays + f'<clipPath id="{cid}"><circle cx="600" cy="620" r="260"/></clipPath><circle cx="600" cy="620" r="260" fill="{sun}"/>'
    g += f'<g clip-path="url(#{cid})">' + "".join(f'<rect x="300" y="{560+i*42+i*i*3}" width="600" height="{10+i*5}" fill="{bg}"/>' for i in range(6)) + "</g>"
    g += f'<rect x="0" y="620" width="1200" height="380" fill="{bg}"/>'
    g += shadow_text(600, 770, l1, 170, "Bagel", ink, rays_c, 0, maxw=1100)
    g += shadow_text(600, 900, l2, 84, "Bagel", ink, rays_c, 0, maxw=1080)
    if small:
        g += text(600, 960, small, 46, "Righteous", rays_c, spacing=10)
    return svg(g, bg)


def label(bg, ink, accent, top, big, bottom, sub):
    g = (f'<rect x="150" y="70" width="900" height="860" rx="40" fill="none" stroke="{ink}" stroke-width="10"/>'
         f'<rect x="175" y="95" width="850" height="810" rx="28" fill="none" stroke="{ink}" stroke-width="3"/>')
    g += text(600, 200, top, 56, "Rye", ink, maxw=780, spacing=6)
    g += f'<line x1="250" y1="235" x2="950" y2="235" stroke="{ink}" stroke-width="4"/>'
    g += hemp_leaf(600, 430, 1.05, accent, ink)
    g += text(600, 680, big, 120, "Rye", ink, maxw=800)
    g += f'<line x1="250" y1="730" x2="950" y2="730" stroke="{ink}" stroke-width="4"/>'
    g += text(600, 800, bottom, 50, "Fraunces", accent, maxw=780, spacing=6)
    g += text(600, 870, sub, 36, "Rye", ink, maxw=700, spacing=6)
    return svg(g, bg)


def stamp_words(bg, ink, accent, lines, leaf=True):
    g = ""
    n = len(lines)
    y0 = 500 - (n - 1) * 70
    for i, (t, col) in enumerate(lines):
        g += shadow_text(600, y0 + i * 150, t, 150, "Bagel", accent if col else bg, ink, 10, ink, 12)
    if leaf:
        g += hemp_leaf(160, 220, 0.7, accent, ink, -25) + hemp_leaf(1040, 220, 0.7, accent, ink, 25)
        g += hemp_leaf(160, 860, 0.5, accent, ink, -150) + hemp_leaf(1040, 860, 0.5, accent, ink, 150)
    return svg(g, bg)
