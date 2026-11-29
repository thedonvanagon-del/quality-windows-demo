from sweater import *

TEXT_ROWS = (10, 20)


def base(bg, accent, light, top="diamonds", bottom="trees", dot=None):
    k = Knit(bg)
    k.fill_rows(0, 2, accent)
    if top == "diamonds":
        k.band_diamonds(2, light, accent, dot)
    else:
        k.band_zigzag(2, light, accent)
        k.fill_rows(5, 7, accent)
    k.fill_rows(7, 8, light)
    k.fill_rows(30, 31, light)
    if bottom == "trees":
        k.band_trees(31, light, accent, dot)
    else:
        k.band_zigzag(31, light, accent)
        k.fill_rows(34, 36, accent)
    k.fill_rows(36, 37, light)
    k.band_dots(37, light, accent)
    return k


def sides(k, name, cmap, r0=12, left=6, right=None, flip_right=True):
    w = len(MOTIFS[name][0])
    k.motif(name, left, r0, cmap)
    k.motif(name, (right if right is not None else W - left - w), r0, cmap, flip=flip_right)


def two_lines(k, l1, l2, color):
    k.text(l1, TEXT_ROWS[0], color)
    if l2:
        k.text(l2, TEXT_ROWS[1], color)


D = []
def add(pun):
    def wrap(fn):
        D.append((pun, fn()))
        return fn
    return wrap


@add("Joy to the Brew")
def d1():
    k = base(RED, GREEN, CREAM, dot=GOLD)
    k.scatter(WHITE, avoid=((14, 82, 9, 28),))
    sides(k, "mug", {"x": CREAM, "c": WHITE, "r": GREEN, "o": CREAM}, r0=13)
    two_lines(k, "JOY TO", "THE BREW", WHITE)
    return k.svg()


@add("Sleigh All Day")
def d2():
    k = base(GREEN, RED, CREAM, top="zigzag", bottom="trees", dot=GOLD)
    k.scatter(CREAM, avoid=((14, 82, 9, 28),))
    sides(k, "reindeer", {"b": BROWN, "x": WHITE, "r": RED}, r0=13)
    two_lines(k, "SLEIGH", "ALL DAY", WHITE)
    return k.svg()


@add("Brew-dolph the Red-Nosed Reindeer")
def d3():
    k = base(NAVY, RED, WHITE, dot=GOLD)
    k.scatter(WHITE, every=6, avoid=((14, 82, 9, 28),))
    sides(k, "reindeer", {"b": BROWN, "x": WHITE, "r": RED}, r0=13)
    two_lines(k, "BREW-DOLPH", "", WHITE)
    k.text("RED NOSE", 20, GOLD)
    return k.svg()


@add("Let It Brew")
def d4():
    k = base(GREEN, WHITE, RED, top="zigzag", bottom="zigzag")
    sides(k, "flake", {"x": WHITE}, r0=14)
    sides(k, "flake", {"x": CREAM}, r0=12, left=20)
    two_lines(k, "LET IT", "BREW", WHITE)
    return k.svg()


@add("Holly Jolly Roast")
def d5():
    k = base(RED, GREEN, CREAM, top="diamonds", bottom="trees", dot=RED)
    k.scatter(CREAM, every=8, avoid=((14, 82, 9, 28),))
    sides(k, "bean", {"b": BROWN, "c": CREAM}, r0=14, left=2)
    two_lines(k, "HOLLY JOLLY", "ROAST", WHITE)
    return k.svg()


@add("Deck the Mugs")
def d6():
    k = base(CREAM, RED, GREEN, top="zigzag", bottom="trees", dot=RED)
    sides(k, "mug", {"x": RED, "c": WHITE, "r": GREEN, "o": RED}, r0=13)
    sides(k, "star", {"y": GOLD}, r0=20, left=22)
    two_lines(k, "DECK THE", "MUGS", RED)
    return k.svg(patch=WHITE)


@add("Fa La La Latte")
def d7():
    k = base(NAVY, GOLD, WHITE, top="diamonds", bottom="zigzag", dot=RED)
    k.scatter(WHITE, every=5, avoid=((14, 82, 9, 28),))
    sides(k, "tree", {"g": GREEN, "y": GOLD, "r": RED, "b": BROWN}, r0=12)
    two_lines(k, "FA LA LA", "LATTE", WHITE)
    return k.svg()


@add("Santa's Little Helper")
def d8():
    k = base(GREEN, RED, WHITE, dot=GOLD)
    k.scatter(WHITE, every=7, avoid=((14, 82, 9, 28),))
    sides(k, "hat", {"r": RED, "x": WHITE}, r0=14)
    two_lines(k, "SANTA'S", "LIL HELPER", WHITE)
    return k.svg()


@add("Ugly Sweater, Good Coffee")
def d9():
    k = base(RED, NAVY, WHITE, top="zigzag", bottom="trees", dot=GOLD)
    k.scatter(WHITE, every=6, avoid=((14, 82, 9, 28),))
    sides(k, "pot", {"r": RED, "x": WHITE, "c": CREAM, "b": BROWN}, r0=14, left=0)
    two_lines(k, "UGLY SWEATER", "GOOD COFFEE", WHITE)
    return k.svg()


@add("Merry Crisp-Mocha")
def d10():
    k = base(BROWN, RED, CREAM, top="diamonds", bottom="trees", dot=GREEN)
    k.scatter(CREAM, every=6, avoid=((14, 82, 9, 28),))
    sides(k, "ginger", {"b": "#c98b4f", "x": WHITE}, r0=10, left=1)
    two_lines(k, "MERRY", "CRISP-MOCHA", CREAM)
    return k.svg()
