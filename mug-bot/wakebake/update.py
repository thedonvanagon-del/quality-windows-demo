import base64, json, re, sys
sys.path.insert(0, "/home/user/quality-windows-demo/mug-bot")
from mugbot.http import call
from designs import D
API, SHOP = "https://api.printify.com/v1", 29217342
items = json.load(open("printify.json"))
done = 0
for it in items:
    i, tier = it["n"], it["tier"]
    if i in (16, 20):
        continue
    slug = re.sub(r"[^a-z0-9]+", "-", D[i - 1][0].lower()).strip("-")
    png = open(f"wrap/{i:02d}-{tier}.png", "rb").read()
    img = call("POST", f"{API}/uploads/images.json", None, {"file_name": f"buddha-beans-wakebake-{slug}-{tier}-v2.png",
                                                            "contents": base64.b64encode(png).decode()})["id"]
    p = call("GET", f"{API}/shops/{SHOP}/products/{it['id']}.json")
    vids = [v["id"] for v in p["variants"] if v["is_enabled"]]
    call("PUT", f"{API}/shops/{SHOP}/products/{it['id']}.json", None, {"print_areas": [{"variant_ids": vids, "placeholders": [
        {"position": "front", "images": [{"id": img, "x": 0.5, "y": 0.5, "scale": 1, "angle": 0}]}]}]})
    done += 1
print("updated", done)
