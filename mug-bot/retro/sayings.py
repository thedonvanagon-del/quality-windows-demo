import math
from graphic import svg, t, buddha, rays
from more import mug_shape, leaf

PAL = {  # bg, ink, a (accent), b (second), sun
 "peach": ("#fbe3c8", "#2b1a12", "#e5582b", "#f0a33a", "#f6c453"),
 "cream": ("#f6ecdd", "#2b1a12", "#e5582b", "#2f8a83", "#f6c453"),
 "sage":  ("#e9f0d9", "#1f2a17", "#4f8a3c", "#8fb07a", "#f6c453"),
 "lav":   ("#efe4f5", "#241733", "#7b5aa6", "#f2a7c8", "#f6c453"),
 "pink":  ("#fde2e4", "#3a1d26", "#e0607e", "#f2a7c8", "#f6c453"),
 "navy":  ("#1f2433", "#fbe3c8", "#f6c453", "#e5582b", "#f6c453"),
 "teal":  ("#f4ead8", "#1d3a4a", "#2f8a83", "#7cc0b8", "#f6c453"),
 "espr":  ("#2b1a12", "#fbe3c8", "#e5582b", "#c98b4f", "#f6c453"),
 "must":  ("#f6d58a", "#2b1a12", "#c8372d", "#e5582b", "#fbe3c8"),
}

def m_sunset(p, fig=True):
    bg, ink, a, b, sun = p
    g = rays(600, 520, a, 14, 7, 180, 360, 430)
    g += f'<circle cx="600" cy="520" r="210" fill="{sun}"/>' + (buddha(600, 520, 330) if fig else "")
    return g + f'<rect x="0" y="520" width="1200" height="480" fill="{bg}"/>'
def m_rainbow(p, fig=True):
    bg, ink, a, b, sun = p
    cols = [a, b, sun, "#4f8a3c", "#2f6f8a"]
    g = "".join(f'<path d="M{600-r},520 a{r},{r} 0 0 1 {2*r},0" fill="none" stroke="{c}" stroke-width="40"/>' for r, c in zip(range(400, 150, -50), cols))
    return g + (buddha(600, 520, 250) if fig else mug_shape(590, 440, .5, ink, ink))
def m_rings(p, fig=True):
    bg, ink, a, b, sun = p
    g = "".join(f'<circle cx="600" cy="320" r="{r}" fill="{c}"/>' for r, c in ((270, b), (225, bg), (185, a), (145, bg), (110, sun)))
    return g + (buddha(600, 440, 230) if fig else "")
def m_lotus(p, fig=True):
    bg, ink, a, b, sun = p
    pet = "".join(f'<path d="M600,540 C510,400 540,270 600,210 C660,270 690,400 600,540 Z" fill="{c}" transform="rotate({ang} 600 540)"/>' for ang, c in ((-66, b), (66, b), (-44, a), (44, a), (-22, b), (22, b)))
    return pet + f'<path d="M600,540 C510,400 540,270 600,210 C660,270 690,400 600,540 Z" fill="{sun}"/>' + (buddha(600, 530, 260) if fig else "")
def m_moon(p, fig=True):
    bg, ink, a, b, sun = p
    st = "".join(f'<path d="M{x},{y-r} L{x+r*.25},{y-r*.25} L{x+r},{y} L{x+r*.25},{y+r*.25} L{x},{y+r} L{x-r*.25},{y+r*.25} L{x-r},{y} L{x-r*.25},{y-r*.25} Z" fill="{sun}"/>' for x, y, r in ((260, 150, 30), (940, 130, 26), (330, 400, 20), (900, 400, 32), (190, 300, 14), (1020, 280, 16)))
    return st + f'<circle cx="600" cy="320" r="200" fill="{sun}"/><circle cx="685" cy="275" r="182" fill="{bg}"/>' + (buddha(640, 520, 270) if fig else "")
def m_flower(p, fig=True):
    bg, ink, a, b, sun = p
    pet = "".join(f'<ellipse cx="600" cy="150" rx="66" ry="118" fill="{c}" transform="rotate({ang} 600 320)"/>' for ang, c in zip(range(0, 360, 36), [a, b] * 5))
    return pet + f'<circle cx="600" cy="320" r="140" fill="{sun}"/>' + (buddha(600, 440, 240) if fig else "")
def m_mug(p, fig=True):
    bg, ink, a, b, sun = p
    return rays(600, 340, b, 15, 7, 0, 360, 330) + f'<circle cx="600" cy="340" r="200" fill="{bg}"/>' + mug_shape(585, 380, .95, ink, a)
def m_checker(p, fig=True):
    bg, ink, a, b, sun = p
    ch = "".join(f'<rect x="{280+i*80}" y="{60+j*80}" width="80" height="80" fill="{a}"/>' for i in range(8) for j in range(6) if (i + j) % 2 == 0)
    return f'<rect x="280" y="60" width="640" height="480" fill="{sun}"/>' + ch + f'<circle cx="600" cy="300" r="190" fill="{bg}"/>' + (buddha(600, 440, 270) if fig else mug_shape(587, 335, .85, ink, ink))
def m_waves(p, fig=True):
    bg, ink, a, b, sun = p
    g = f'<clipPath id="o"><circle cx="600" cy="320" r="270"/></clipPath><g clip-path="url(#o)"><rect x="300" y="40" width="600" height="600" fill="#fbe3c8"/><circle cx="600" cy="290" r="125" fill="{sun}"/>'
    for k, c in enumerate([b, a, ink]):
        y = 360 + k * 70
        g += f'<path d="M250,{y} q50,-50 100,0 t100,0 t100,0 t100,0 t100,0 t100,0 t100,0 V700 H250 Z" fill="{c}"/>'
    return g + "</g>"
def m_mountains(p, fig=True):
    bg, ink, a, b, sun = p
    return (f'<circle cx="600" cy="260" r="170" fill="{sun}"/><path d="M200,540 L420,270 L560,430 L740,230 L1000,540 Z" fill="{b}"/>'
            f'<path d="M150,560 L380,400 L560,520 L800,360 L1050,560 Z" fill="{a}"/><rect x="0" y="555" width="1200" height="445" fill="{bg}"/>')
def m_leaf(p, fig=True):
    bg, ink, a, b, sun = p
    return rays(600, 340, b, 15, 7, 0, 360, 330) + f'<circle cx="600" cy="340" r="195" fill="{bg}"/>' + leaf(600, 430, 1.6, a)
def m_arch(p, fig=True):
    bg, ink, a, b, sun = p
    g = "".join(f'<path d="M{600-r},560 V330 a{r},{r} 0 0 1 {2*r},0 V560 Z" fill="{c}"/>' for r, c in zip(range(290, 60, -46), [ink, a, b, sun, bg]))
    return g + (buddha(600, 560, 250) if fig else mug_shape(590, 460, .5, ink, ink))
def m_bean(p, fig=True):
    bg, ink, a, b, sun = p
    return (rays(600, 330, a, 12, 5, 0, 360, 330) + f'<circle cx="600" cy="330" r="220" fill="{bg}"/>'
            f'<g transform="rotate(-25 600 330)"><ellipse cx="600" cy="330" rx="140" ry="190" fill="{b}"/><path d="M630,150 C550,250 680,360 590,510" fill="none" stroke="{bg}" stroke-width="24" stroke-linecap="round"/></g>')

def lines(p, big, small=None, y=None):
    bg, ink, a, b, sun = p
    n = len(big); size = 150 if n == 1 else 118
    y0 = y or (760 if n == 1 else 690)
    g = "".join(t(600, y0 + i * 118, L, size, "Bagel", ink, 1080) for i, L in enumerate(big))
    yy = y0 + (n - 1) * 118 + 78
    if small:
        g += t(600, yy, small, 50, "Righteous", a, 1000, 6)
        yy += 62
    return g + t(600, min(yy + 6, 985), "BUDDHA BEANS COFFEE CO.", 34, "Righteous", ink, 800, 10)

D = [
 ("Namaste in Bed", m_lotus, "pink", True, ["NAMASTE IN BED"], "(WITH COFFEE)"),
 ("Let That Sip Go", m_rings, "teal", True, ["LET THAT SIP GO"], None),
 ("Om My Goodness", m_sunset, "peach", True, ["OM MY GOODNESS"], "COFFEE"),
 ("Enlightened Slightly Caffeinated", m_flower, "lav", True, ["ENLIGHTENED"], "SLIGHTLY CAFFEINATED"),
 ("Good Karma Great Coffee", m_rainbow, "cream", True, ["GOOD KARMA", "GREAT COFFEE"], None),
 ("Inhale Coffee Exhale Chaos", m_mug, "sage", False, ["INHALE COFFEE", "EXHALE CHAOS"], None),
 ("Calm Cool and Caffeinated", m_waves, "teal", False, ["CALM, COOL &", "CAFFEINATED"], None),
 ("Mellow Mornings", m_sunset, "must", False, ["MELLOW MORNINGS"], "START HERE"),
 ("High Quality Low Stress", m_mountains, "sage", False, ["HIGH QUALITY", "LOW STRESS"], None),
 ("Chill Beans", m_bean, "teal", False, ["CHILL BEANS"], "KEEP IT MELLOW"),
 ("Take It Easy Take It Black", m_mug, "espr", False, ["TAKE IT EASY", "TAKE IT BLACK"], None),
 ("Roll Out of Bed Pour a Cup", m_leaf, "sage", False, ["ROLL OUT OF BED", "POUR A CUP"], None),
 ("Sip Happens", m_checker, "cream", False, ["SIP HAPPENS"], "DRINK COFFEE ANYWAY"),
 ("Bean There Drank That", m_bean, "peach", False, ["BEAN THERE", "DRANK THAT"], None),
 ("Not Before My Buddha Beans", m_moon, "navy", True, ["NOT BEFORE MY", "BUDDHA BEANS"], None),
 ("Coffee First Enlightenment Later", m_arch, "cream", True, ["COFFEE FIRST"], "ENLIGHTENMENT LATER"),
 ("Running on Beans", m_bean, "must", False, ["RUNNING ON BEANS"], "AND GOOD INTENTIONS"),
 ("Decaf Is a State of Mind", m_moon, "navy", False, ["DECAF IS A", "STATE OF MIND"], "(I'M NOT IN IT)"),
 ("One With Everything", m_rings, "lav", True, ["ONE WITH", "EVERYTHING"], "A BUDDHA'S FAVORITE COFFEE ORDER"),
 ("Inner Bean", m_lotus, "cream", True, ["FIND YOUR", "INNER BEAN"], None),
 ("Mindfully", m_checker, "sage", True, ["MINDFULLY"], "HOW A MONK TAKES HIS COFFEE"),
 ("Sip Breathe Repeat", m_arch, "pink", False, ["SIP. BREATHE.", "REPEAT."], None),
 ("Slow Mornings Club", m_sunset, "lav", False, ["SLOW MORNINGS", "CLUB"], "MEMBER SINCE 2018"),
 ("Good Morning Good Vibes", m_rainbow, "peach", False, ["GOOD MORNING", "GOOD VIBES"], None),
]

def make(i):
    name, motif, pal, fig, big, small = D[i]
    p = PAL[pal]
    k = 0.84 if len(big) > 1 else 0.9
    art = f'<g transform="translate(600,30) scale({k}) translate(-600,-30)">{motif(p, fig)}</g>'
    return svg(art + lines(p, big, small), p[0])
