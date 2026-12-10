import math
from graphic import svg, t, buddha, rays, d1, d2, d3, d4
import sys
sys.path.insert(0, "../bake")

def foot(title_y, sub, ink, acc, bg=None, top=None):
    g = f'<rect x="0" y="{top}" width="1200" height="{1000-top}" fill="{bg}"/>' if top else ""
    return g + t(600, title_y, "BUDDHA BEANS", 150, "Bagel", ink) + t(600, title_y + 100, sub, 64, "Righteous", acc, sp=8)

def mug_shape(cx, cy, s, fill, ink):
    return (f'<g transform="translate({cx},{cy}) scale({s})"><path d="M95,-60 c90,-6 90,130 0,120" fill="none" stroke="{fill}" stroke-width="40"/>'
            f'<path d="M-120,-110 H120 V70 Q120,120 70,120 H-70 Q-120,120 -120,70 Z" fill="{fill}"/>'
            f'<path d="M-50,-150 c-30,-30 30,-50 0,-90 M30,-150 c-30,-30 30,-50 0,-90" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/></g>')

def leaf(cx, cy, s, fill, rot=0):
    out = ""
    for ang, k in [(0, 1.0), (-28, .86), (28, .86), (-58, .66), (58, .66), (-92, .42), (92, .42)]:
        L, w = 150 * k, 22 * k + 6
        out += f'<path d="M0,0 C{w},{-L*.3:.0f} {w*.9:.0f},{-L*.75:.0f} 0,{-L:.0f} C{-w*.9:.0f},{-L*.75:.0f} {-w},{-L*.3:.0f} 0,0 Z" transform="rotate({ang})" fill="{fill}"/>'
    return f'<g transform="translate({cx},{cy}) rotate({rot}) scale({s})">{out}<rect x="-5" y="0" width="10" height="70" fill="{fill}"/></g>'

def d5():
    """Flower power: Buddha in the middle of a big retro daisy."""
    bg, ink = "#efe4f5", "#241733"
    petals = "".join(f'<ellipse cx="600" cy="165" rx="70" ry="125" fill="{c}" transform="rotate({a} 600 350)"/>'
                     for a, c in zip(range(0, 360, 36), ["#7b5aa6", "#f2a7c8"] * 5))
    g = petals + f'<circle cx="600" cy="350" r="150" fill="#f6c453"/>' + buddha(600, 480, 260)
    return svg(g + foot(830, "PEACE • LOVE • COFFEE", ink, "#7b5aa6"), bg)

def d6():
    """Checkerboard diner floor with a steaming mug."""
    bg, ink, a = "#f6ecdd", "#2b1a12", "#e5582b"
    ch = "".join(f'<rect x="{240+i*90}" y="{80+j*90}" width="90" height="90" fill="{a}"/>' for i in range(8) for j in range(6) if (i + j) % 2 == 0)
    g = f'<rect x="240" y="80" width="720" height="540" fill="#f6c453"/>' + ch + f'<circle cx="600" cy="350" r="215" fill="{bg}"/>' + mug_shape(585, 390, 1.0, ink, ink)
    return svg(g + foot(790, "BUT FIRST, COFFEE", ink, a), bg)

def d7():
    """Night sky: crescent moon and stars."""
    bg, ink, a = "#1f2433", "#fbe3c8", "#f6c453"
    stars = "".join(f'<path d="M{x},{y-r} L{x+r*.25},{y-r*.25} L{x+r},{y} L{x+r*.25},{y+r*.25} L{x},{y+r} L{x-r*.25},{y+r*.25} L{x-r},{y} L{x-r*.25},{y-r*.25} Z" fill="{a}"/>'
                    for x, y, r in ((250, 160, 34), (950, 130, 28), (330, 430, 22), (900, 420, 36), (180, 320, 16), (1030, 290, 18), (780, 90, 14), (440, 100, 16)))
    g = stars + f'<circle cx="600" cy="340" r="220" fill="{a}"/><circle cx="690" cy="290" r="200" fill="{bg}"/>' + buddha(640, 560, 300)
    return svg(g + foot(790, "UP ALL NIGHT BLEND", ink, a), bg)

def d8():
    """Ocean waves under a sun."""
    bg, ink, a = "#f4ead8", "#1d3a4a", "#2f8a83"
    g = f'<clipPath id="o"><circle cx="600" cy="360" r="300"/></clipPath><g clip-path="url(#o)"><rect x="300" y="60" width="600" height="600" fill="#fbe3c8"/><circle cx="600" cy="330" r="140" fill="#f6c453"/>'
    for k, c in enumerate(["#7cc0b8", "#2f8a83", "#1f6f6a", "#1d3a4a"]):
        y = 400 + k * 62
        g += f'<path d="M250,{y} q50,-50 100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 V700 H250 Z" fill="{c}"/>'
    g += "</g>"
    return svg(g + foot(800, "CATCH THE MORNING WAVE", ink, a), bg)

def d9():
    """Palm trees at sunset."""
    bg, ink, a = "#fde2e4", "#3a1d26", "#e0607e"
    def palm(x, y, s, flip=1):
        fr = "".join(f'<path d="M0,0 Q{60*flip*math.cos(math.radians(ang))+40*flip:.0f},{-70+ang*0.5:.0f} {150*flip*math.cos(math.radians(ang)):.0f},{60*math.sin(math.radians(ang))+10:.0f}" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>' for ang in (-60, -20, 20, 60))
        fr += "".join(f'<path d="M0,0 Q{-60*flip*math.cos(math.radians(ang))-30*flip:.0f},{-70+ang*0.5:.0f} {-130*flip*math.cos(math.radians(ang)):.0f},{60*math.sin(math.radians(ang))+10:.0f}" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>' for ang in (-50, 0, 50))
        return f'<g transform="translate({x},{y}) scale({s})"><path d="M0,0 Q{20*flip},150 {-10*flip},330" fill="none" stroke="{ink}" stroke-width="20" stroke-linecap="round"/>{fr}</g>'
    g = f'<clipPath id="p"><circle cx="600" cy="370" r="290"/></clipPath><circle cx="600" cy="370" r="290" fill="#f6c453"/><g clip-path="url(#p)">'
    g += "".join(f'<rect x="300" y="{430+i*44+i*i*4}" width="600" height="{12+i*6}" fill="{bg}"/>' for i in range(5)) + "</g>"
    g += palm(430, 330, 1.0) + palm(800, 380, 0.85, -1)
    return svg(g + foot(810, "COFFEE IS MY HAPPY PLACE", ink, a, bg, 690), bg)

def d10():
    """Lotus flower with the Buddha."""
    bg, ink, a = "#fbefe3", "#3a1d26", "#d9567a"
    pet = "".join(f'<path d="M600,620 C{600-90},{470} {600-60},{330} 600,270 C{600+60},330 {600+90},470 600,620 Z" fill="{c}" transform="rotate({ang} 600 620)"/>'
                  for ang, c in ((-66, "#f2a7c8"), (66, "#f2a7c8"), (-44, "#e88aa8"), (44, "#e88aa8"), (-22, "#d9567a"), (22, "#d9567a")))
    g = pet + f'<path d="M600,620 C510,470 540,330 600,270 C660,330 690,470 600,620 Z" fill="#fbe3c8"/>' + buddha(600, 610, 280)
    g += f'<path d="M330,640 Q600,700 870,640" fill="none" stroke="#4f8a3c" stroke-width="16" stroke-linecap="round"/>'
    return svg(g + foot(820, "INNER PEACE, OUTER COFFEE", ink, a), bg)

def d11():
    """Concentric zen circles."""
    bg, ink = "#f6ecdd", "#2b1a12"
    g = "".join(f'<circle cx="600" cy="380" r="{r}" fill="{c}"/>' for r, c in ((320, "#2f8a83"), (270, "#f6ecdd"), (225, "#e5582b"), (180, "#f6ecdd"), (140, "#f6c453")))
    g += buddha(600, 520, 270)
    return svg(g + foot(840, "ZEN IN A CUP", ink, "#2f8a83"), bg)

def d12():
    """Desert: cactus and a low sun."""
    bg, ink, a = "#fbe3c8", "#2b1a12", "#c2562b"
    cact = lambda x, y, s: (f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="#3f7a3a" stroke-linecap="round"><path d="M0,0 V-260" stroke-width="56"/>'
                             f'<path d="M0,-110 H-80 V-190" stroke-width="40"/><path d="M0,-150 H80 V-230" stroke-width="40"/></g>')
    g = f'<circle cx="600" cy="400" r="230" fill="#f6c453"/><path d="M150,640 Q380,480 620,610 Q850,560 1050,640 V660 H150 Z" fill="#e5a05a"/>'
    g += cact(420, 620, 1.0) + cact(820, 630, 0.75) + f'<rect x="0" y="650" width="1200" height="350" fill="{bg}"/>'
    return svg(g + foot(800, "STAY SHARP, DRINK COFFEE", ink, a), bg)

def d13():
    """Hemp leaf in a ray burst."""
    bg, ink, a = "#e9f0d9", "#1f2a17", "#4f8a3c"
    g = rays(600, 400, "#c5d9a8", 15, 7, 0, 360, 420) + f'<circle cx="600" cy="400" r="230" fill="{bg}"/>' + leaf(600, 500, 1.9, a)
    return svg(g + foot(840, "HEMP INFUSED COFFEE", ink, a), bg)

def d14():
    """Striped arch with a steaming mug."""
    bg, ink = "#f6ecdd", "#2b1a12"
    cols = ["#2b1a12", "#c8372d", "#e5582b", "#f0a33a", "#f6c453"]
    g = "".join(f'<path d="M{600-r},650 V400 a{r},{r} 0 0 1 {2*r},0 V650 Z" fill="{c}"/>' for r, c in zip(range(330, 80, -50), cols))
    g += mug_shape(588, 520, 0.62, ink, ink)
    return svg(g + foot(800, "POUR. SIP. REPEAT.", ink, "#e5582b", bg, 650), bg)

def d15():
    """Yin-yang of coffee and cream."""
    bg, ink, a = "#f3ecd6", "#2b1a12", "#b8572c"
    R = 280; cx, cy = 600, 380
    g = (f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#fbf4e8" stroke="{ink}" stroke-width="12"/>'
         f'<path d="M{cx},{cy-R} a{R},{R} 0 0 1 0,{2*R} a{R/2},{R/2} 0 0 1 0,{-R} a{R/2},{R/2} 0 0 0 0,{-R} Z" fill="{ink}"/>'
         f'<ellipse cx="{cx}" cy="{cy-R/2}" rx="34" ry="46" fill="{ink}" transform="rotate(-20 {cx} {cy-R/2})"/>'
         f'<ellipse cx="{cx}" cy="{cy+R/2}" rx="34" ry="46" fill="#fbf4e8" transform="rotate(-20 {cx} {cy+R/2})"/>')
    return svg(g + foot(830, "FIND YOUR BALANCE", ink, a), bg)

D = [("Rise and Grind Sunset", d1), ("Good Vibes Rainbow", d2), ("Grown High Mountains", d3), ("Fresh Roasted Bean Sun", d4),
     ("Peace Love and Coffee", d5), ("But First Coffee Checkerboard", d6), ("Up All Night Moon", d7), ("Morning Wave", d8),
     ("Happy Place Palms", d9), ("Inner Peace Lotus", d10), ("Zen in a Cup", d11), ("Stay Sharp Desert", d12),
     ("Hemp Infused Burst", d13), ("Pour Sip Repeat Arch", d14), ("Find Your Balance", d15)]
