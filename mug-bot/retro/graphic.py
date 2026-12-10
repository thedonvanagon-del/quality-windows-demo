import base64, math, os
FP = os.path.abspath("node_modules/@fontsource")
def f(p, w="400"): return f"file://{FP}/{p}/files/{p}-latin-{w}-normal.woff2"
FACES = "".join(f"@font-face{{font-family:'{k}';src:url('{v}');}}" for k, v in
                {"Bagel": f("bagel-fat-one"), "Righteous": f("righteous"), "Shrikhand": f("shrikhand"), "Cooper": f("caprasimo")}.items())
def img(name):
    return base64.b64encode(open(name, "rb").read()).decode()
FIG, FIGW = img("buddha-figure.png"), img("buddha-figure-white.png")
FIG_RATIO = 320 / 140  # approx h/w, corrected below
from PIL import Image
_w, _h = Image.open("buddha-figure.png").size
FIG_RATIO = _h / _w

def svg(body, bg):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1000" width="1200" height="1000"><style>{FACES}</style>'
            f'<rect width="1200" height="1000" fill="{bg}"/>{body}</svg>')

def fit(inner, x, y, maxw):
    return f'<g data-max="{maxw}" data-x="{x}" data-y="{y}">{inner}</g>'

def t(x, y, s, size, font, fill, maxw=1100, sp=0):
    return fit(f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}" text-anchor="middle" letter-spacing="{sp}">{s.replace("&","&amp;")}</text>', x, y, maxw)

def buddha(cx, bottom, h, white=False):
    w = h / FIG_RATIO
    return f'<image href="data:image/png;base64,{FIGW if white else FIG}" x="{cx-w/2:.0f}" y="{bottom-h:.0f}" width="{w:.0f}" height="{h:.0f}"/>'

def rays(cx, cy, color, step=14, width=7, a0=180, a1=360, R=900):
    return "".join(f'<path d="M{cx},{cy} L{cx+R*math.cos(math.radians(a)):.0f},{cy+R*math.sin(math.radians(a)):.0f} '
                   f'L{cx+R*math.cos(math.radians(a+width)):.0f},{cy+R*math.sin(math.radians(a+width)):.0f} Z" fill="{color}"/>'
                   for a in range(a0, a1, step))


def d1():
    """Buddha rising in a striped sunset."""
    bg, sun, ray, ink = "#fbe3c8", "#f6c453", "#e5582b", "#2b1a12"
    g = rays(600, 600, ray)
    g += f'<clipPath id="s"><circle cx="600" cy="600" r="250"/></clipPath><circle cx="600" cy="600" r="250" fill="{sun}"/>'
    g += '<g clip-path="url(#s)">' + "".join(f'<rect x="300" y="{560+i*40+i*i*3}" width="600" height="{10+i*5}" fill="{ray}"/>' for i in range(5)) + "</g>"
    g += buddha(600, 600, 400)
    g += f'<rect x="0" y="600" width="1200" height="400" fill="{bg}"/>'
    g += t(600, 790, "BUDDHA BEANS", 160, "Bagel", ink)
    g += t(600, 905, "RISE & GRIND", 84, "Bagel", ray, sp=6)
    return svg(g, bg)


def d2():
    """70s rainbow arcs."""
    bg, ink = "#f6ecdd", "#2b1a12"
    cols = ["#c8372d", "#e5582b", "#f0a33a", "#f6c453", "#4f8a3c", "#2f6f8a"]
    g = "".join(f'<path d="M{600-r},560 a{r},{r} 0 0 1 {2*r},0" fill="none" stroke="{c}" stroke-width="44"/>'
                for r, c in zip(range(470, 170, -54), cols))
    g += buddha(600, 560, 300)
    g += t(600, 730, "BUDDHA BEANS", 170, "Bagel", ink)
    g += t(600, 840, "GOOD VIBES BREWING", 70, "Righteous", "#e5582b", sp=10)
    return svg(g, bg)


def d3():
    """Layered mountains, a nod to high-altitude single origins."""
    bg, sky, ink = "#e9f0d9", "#f6c453", "#1f2a17"
    g = f'<circle cx="600" cy="330" r="190" fill="{sky}"/>'
    layers = [("#8fb07a", "M0,520 L180,330 L330,460 L520,250 L700,450 L880,280 L1060,430 L1200,330 V640 H0 Z"),
              ("#4f8a3c", "M0,600 L240,410 L420,540 L640,360 L860,560 L1040,430 L1200,520 V680 H0 Z"),
              ("#2e5a2a", "M0,680 L300,520 L560,650 L820,500 L1200,660 V720 H0 Z")]
    g += "".join(f'<path d="{d}" fill="{c}"/>' for c, d in layers)
    g += f'<path d="M520,250 l-50,52 h100 z M880,280 l-46,48 h92 z" fill="#fbf8f2"/>'
    g += f'<rect x="0" y="718" width="1200" height="282" fill="{bg}"/>'
    g += t(600, 840, "BUDDHA BEANS", 150, "Bagel", ink)
    g += t(600, 940, "GROWN HIGH  •  ROASTED LOW", 62, "Righteous", "#4f8a3c", sp=8)
    return svg(g, bg)


def d4():
    """A giant coffee bean as the sun."""
    bg, bean, ray, ink = "#2b1a12", "#c98b4f", "#e5582b", "#fbe3c8"
    g = rays(600, 470, ray, 12, 5, 0, 360)
    g += f'<circle cx="600" cy="470" r="285" fill="{bg}"/>'
    g += (f'<g transform="rotate(-25 600 470)"><ellipse cx="600" cy="470" rx="190" ry="250" fill="{bean}"/>'
          f'<path d="M640,230 C540,360 700,500 590,710" fill="none" stroke="{bg}" stroke-width="30" stroke-linecap="round"/></g>')
    g += f'<rect x="0" y="760" width="1200" height="240" fill="{bg}"/>'
    g += t(600, 880, "BUDDHA BEANS", 150, "Bagel", ink)
    g += t(600, 960, "FRESH ROASTED DAILY", 56, "Righteous", ray, sp=10)
    return svg(g, bg)


def d5():
    """Groovy wavy stripes behind a Buddha medallion."""
    bg, ink = "#efe4f5", "#241733"
    cols = ["#7b5aa6", "#f2a7c8", "#f6c453", "#e5582b"]
    waves = ""
    for k in range(10):
        y = 60 + k * 64
        waves += f'<path d="M-50,{y} C150,{y-40} 350,{y+40} 550,{y} S950,{y-40} 1250,{y}" fill="none" stroke="{cols[k%4]}" stroke-width="34"/>'
    g = f'<clipPath id="w"><rect width="1200" height="700"/></clipPath><g clip-path="url(#w)">{waves}</g>'
    g += f'<circle cx="600" cy="380" r="230" fill="{bg}" stroke="{ink}" stroke-width="14"/>'
    g += buddha(600, 560, 330)
    g += f'<rect x="0" y="700" width="1200" height="300" fill="{bg}"/>'
    g += t(600, 830, "BUDDHA BEANS", 150, "Bagel", ink)
    g += t(600, 930, "STAY GROUNDED", 74, "Bagel", "#7b5aa6", sp=8)
    return svg(g, bg)


D = [("Rise and Grind Sunset", d1), ("Good Vibes Rainbow", d2), ("Grown High Mountains", d3), ("Bean Sun", d4), ("Stay Grounded Groovy", d5)]
