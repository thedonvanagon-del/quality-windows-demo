from sweater import *

FIELD = (10, 52)   # rows between the top and bottom borders


def base(bg, accent, light, top="diamonds", bottom="trees", dot=None):
    k = Knit(bg)
    k.fill_rows(0, 2, accent)
    if top == "diamonds":
        k.band_diamonds(2, light, accent, dot)
        k.fill_rows(7, 9, accent)
    else:
        k.band_zigzag(2, light, accent)
        k.fill_rows(5, 9, accent)
    k.fill_rows(9, 10, light)
    k.fill_rows(52, 53, light)
    if bottom == "trees":
        k.band_trees(53, light, accent, dot)
        k.fill_rows(58, 59, accent)
    else:
        k.band_zigzag(53, light, accent)
        k.fill_rows(56, 59, accent)
    k.band_dots(59, light, accent)
    return k


def lines(k, rows, color, colors=None):
    n = len(rows)
    h = n * 7 + (n - 1) * 3
    r0 = FIELD[0] + (FIELD[1] - FIELD[0] - h) // 2
    for i, t in enumerate(rows):
        k.text(t, r0 + i * 10, (colors or [color] * n)[i])


def flank(k, name, cmap, gap=10):
    """Motif just left and right of the words (front of the mug), and again near the handle."""
    w, h = len(MOTIFS[name][0]), len(MOTIFS[name])
    r0 = (FIELD[0] + FIELD[1]) // 2 - h // 2
    k.motif(name, 75 - 30 - gap - w, r0, cmap)
    k.motif(name, 75 + 30 + gap, r0, cmap, flip=True)
    k.motif(name, 4, r0, cmap)
    k.motif(name, W - 4 - w, r0, cmap, flip=True)


def dots(k, color):
    k.scatter(color, every=7, r0=12, r1=51, avoid=((40, 110, 11, 51), (0, 20, 20, 42), (130, 150, 20, 42)))


D = []
def add(pun):
    def wrap(fn):
        D.append((pun, fn()))
        return fn
    return wrap


@add("Joy to the Brew")
def d1():
    k = base(RED, GREEN, CREAM, dot=GOLD); dots(k, WHITE)
    flank(k, "mug", {"x": CREAM, "c": WHITE, "r": GREEN, "o": CREAM})
    lines(k, ["JOY TO", "THE BREW"], WHITE); return k.svg()


@add("Sleigh All Day")
def d2():
    k = base(GREEN, RED, CREAM, top="zigzag", dot=GOLD); dots(k, CREAM)
    flank(k, "reindeer", {"b": BROWN, "x": WHITE, "r": RED})
    lines(k, ["SLEIGH", "ALL DAY"], WHITE); return k.svg()


@add("Brew-dolph the Red-Nosed Reindeer")
def d3():
    k = base(NAVY, RED, WHITE, dot=GOLD); dots(k, WHITE)
    flank(k, "reindeer", {"b": BROWN, "x": WHITE, "r": RED})
    lines(k, ["BREW-", "DOLPH", "RED NOSE"], WHITE, [WHITE, WHITE, GOLD]); return k.svg()


@add("Let It Brew")
def d4():
    k = base(GREEN, WHITE, RED, top="zigzag", bottom="zigzag")
    flank(k, "flake", {"x": WHITE})
    lines(k, ["LET IT", "BREW"], WHITE); return k.svg()


@add("Holly Jolly Roast")
def d5():
    k = base(RED, GREEN, CREAM, dot=RED); dots(k, CREAM)
    flank(k, "bean", {"b": BROWN, "c": CREAM})
    lines(k, ["HOLLY", "JOLLY", "ROAST"], WHITE); return k.svg()


@add("Deck the Mugs")
def d6():
    k = base(CREAM, RED, GREEN, top="zigzag", dot=RED)
    flank(k, "mug", {"x": RED, "c": WHITE, "r": GREEN, "o": RED})
    lines(k, ["DECK THE", "MUGS"], RED); return k.svg(patch=WHITE)


@add("Fa La La Latte")
def d7():
    k = base(NAVY, GOLD, WHITE, bottom="zigzag", dot=RED); dots(k, WHITE)
    flank(k, "tree", {"g": GREEN, "y": GOLD, "r": RED, "b": BROWN})
    lines(k, ["FA LA LA", "LATTE"], WHITE); return k.svg()


@add("Santa's Little Helper")
def d8():
    k = base(GREEN, RED, WHITE, dot=GOLD); dots(k, WHITE)
    flank(k, "hat", {"r": RED, "x": WHITE})
    lines(k, ["SANTA'S", "LITTLE", "HELPER"], WHITE); return k.svg()


@add("Ugly Sweater, Good Coffee")
def d9():
    k = base(RED, NAVY, WHITE, top="zigzag", dot=GOLD); dots(k, WHITE)
    flank(k, "pot", {"r": RED, "x": WHITE, "c": CREAM, "b": BROWN}, gap=6)
    lines(k, ["UGLY", "SWEATER", "GOOD", "COFFEE"], WHITE, [WHITE, WHITE, GOLD, GOLD]); return k.svg()


@add("Merry Crisp-Mocha")
def d10():
    k = base(BROWN, RED, CREAM, dot=GREEN); dots(k, CREAM)
    flank(k, "ginger", {"b": "#c98b4f", "x": WHITE})
    lines(k, ["MERRY", "CRISP-", "MOCHA"], CREAM); return k.svg()
