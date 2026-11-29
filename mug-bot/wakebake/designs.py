from layouts import *
from textmugs import *
from mascot import hemp_leaf, smoke_steam
P = PAL

def leafy(c, x=0, y=-40, s=0.5):
    return dict(extra="")

def body(b, **kw):
    kw["body"] = b
    return kw

def leaves(c):
    return hemp_leaf(190, 600, 0.55, c["shoe"], c["ink"], -25) + hemp_leaf(1010, 600, 0.55, c["shoe"], c["ink"], 25)

D = [
 # ---- cartoons ----
 ("Wake and Bake", "cartoon", lambda: banner(P["hemp"], body("teacup", lid=0.45), "wave", "smile", "RISE, SHINE &", "WAKE AND BAKE")),
 ("High on Life and Coffee", "cartoon", lambda: arched(P["sage"], body("mug", shades=True), "peace", "open", "HIGH ON LIFE", ("“And", "coffee.”"), ("“Mostly", "coffee.”"))),
 ("Puff Puff Pass the Coffee", "cartoon", lambda: ringed(P["purple"], body("teacup", lid=0.4), "thumbs", "smile", "PUFF PUFF PASS THE COFFEE • PUFF PUFF PASS •", "SHARING IS CARING")),
 ("Hemp Hemp Hooray", "cartoon", lambda: stacked(P["hemp"], body("mug", lid=0.25), "cheer" if False else "wave", "open", "HEMP HEMP", "HOORAY!")),
 ("Baked Beans", "cartoon", lambda: smallbig(P["sunset"], body("bean", lid=0.5), "peace", "smile", "JUST A COUPLE OF", "BAKED BEANS")),
 ("Rise and Grind", "cartoon", lambda: banner(P["sunset"], body("mug", lid=0.5), "salute", "smile", "RISE & GRIND, THEN", "UNWIND")),
 ("Good Vibes Good Beans", "cartoon", lambda: arched(P["purple"], body("teacup", shades=True), "peace", "open", "GOOD VIBES ONLY", ("“Good", "beans”"), ("“Good", "times”"))),
 ("Chill Brew", "cartoon", lambda: ringed(P["forest"], body("mug", shades=True), "thumbs", "smile", "CHILL BREW • CHILL BREW • CHILL BREW •", "COLD BREW, WARM VIBES")),
 ("Grounded and Elevated", "cartoon", lambda: stacked(P["sage"], body("bean", lid=0.4), "wave", "open", "GROUNDED", "& ELEVATED")),
 ("Smoke Break Coffee Break", "cartoon", lambda: smallbig(P["hemp"], body("teacup", lid=0.5), "salute", "smile", "TAKE A", "BREW BREAK")),
 # ---- type only ----
 ("Wake and Bake Groovy", "text", lambda: groovy("#f6ecdd", ["#e5582b", "#f0a33a", "#e6b833", "#4f8a3c", "#2f6f8a"], "#2b1a12", "WAKE &", "BAKE", "GOOD MORNING, SUNSHINE")),
 ("Wake and Bake Neon", "text", lambda: neon("#16121d", "#7df29b", "#ff7eb6", "Wake &", "Bake", "OPEN 4:20 AM")),
 ("Wake and Bake Varsity", "text", lambda: varsity("#f3ecd6", "#3f7a3a", "#1f2a17", "BUDDHA BEANS", "WAKE & BAKE", "EST. 2018")),
 ("Wake and Bake Sunrise", "text", lambda: sunrise("#fbe3c8", "#f6c453", "#e5582b", "#2b1a12", "WAKE & BAKE", "SUNRISE ROAST", "MORNING RITUAL")),
 ("Wake and Bake Label", "text", lambda: label("#f3ecd6", "#2b1a12", "#3f7a3a", "THE ORIGINAL", "WAKE & BAKE", "HEMP INFUSED", "BUDDHA BEANS COFFEE CO.")),
 ("Blazed and Caffeinated", "text", lambda: stamp_words("#efe4f5", "#241733", "#7b5aa6", [("BLAZED", 1), ("&", 0), ("CAFFEINATED", 1)])),
 ("Highly Caffeinated", "text", lambda: varsity("#2f5a34", "#e6b833", "#132015", "PROUDLY", "HIGHLY", "CAFFEINATED", low="#f3ecd6")),
 ("Kush and Coffee", "text", lambda: groovy("#e9f0d9", ["#4f8a3c", "#8fb07a", "#e6b833", "#e5582b", "#7b5aa6"], "#1f2a17", "KUSH &", "COFFEE", "THE BREAKFAST OF CHAMPIONS")),
 ("Mary Jane's Morning Brew", "text", lambda: label("#efe4f5", "#241733", "#7b5aa6", "MARY JANE'S", "MORNING BREW", "SMALL BATCH", "BUDDHA BEANS COFFEE CO.")),
 ("Stay Baked Stay Caffeinated", "text", lambda: stamp_words("#e9f0d9", "#1f2a17", "#4f8a3c", [("STAY", 0), ("BAKED", 1), ("STAY", 0), ("CAFFEINATED", 1)])),
]
