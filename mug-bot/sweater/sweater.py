"""Ugly-Christmas-sweater mug wraps: every cell is a knit V stitch on a 96 x 40 grid (2700 x 1120)."""
import base64

W, H = 150, 62
CW, CH = 2700 / W, 1120 / H
RED, GREEN, CREAM, NAVY, GOLD, BROWN, WHITE, DKRED, DKGREEN = (
    "#b8282f", "#1f5d3a", "#f1e6cf", "#1f2f52", "#d9a43a", "#6b3e24", "#fbf8f2", "#8e1c22", "#16452b")

# 5x7 knit alphabet
FONT = {
 "A": ["01110","10001","10001","11111","10001","10001","10001"], "B": ["11110","10001","10001","11110","10001","10001","11110"],
 "C": ["01111","10000","10000","10000","10000","10000","01111"], "D": ["11110","10001","10001","10001","10001","10001","11110"],
 "E": ["11111","10000","10000","11110","10000","10000","11111"], "F": ["11111","10000","10000","11110","10000","10000","10000"],
 "G": ["01111","10000","10000","10011","10001","10001","01111"], "H": ["10001","10001","10001","11111","10001","10001","10001"],
 "I": ["11111","00100","00100","00100","00100","00100","11111"], "J": ["00111","00010","00010","00010","00010","10010","01100"],
 "K": ["10001","10010","10100","11000","10100","10010","10001"], "L": ["10000","10000","10000","10000","10000","10000","11111"],
 "M": ["10001","11011","10101","10101","10001","10001","10001"], "N": ["10001","11001","10101","10011","10001","10001","10001"],
 "O": ["01110","10001","10001","10001","10001","10001","01110"], "P": ["11110","10001","10001","11110","10000","10000","10000"],
 "Q": ["01110","10001","10001","10001","10101","10010","01101"], "R": ["11110","10001","10001","11110","10100","10010","10001"],
 "S": ["01111","10000","10000","01110","00001","00001","11110"], "T": ["11111","00100","00100","00100","00100","00100","00100"],
 "U": ["10001","10001","10001","10001","10001","10001","01110"], "V": ["10001","10001","10001","10001","10001","01010","00100"],
 "W": ["10001","10001","10001","10101","10101","11011","10001"], "X": ["10001","10001","01010","00100","01010","10001","10001"],
 "Y": ["10001","10001","01010","00100","00100","00100","00100"], "Z": ["11111","00001","00010","00100","01000","10000","11111"],
 "'": ["00100","00100","01000","00000","00000","00000","00000"], "&": ["01100","10010","10100","01000","10101","10010","01101"],
 "-": ["00000","00000","00000","11111","00000","00000","00000"], "!": ["00100","00100","00100","00100","00100","00000","00100"],
 " ": ["000","000","000","000","000","000","000"], ",": ["00000","00000","00000","00000","00000","00100","01000"],
}

# Pixel motifs: '.' = background, letters map to colors per design
MOTIFS = {
 "mug": ["..o..o..o...", ".o..o..o....", "..o..o..o...", "............", "xxxxxxxxxx..", "xccccccccxxx",
         "xcrrrrrrcx.x", "xccccccccx.x", "xcrrrrrrcxxx", "xccccccccx..", ".xxxxxxxx...", "xxxxxxxxxxx."],
 "reindeer": ["b.b.....b.b", ".bb.....bb.", "..b.....b..", "..bbbbbbb..", ".bbbbbbbbb.", ".bxbbbbbxb.",
              ".bbbbbbbbb.", "..bbbbbbb..", "..bbbbbbb..", "...bbrbb...", "....bbb...."],
 "tree": [".....y.....", "....yyy....", ".....g.....", "....ggg....", "...gggrg...", "..ggggggg..", ".ggrggggyg.",
          "...ggggg...", "..gggyggg..", ".ggggggrgg.", "ggggggggggg", ".....b.....", "....bbb...."],
 "flake": ["....x....", "..x.x.x..", "...xxx...", "x..xxx..x", ".xxxxxxx.", "x..xxx..x", "...xxx...", "..x.x.x..", "....x...."],
 "bean": ["..bbbb..", ".bbbbbb.", "bbbcbbbb", "bbbbcbbb", "bbbbcbbb", "bbbcbbbb", "bbbcbbbb", "bbbbcbbb", ".bbbbcb.", "..bbbb.."],
 "pot": ["..rrrrrr..", "...xxxx...", "..xxxxxx.r", ".xccccccx.r", "xccccccccxr", "xbbbbbbbbxr", "xbbbbbbbbx.", ".xbbbbbbx..", "xxxxxxxxxx."],
 "hat": [".......xx.", "......rrxx", ".....rrr..", "....rrrr..", "...rrrrr..", "..rrrrrrr.", ".rrrrrrrr.", "xxxxxxxxxx", "xxxxxxxxxx"],
 "heart": [".rr...rr.", "rrrr.rrrr", "rrrrrrrrr", "rrrrrrrrr", ".rrrrrrr.", "..rrrrr..", "...rrr...", "....r...."],
 "ginger": ["...bbb...", "..bbbbb..", "..bxbxb..", "..bbbbb..", "bbbbxbbbb", "bbbbbbbbb", "...bxb...", "...bbb...", "..bb.bb..", ".bb...bb."],
 "cane": ["..xrx.", ".r...x", "x....r", "r....x", ".....r", ".....x", ".....r", ".....x", ".....r", ".....x"],
 "star": ["....y....", "....y....", "...yyy...", "yyyyyyyyy", ".yyyyyyy.", "..yyyyy..", ".yyy.yyy.", ".yy...yy."],
}


def darker(hexc, k=0.72):
    r, g, b = (int(hexc[i:i+2], 16) for i in (1, 3, 5))
    return "#%02x%02x%02x" % (int(r*k), int(g*k), int(b*k))


class Knit:
    def __init__(self, bg):
        self.g = [[bg] * W for _ in range(H)]

    def set(self, c, r, color):
        if 0 <= c < W and 0 <= r < H:
            self.g[r][c] = color

    def fill_rows(self, r0, r1, color):
        for r in range(r0, r1):
            for c in range(W):
                self.g[r][c] = color

    def band_zigzag(self, r0, color, bg):
        self.fill_rows(r0, r0 + 3, bg)
        for c in range(W):
            k = c % 4
            self.set(c, r0 + (0 if k == 0 else 1 if k in (1, 3) else 2), color)

    def band_diamonds(self, r0, color, bg, dot=None):
        self.fill_rows(r0, r0 + 5, bg)
        for c in range(W):
            k = c % 6
            for r, ok in ((0, k == 3), (1, k in (2, 4)), (2, k in (1, 5)), (3, k in (2, 4)), (4, k == 3)):
                if ok:
                    self.set(c, r0 + r, color)
            if dot and k == 3:
                self.set(c, r0 + 2, dot)

    def band_trees(self, r0, color, bg, trunk=None):
        self.fill_rows(r0, r0 + 5, bg)
        for c0 in range(1, W, 8):
            for r, row in enumerate(["..x..", ".xxx.", "xxxxx", ".xxx.", "..t.."]):
                for i, ch in enumerate(row):
                    if ch == "x":
                        self.set(c0 + i, r0 + r, color)
                    elif ch == "t":
                        self.set(c0 + i, r0 + r, trunk or color)

    def band_dots(self, r0, color, bg):
        self.fill_rows(r0, r0 + 3, bg)
        for c in range(0, W, 3):
            self.set(c + (1 if (c // 3) % 2 else 0), r0 + 1, color)

    def motif(self, name, c0, r0, cmap, flip=False):
        for r, row in enumerate(MOTIFS[name]):
            row = row[::-1] if flip else row
            for i, ch in enumerate(row):
                if ch != "." and ch in cmap:
                    self.set(c0 + i, r0 + r, cmap[ch])

    def text(self, s, r0, color):
        widths = [len(FONT[ch][0]) for ch in s]
        total = sum(widths) + len(s) - 1
        c = (W - total) // 2
        for ch, w in zip(s, widths):
            for r, row in enumerate(FONT[ch]):
                for i, bit in enumerate(row):
                    if bit == "1":
                        self.set(c + i, r0 + r, color)
            c += w + 1

    def scatter(self, color, every=7, r0=6, r1=30, avoid=()):
        k = 0
        for r in range(r0, r1, 3):
            for c in range((r // 3) % 2 * 3, W, every):
                if any(a0 <= c <= a1 and b0 <= r <= b1 for a0, a1, b0, b1 in avoid):
                    continue
                self.set(c, r, color)

    def svg(self, logo=True, patch=CREAM):
        out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2700 1120" width="2700" height="1120">'
               f'<rect width="2700" height="1120" fill="{darker(self.g[0][0], 0.6)}"/>']
        for r in range(H):
            for c in range(W):
                col = self.g[r][c]
                x, y = c * CW, r * CH
                st = darker(col)
                for side in (-1, 1):
                    cx = x + CW * (0.5 + side * 0.22)
                    out.append(f'<ellipse cx="{cx:.1f}" cy="{y + CH*0.5:.1f}" rx="{CW*0.27:.1f}" ry="{CH*0.52:.1f}" '
                               f'transform="rotate({-side*28} {cx:.1f} {y + CH*0.5:.1f})" fill="{col}" stroke="{st}" stroke-width="1.6"/>')
        if logo:
            data = base64.b64encode(open("logo.png", "rb").read()).decode()
            out.append(f'<rect x="2390" y="912" width="280" height="190" rx="18" fill="{patch}" stroke="{darker(patch)}" stroke-width="4"/>'
                       f'<image href="data:image/png;base64,{data}" x="2410" y="925" width="240" height="162"/>')
        out.append("</svg>")
        return "".join(out)
