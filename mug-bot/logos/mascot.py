"""Retro walking-cup mascot: teacup or diner mug with coffee splashing out the top,
pie-cut eyes, button nose, freckles, rubber-hose limbs, white gloves, big shoes."""
import math, os

FP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "node_modules", "@fontsource")
def _f(pkg, w="400", st="normal"): return f"file://{FP}/{pkg}/files/{pkg}-latin-{w}-{st}.woff2"
FACES = "".join(f"@font-face{{font-family:'{k}';src:url('{v}');}}" for k, v in {
    "Cooper": _f("caprasimo"), "Anton": _f("anton"), "FrauncesI": _f("fraunces", "900", "italic"),
    "Fraunces": _f("fraunces", "900"), "Bowlby": _f("bowlby-one"), "Pacifico": _f("pacifico"), "Shrikhand": _f("shrikhand"), "Bagel": _f("bagel-fat-one"),
    "Graduate": _f("graduate"), "Yellowtail": _f("yellowtail"), "Monoton": _f("monoton"), "Rye": _f("rye"), "Righteous": _f("righteous")}.items())

_n = [0]
def uid(p):
    _n[0] += 1
    return f"{p}{_n[0]}"


def st(c, w=8):
    return f'stroke="{c["ink"]}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'


def hose(d, c, w=17):
    return f'<path d="{d}" fill="none" stroke="{c["ink"]}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


# ---------------- gloves (origin at wrist, fingers toward -y before rotation) ----------------

def _cuff(c):
    return (f'<path d="M-30,6 C-32,-8 32,-8 30,6 L36,30 C14,40 -14,40 -36,30 Z" fill="{c["glove"]}" {st(c, 6)}/>'
            f'<path d="M-30,18 Q0,26 30,18" fill="none" {st(c, 4)}/>')


def glove(x, y, rot, c, kind="open", s=1.0):
    g, ink = c["glove"], c["ink"]
    S = st(c, 6)
    if kind == "open":
        hand = (f'<path d="M-30,-16 C-50,-40 -52,-62 -40,-66 C-28,-70 -20,-50 -14,-40 C-20,-80 -14,-104 0,-104 C14,-104 14,-80 12,-50 '
                f'C18,-86 34,-96 44,-88 C54,-80 44,-56 34,-36 C46,-56 62,-60 68,-50 C74,-40 60,-20 40,-2 C26,12 -14,14 -30,-16 Z" fill="{g}" {S}/>'
                f'<path d="M-4,-54 q2,16 -2,26 M18,-50 q2,14 -4,24" fill="none" {st(c, 4)}/>')
    elif kind == "thumb":
        hand = (f'<path d="M-34,-8 C-38,-36 -22,-44 -8,-42 C-10,-70 -4,-92 10,-92 C22,-92 24,-70 18,-44 C40,-44 46,-30 42,-14 '
                f'C40,4 20,14 -2,12 C-20,10 -32,4 -34,-8 Z" fill="{g}" {S}/>'
                f'<path d="M-30,-22 h50 M-30,-6 h48" fill="none" {st(c, 4)}/>')
    elif kind == "peace":
        hand = (f'<path d="M-32,-10 C-36,-34 -26,-42 -14,-42 C-26,-74 -26,-102 -12,-104 C2,-106 6,-80 4,-50 C8,-82 18,-104 32,-100 '
                f'C46,-96 38,-70 22,-40 C42,-38 46,-20 38,-4 C30,12 10,16 -6,14 C-22,12 -30,2 -32,-10 Z" fill="{g}" {S}/>'
                f'<path d="M-24,-20 h44" fill="none" {st(c, 4)}/>')
    elif kind == "point":
        hand = (f'<path d="M-34,-8 C-38,-36 -20,-44 -6,-42 L-6,-96 C-6,-110 14,-110 14,-96 L14,-44 C38,-44 46,-28 42,-12 '
                f'C38,6 18,14 -2,12 C-20,10 -32,4 -34,-8 Z" fill="{g}" {S}/>'
                f'<path d="M-30,-24 h52 M-30,-8 h50" fill="none" {st(c, 4)}/>')
    else:  # fist
        hand = (f'<path d="M-36,-14 C-40,-48 -14,-62 8,-60 C38,-58 50,-36 44,-12 C40,8 18,16 -2,14 C-22,12 -34,4 -36,-14 Z" fill="{g}" {S}/>'
                f'<path d="M-18,-56 c10,10 10,22 2,30 M4,-60 c12,10 12,24 4,32 M24,-52 c8,10 8,20 2,26" fill="none" {st(c, 4)}/>')
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{_cuff(c)}{hand}</g>'


def shoe(x, y, rot, c, flip=False, s=1.0, sole_up=False):
    sx = -1 if flip else 1
    body = (f'<path d="M-50,10 C-54,-30 -20,-42 6,-30 C32,-50 104,-46 112,-4 C116,22 96,30 70,30 H-34 C-50,30 -52,22 -50,10 Z" '
            f'fill="{c["shoe"]}" {st(c, 7)}/>'
            f'<path d="M-8,-30 C-4,-12 20,-8 34,-20" fill="none" {st(c, 6)}/>'
            f'<ellipse cx="70" cy="-14" rx="18" ry="8" fill="#ffffff" opacity=".9" transform="rotate(-14 70 -14)"/>'
            f'<path d="M-50,22 H112 C114,40 100,46 86,46 H-36 C-52,46 -56,36 -50,22 Z" fill="{c["ink"]}"/>')
    if sole_up:  # show the tread like a kicked-up heel
        body += (f'<path d="M-46,28 H104" stroke="{c["shoe"]}" stroke-width="5"/>'
                 f'<path d="M-30,36 H-6 M8,36 H32 M46,36 H70" stroke="{c["shoe"]}" stroke-width="4" stroke-linecap="round"/>')
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({sx*s},{s})">{body}</g>'


# ---------------- face ----------------

def eye(cx, cy, c, look=(10, 6), s=1.0, lid=0.0):
    rx, ry = 30 * s, 42 * s
    px, py = cx + look[0] * s, cy + look[1] * s
    prx, pry = 21 * s, 31 * s
    a1, a2 = math.radians(-30), math.radians(-78)
    x1, y1 = px + prx * math.cos(a1), py + pry * math.sin(a1)
    x2, y2 = px + prx * math.cos(a2), py + pry * math.sin(a2)
    cid = uid("ey")
    return (f'<clipPath id="{cid}"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/></clipPath>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#ffffff"/>'
            f'<g clip-path="url(#{cid})"><path d="M{px},{py} L{x1:.1f},{y1:.1f} A{prx},{pry} 0 1 1 {x2:.1f},{y2:.1f} Z" fill="{c["ink"]}"/></g>'
            + (f'<g clip-path="url(#{cid})"><rect x="{cx-rx-4}" y="{cy-ry-4}" width="{2*rx+8}" height="{2*ry*lid+4}" fill="{c["body"]}"/></g>'
               f'<path d="M{cx-rx},{cy-ry+2*ry*lid} Q{cx},{cy-ry+2*ry*lid+10*s} {cx+rx},{cy-ry+2*ry*lid}" fill="none" {st(c, 6.5*s)}/>' if lid else '') +
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" {st(c, 6.5*s)}/>')


def face(cx, cy, c, mood="smile", s=1.0, lid=0.0, shades=False):
    ink = c["ink"]
    g = eye(cx - 36 * s, cy, c, s=s, lid=lid) + eye(cx + 34 * s, cy, c, s=s, lid=lid)
    if shades:
        g = (f'<path d="M{cx-86*s},{cy-24*s} H{cx+84*s} V{cy-14*s} C{cx+80*s},{cy+30*s} {cx+14*s},{cy+30*s} {cx+8*s},{cy-12*s} H{cx-6*s} '
             f'C{cx-12*s},{cy+30*s} {cx-80*s},{cy+30*s} {cx-86*s},{cy-14*s} Z" fill="{c["ink"]}" {st(c, 6*s)}/>'
             f'<path d="M{cx-64*s},{cy-8*s} l22,-10 M{cx+28*s},{cy-8*s} l22,-10" stroke="#ffffff" stroke-width="{6*s}" stroke-linecap="round" opacity=".8"/>')
    g += (f'<path d="M{cx-66*s},{cy-56*s} q22,-16 46,-6" fill="none" {st(c, 6*s)}/>'
          f'<path d="M{cx+12*s},{cy-62*s} q24,-14 48,2" fill="none" {st(c, 6*s)}/>')
    # button nose
    g += f'<circle cx="{cx+4*s}" cy="{cy+50*s}" r="{15*s}" fill="{c["body"]}" {st(c, 6*s)}/>'
    my = cy + 74 * s
    if mood == "open":
        g += (f'<path d="M{cx-44*s},{my-10*s} Q{cx+4*s},{my+6*s} {cx+52*s},{my-14*s} Q{cx+40*s},{my+48*s} {cx+4*s},{my+50*s} '
              f'Q{cx-34*s},{my+46*s} {cx-44*s},{my-10*s} Z" fill="{ink}" {st(c, 6*s)}/>'
              f'<path d="M{cx-18*s},{my+34*s} Q{cx+4*s},{my+12*s} {cx+28*s},{my+32*s} Q{cx+6*s},{my+50*s} {cx-18*s},{my+34*s} Z" fill="{c["tongue"]}"/>')
    else:
        g += f'<path d="M{cx-40*s},{my-6*s} Q{cx+4*s},{my+40*s} {cx+52*s},{my-12*s}" fill="none" {st(c, 7*s)}/>'
    g += (f'<path d="M{cx-48*s},{my-16*s} q-8,8 0,16 M{cx+58*s},{my-22*s} q8,8 0,16" fill="none" {st(c, 5*s)}/>')
    for sx in (-1, 1):
        bx = cx + sx * 74 * s
        g += "".join(f'<circle cx="{bx+dx*s}" cy="{cy+34*s+dy*s}" r="{4.2*s}" fill="{ink}"/>' for dx, dy in ((-10, 0), (6, -6), (4, 10)))
    return g


def halftone(clip_d, c, x0, y0, x1, y1, step=15, r0=1.5, r1=5.5, axis="x"):
    """Dots that grow toward the shadow edge (x1 or y1)."""
    cid = uid("ht")
    dots = []
    y = y0
    row = 0
    while y < y1:
        x = x0 + (step / 2 if row % 2 else 0)
        while x < x1:
            t = (x - x0) / (x1 - x0) if axis == "x" else (y - y0) / (y1 - y0)
            dots.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r0 + (r1 - r0) * t:.1f}"/>')
            x += step
        y += step * 0.86
        row += 1
    return f'<clipPath id="{cid}"><path d="{clip_d}"/></clipPath><g clip-path="url(#{cid})" fill="{c["ink"]}">{"".join(dots)}</g>'


# ---------------- bodies (local coords: front of cup centered at 0,0) ----------------

def splash(c, top):
    ink, cof = c["ink"], c["coffee"]
    t = top
    return (f'<path d="M-132,{t+8} C-112,{t-6} -86,{t-26} -56,{t-18} C-30,{t-10} -12,{t-58} 26,{t-74} '
            f'C58,{t-86} 88,{t-62} 78,{t-34} C96,{t-48} 124,{t-34} 128,{t+8} Z" fill="{cof}" {st(c, 7)}/>'
            f'<path d="M14,{t-56} q20,-12 40,-4" fill="none" stroke="{c["body"]}" stroke-width="8" stroke-linecap="round" opacity=".8"/>'
            f'<path d="M-92,{t-12} q14,-8 26,-4" fill="none" stroke="{c["body"]}" stroke-width="6" stroke-linecap="round" opacity=".7"/>'
            f'<path d="M96,{t-104} c-16,0 -20,-20 -6,-30 c12,8 18,22 6,30 z" fill="{cof}" {st(c, 6)}/>'
            f'<circle cx="132" cy="{t-80}" r="11" fill="{cof}" {st(c, 6)}/>'
            f'<circle cx="-48" cy="{t-76}" r="9" fill="{cof}" {st(c, 5)}/>')


def teacup(c):
    ink, b = c["ink"], c["body"]
    rim = -118
    bowl = f"M-178,{rim} C-180,30 -112,128 0,130 C112,128 180,30 178,{rim} Z"
    g = (f'<path d="M-170,-64 C-270,-74 -270,72 -140,58" fill="none" stroke="{ink}" stroke-width="46" stroke-linecap="round"/>'
         f'<path d="M-170,-64 C-270,-74 -270,72 -140,58" fill="none" stroke="{b}" stroke-width="22" stroke-linecap="round"/>'
         f'<path d="M-74,122 L-84,156 H84 L74,122 Z" fill="{b}" {st(c, 7)}/>'
         f'<path d="M-84,156 H84" fill="none" {st(c, 7)}/>')
    g += f'<path d="{bowl}" fill="{b}"/>'
    g += halftone(bowl, c, 60, -120, 182, 132)
    g += f'<path d="{bowl}" fill="none" {st(c, 8)}/>'
    g += f'<ellipse cx="0" cy="{rim}" rx="178" ry="42" fill="{b}" {st(c, 8)}/>'
    g += f'<ellipse cx="0" cy="{rim+6}" rx="152" ry="30" fill="{c["coffee"]}" {st(c, 5)}/>'
    g += splash(c, rim)
    g += f'<path d="M-150,{rim+40} C-148,-20 -120,40 -96,70" fill="none" stroke="#ffffff" stroke-width="12" stroke-linecap="round" opacity=".5"/>'
    return g, dict(face=(12, -14), hips=((-34, 150), (34, 150)), shoulders=((-170, -10), (168, -14)), top=rim - 110, base=156)


def mug(c):
    ink, b = c["ink"], c["body"]
    rim = -150
    body = f"M-150,{rim} V120 Q-150,160 -110,160 H110 Q150,160 150,120 V{rim} Z"
    g = (f'<path d="M-146,-90 C-262,-100 -262,90 -146,80" fill="none" stroke="{ink}" stroke-width="48" stroke-linecap="round"/>'
         f'<path d="M-146,-90 C-262,-100 -262,90 -146,80" fill="none" stroke="{b}" stroke-width="24" stroke-linecap="round"/>')
    g += f'<path d="{body}" fill="{b}"/>' + halftone(body, c, 70, -150, 154, 164) + f'<path d="{body}" fill="none" {st(c, 8)}/>'
    g += f'<ellipse cx="0" cy="{rim}" rx="150" ry="34" fill="{b}" {st(c, 8)}/>'
    g += f'<ellipse cx="0" cy="{rim+4}" rx="128" ry="24" fill="{c["coffee"]}" {st(c, 5)}/>'
    g += splash(c, rim)
    g += f'<path d="M-122,-110 V96" stroke="#ffffff" stroke-width="12" stroke-linecap="round" opacity=".5"/>'
    return g, dict(face=(12, -28), hips=((-40, 158), (40, 158)), shoulders=((-150, 0), (150, -4)), top=rim - 110, base=160)


def bean(c):
    ink, b = c["ink"], c["body"]
    shape = "M0,-190 C120,-190 175,-90 172,10 C168,120 100,180 0,180 C-100,180 -168,120 -172,10 C-175,-90 -120,-190 0,-190 Z"
    g = f'<path d="{shape}" fill="{b}"/>' + halftone(shape, c, 60, -190, 176, 182) + f'<path d="{shape}" fill="none" {st(c, 8)}/>'
    g += f'<path d="M-10,-186 C-60,-110 70,-40 10,40" fill="none" {st(c, 9)}/>'
    g += f'<path d="M-130,-90 C-140,-40 -130,20 -110,50" fill="none" stroke="#ffffff" stroke-width="12" stroke-linecap="round" opacity=".45"/>'
    return g, dict(face=(4, 40), hips=((-44, 172), (44, 172)), shoulders=((-168, 30), (168, 26)), top=-200, base=176)


BODIES = {"teacup": teacup, "mug": mug, "bean": bean}

# arm end (x, y), glove rotation, glove kind; legs: "walk" or "stride"
POSES = {
    "salute": dict(l=(-160, -180, 205, "open"), r=(250, 80, 120, "open")),
    "wave": dict(l=(-250, 80, 200, "fist"), r=(250, -170, 15, "open")),
    "peace": dict(l=(-240, 90, 210, "fist"), r=(240, -150, 18, "peace")),
    "thumbs": dict(l=(-250, 70, 210, "fist"), r=(255, -50, 12, "thumb")),
    "point": dict(l=(-250, 80, 200, "fist"), r=(260, -110, 40, "point")),
    "cheer": dict(l=(-120, -270, 160, "open"), r=(120, -270, 200, "open")),
    "run": dict(l=(-230, 10, 230, "fist"), r=(220, -100, 10, "fist")),
}


def character(c, body="teacup", pose="wave", mood="smile", lid=0.0, shades=False, leaf=False):
    b_svg, k = BODIES[body](c)
    (hlx, hly), (hrx, hry) = k["hips"]
    base = k["base"]
    # walking legs: back leg kicked up showing the sole, front leg planted
    legs = (hose(f"M{hlx},{hly} C{hlx-10},{base+60} {hlx-70},{base+90} {hlx-110},{base+120}", c) +
            hose(f"M{hrx},{hry} C{hrx+10},{base+70} {hrx+60},{base+120} {hrx+80},{base+170}", c))
    feet = (shoe(hlx - 128, base + 132, -38, c, flip=True, s=1.1, sole_up=True) +
            shoe(hrx + 96, base + 184, 0, c, s=1.15))
    shadow = (f'<ellipse cx="{hrx+110}" cy="{base+240}" rx="140" ry="16" fill="{c["ink"]}"/>'
              f'<ellipse cx="{hlx-150}" cy="{base+290}" rx="110" ry="13" fill="{c["ink"]}"/>')
    p = POSES[pose]
    arms, gl = [], []
    for side, key in ((-1, "l"), (1, "r")):
        ex, ey, rot, kind = p[key]
        sx, sy = k["shoulders"][0 if side < 0 else 1]
        arms.append(hose(f"M{sx},{sy} C{sx + side*60},{sy} {ex - side*30},{ey + (sy-ey)*0.4} {ex},{ey}", c))
        gl.append(glove(ex, ey, rot, c, kind, 1.15))
    fx, fy = k["face"]
    return shadow + legs + feet + "".join(arms[:1]) + b_svg + face(fx, fy, c, mood, 0.95 if body == "bean" else 1.18, lid, shades) + "".join(arms[1:]) + "".join(gl)


def sparkle(cx, cy, r, c, fill=True):
    k = r * 0.16
    d = (f"M{cx},{cy-r} Q{cx+k},{cy-k} {cx+r},{cy} Q{cx+k},{cy+k} {cx},{cy+r} Q{cx-k},{cy+k} {cx-r},{cy} Q{cx-k},{cy-k} {cx},{cy-r} Z")
    return f'<path d="{d}" fill="{c["ink"] if fill else "none"}" {"" if fill else st(c, 5)}/>'


def hemp_leaf(cx, cy, s, fill, ink, rot=0, sw=6):
    """Seven-leaflet hemp leaf with a stem."""
    leaflets = [(0, 1.0), (-28, 0.86), (28, 0.86), (-58, 0.66), (58, 0.66), (-92, 0.42), (92, 0.42)]
    out = []
    for ang, k in leaflets:
        L = 150 * k
        w = 22 * k + 6
        d = (f"M0,0 C{w},{-L*0.3:.0f} {w*0.9:.0f},{-L*0.75:.0f} 0,{-L:.0f} C{-w*0.9:.0f},{-L*0.75:.0f} {-w},{-L*0.3:.0f} 0,0 Z")
        out.append(f'<path d="{d}" transform="rotate({ang})" fill="{fill}" stroke="{ink}" stroke-width="{sw}" stroke-linejoin="round"/>'
                   f'<path d="M0,-6 L0,{-L*0.82:.0f}" transform="rotate({ang})" stroke="{ink}" stroke-width="{sw*0.6:.1f}" stroke-linecap="round" opacity=".6"/>')
    stem = f'<path d="M0,0 C4,30 0,60 -8,90" fill="none" stroke="{ink}" stroke-width="{sw*1.6}" stroke-linecap="round"/>'
    return f'<g transform="translate({cx},{cy}) rotate({rot}) scale({s})">{stem}{"".join(out)}</g>'


def smoke_steam(cx, cy, s, ink, sw=9):
    """Lazy curls of steam, drawn loose like smoke."""
    return (f'<g transform="translate({cx},{cy}) scale({s})" fill="none" stroke="{ink}" stroke-width="{sw}" stroke-linecap="round">'
            f'<path d="M0,0 C-30,-30 30,-50 0,-90 C-24,-120 20,-140 6,-170 C-4,-190 14,-200 24,-196"/>'
            f'<path d="M50,-20 C30,-50 76,-60 56,-100 C44,-124 70,-136 62,-156"/>'
            f'<circle cx="-36" cy="-150" r="16"/><circle cx="84" cy="-176" r="11"/></g>')
