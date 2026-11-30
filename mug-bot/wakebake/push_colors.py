import base64, json, re, sys
from PIL import Image
sys.path.insert(0, "/home/user/quality-windows-demo/mug-bot")
from mugbot.http import call
from sunrise_colors import V
API, SHOP = "https://api.printify.com/v1", 29217342
TIERS = {"11oz": dict(bp=68, prov=1, v=33719, price=1699, size=(2700, 1120)),
         "15oz": dict(bp=425, prov=1, v=62014, price=2199, size=(2790, 1219))}
icon = Image.open("buddha-single.png").convert("RGBA")
white = Image.merge("RGBA", (Image.new("L", icon.size, 255),) * 3 + (icon.split()[3],))
out = []
for k, (name, _) in enumerate(V, 1):
    art = Image.open(f"art/s{k}.png").convert("RGB")
    bg = art.getpixel((5, 5))
    ic0 = white if sum(bg) < 300 else icon
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    for tier, t in TIERS.items():
        w, h = t["size"]
        c = Image.new("RGB", (w, h), bg)
        ah = int(h * 0.93); aw = int(art.width * ah / art.height)
        c.paste(art.resize((aw, ah), Image.LANCZOS), ((w - aw) // 2, (h - ah) // 2))
        lw = int(w * 0.075); lg = ic0.resize((lw, int(lw * icon.height / icon.width)), Image.LANCZOS)
        c.paste(lg, (w - lw - int(w * 0.025), h - lg.height - int(h * 0.04)), lg)
        path = f"wrap/s{k}-{tier}.png"; c.save(path)
        img = call("POST", f"{API}/uploads/images.json", None, {"file_name": f"buddha-beans-wakebake-{slug}-{tier}.png",
                                                                "contents": base64.b64encode(open(path, "rb").read()).decode()})["id"]
        p = call("POST", f"{API}/shops/{SHOP}/products.json", None, {
            "title": f"{name} Mug {tier}",
            "description": f'"Wake & Bake, Buddha Beans Coffee Co" over a retro sunrise, {name.split("Sunrise ")[1]} colorway. White ceramic mug, full wraparound print.',
            "blueprint_id": t["bp"], "print_provider_id": t["prov"],
            "tags": ["mugbot", "wake and bake", "retro sunrise", "hemp coffee", "coffee lover gift", "buddha beans"],
            "variants": [{"id": t["v"], "price": t["price"], "is_enabled": True}],
            "print_areas": [{"variant_ids": [t["v"]], "placeholders": [{"position": "front", "images": [
                {"id": img, "x": 0.5, "y": 0.5, "scale": 1, "angle": 0}]}]}]})
        out.append({"n": k, "tier": tier, "id": p["id"], "title": p["title"]})
json.dump(out, open("printify-colors.json", "w"), indent=1)
print("created", len(out))
