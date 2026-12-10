import base64, json, re, sys
from PIL import Image
sys.path.insert(0, "/home/user/quality-windows-demo/mug-bot")
from mugbot.http import call
from more import D
API, SHOP = "https://api.printify.com/v1", 29217342
SIZES = {"11oz": (2700, 1120, 33719), "15oz": (2790, 1219, 62014)}
icon = Image.open("buddha-single.png").convert("RGBA")
white = Image.merge("RGBA", (Image.new("L", icon.size, 255),) * 3 + (icon.split()[3],))
n = 0
for it in json.load(open("printify.json")):
    i, tier = it["n"], it["tier"]; w, h, v = SIZES[tier]
    art = Image.open(f"art/{i:02d}.png").convert("RGB"); bg = art.getpixel((5, 995))
    c = Image.new("RGB", (w, h), bg)
    ah = int(h * 0.76); aw = int(art.width * ah / art.height)
    c.paste(art.resize((aw, ah), Image.LANCZOS), ((w - aw) // 2, (h - ah) // 2))
    ic = white if sum(bg) < 300 else icon
    lw = int(w * 0.075); lg = ic.resize((lw, int(lw * icon.height / icon.width)), Image.LANCZOS)
    c.paste(lg, (w - lw - int(w * 0.025), h - lg.height - int(h * 0.04)), lg)
    path = f"wrap/{i:02d}-{tier}.png"; c.save(path)
    slug = re.sub(r"[^a-z0-9]+", "-", D[i-1][0].lower()).strip("-")
    img = call("POST", f"{API}/uploads/images.json", None, {"file_name": f"buddha-beans-retro-{slug}-{tier}-v2.png",
                                                            "contents": base64.b64encode(open(path, "rb").read()).decode()})["id"]
    call("PUT", f"{API}/shops/{SHOP}/products/{it['id']}.json", None, {"print_areas": [{"variant_ids": [v], "placeholders": [
        {"position": "front", "images": [{"id": img, "x": 0.5, "y": 0.5, "scale": 1, "angle": 0}]}]}]})
    n += 1
print("updated", n)
