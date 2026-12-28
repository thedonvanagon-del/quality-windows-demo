import base64, json, sys
from PIL import Image
sys.path.insert(0, "/home/user/quality-windows-demo/mug-bot")
from mugbot.http import call
API, SHOP = "https://api.printify.com/v1", 29217342

# design art -> accent color whose handle and inside match it
OPTIONS = [
    ("art/14.png", "Orange",      108906, 108910),
    ("art/s1.png", "Light Green", 113942, 113943),
    ("art/s2.png", "Purple",      108907, 108911),
    ("art/s3.png", "Light Blue",  105888, 105889),
    ("art/s4.png", "Pink",        72183, 105886),
    ("art/s5.png", "Navy",        72182, 105885),
    ("art/s6.png", "Black",       72180, 105883),
    ("art/s7.png", "Red",         72184, 105887),
]
SIZES = {"11oz": (2475, 1155, 2499), "15oz": (2475, 1275, 2799)}
icon = Image.open("buddha-single.png").convert("RGBA")
white = Image.merge("RGBA", (Image.new("L", icon.size, 255),) * 3 + (icon.split()[3],))

variants, areas = [], []
for art_path, color, v11, v15 in OPTIONS:
    art = Image.open(art_path).convert("RGB")
    bg = art.getpixel((5, 5))
    ic0 = white if sum(bg) < 300 else icon
    for size, vid in (("11oz", v11), ("15oz", v15)):
        w, h, price = SIZES[size]
        c = Image.new("RGB", (w, h), bg)
        ah = int(h * 0.93); aw = int(art.width * ah / art.height)
        c.paste(art.resize((aw, ah), Image.LANCZOS), ((w - aw) // 2, (h - ah) // 2))
        lw = int(w * 0.08); lg = ic0.resize((lw, int(lw * icon.height / icon.width)), Image.LANCZOS)
        c.paste(lg, (w - lw - int(w * 0.025), h - lg.height - int(h * 0.04)), lg)
        path = f"wrap/accent-{color.replace(' ', '-').lower()}-{size}.png"
        c.save(path)
        img = call("POST", f"{API}/uploads/images.json", None, {
            "file_name": f"buddha-beans-wakebake-sunrise-accent-{color.replace(' ', '-').lower()}-{size}.png",
            "contents": base64.b64encode(open(path, "rb").read()).decode()})["id"]
        variants.append({"id": vid, "price": price, "is_enabled": True})
        areas.append({"variant_ids": [vid], "placeholders": [{"position": "front", "images": [
            {"id": img, "x": 0.5, "y": 0.5, "scale": 1, "angle": 0}]}]})

p = call("POST", f"{API}/shops/{SHOP}/products.json", None, {
    "title": "Wake & Bake Sunrise Mug | Buddha Beans Coffee Co",
    "description": ("Wake & Bake, Buddha Beans Coffee Co, over a retro 70s sunrise. Pick your color: each one has its own "
                    "sunrise colorway with a matching colored handle and inside. Ceramic, 11oz or 15oz, full wraparound print."),
    "blueprint_id": 635, "print_provider_id": 99,
    "tags": ["wake and bake", "retro sunrise", "coffee mug", "hemp coffee", "coffee lover gift", "buddha beans"],
    "variants": variants, "print_areas": areas})
print(p["id"], len(p["variants"]), [ (v["title"], v["cost"]) for v in p["variants"] if v["is_enabled"]][:4])
json.dump({"id": p["id"]}, open("one-product.json", "w"))
