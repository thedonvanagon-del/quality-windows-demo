import base64, json, re, sys
sys.path.insert(0, "/home/user/quality-windows-demo/mug-bot")
from mugbot.http import call
from designs import D
API, SHOP = "https://api.printify.com/v1", 29217342
TIERS = {"11oz": dict(bp=68, prov=1, v=33719, price=1699), "15oz": dict(bp=425, prov=1, v=62014, price=2199)}
existing = {p["title"] for p in call("GET", f"{API}/shops/{SHOP}/products.json?limit=50")["data"]}
out = []
for i, (name, kind, _) in enumerate(D, 1):
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    for tier, t in TIERS.items():
        title = f"{name} Retro Coffee Mascot Mug {tier}"
        if title in existing:
            continue
        png = open(f"wrap/{i:02d}-{tier}.png", "rb").read()
        img = call("POST", f"{API}/uploads/images.json", None, {"file_name": f"buddha-beans-mascot-{slug}-{tier}.png",
                                                                "contents": base64.b64encode(png).decode()})["id"]
        p = call("POST", f"{API}/shops/{SHOP}/products.json", None, {
            "title": title,
            "description": f'A retro cartoon coffee cup with a {kind} on it: "{name}". White ceramic mug, full wraparound print. A Buddha Beans Coffee original.',
            "blueprint_id": t["bp"], "print_provider_id": t["prov"],
            "tags": ["mugbot", "coffee pun", "funny coffee mug", "retro mascot", "dad joke" if kind == "dad joke" else "coffee lover gift", "buddha beans"],
            "variants": [{"id": t["v"], "price": t["price"], "is_enabled": True}],
            "print_areas": [{"variant_ids": [t["v"]], "placeholders": [{"position": "front", "images": [
                {"id": img, "x": 0.5, "y": 0.5, "scale": 1, "angle": 0}]}]}]})
        out.append({"n": i, "tier": tier, "id": p["id"], "title": title})
        print(i, tier, p["id"])
json.dump(out, open("printify.json", "w"), indent=1)
