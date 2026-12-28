from textmugs import sunrise
COLORS = [
    ("Sage",          "#e9f0d9", "#f6c453", "#4f8a3c", "#1f2a17"),
    ("Purple Haze",   "#efe4f5", "#f2a7c8", "#7b5aa6", "#241733"),
    ("Teal",          "#f4ead8", "#f6c453", "#2f8a83", "#1d1410"),
    ("Pink Sunset",   "#fde2e4", "#f6c453", "#e0607e", "#3a1d26"),
    ("Midnight",      "#1f2433", "#f6c453", "#e5582b", "#fbe3c8"),
    ("Espresso",      "#f6ecdd", "#d9a46a", "#6b3a1e", "#2b1a12"),
    ("Cherry",        "#f6d58a", "#fbe3c8", "#c8372d", "#2b1a12"),
]
V = [(f"Wake and Bake Sunrise {n}", lambda bg=bg, s=s, r=r, i=i: sunrise(bg, s, r, i, "WAKE & BAKE", "BUDDHA BEANS COFFEE CO", ""))
     for n, bg, s, r, i in COLORS]
