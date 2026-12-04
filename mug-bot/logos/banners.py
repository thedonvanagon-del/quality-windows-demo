import base64
from logos import LOGOS, FACES, esc
from PIL import Image
import io

S = "/tmp/claude-0/-home-user-quality-windows-demo/9a9a3d68-063e-5147-b7fd-53d1bb574a2b/scratchpad"
MUGS = [f"{S}/mascot/mock/02.jpg", f"{S}/bake/mocka/Orange.jpg", f"{S}/sweater/mock/01-front.jpg"]
THEMES = [  # bg, ink, accent, button text color
    ("#f6ecdd", "#2b1a12", "#e5582b", "#f6ecdd"),
    ("#f3ecd6", "#1d1410", "#c2462b", "#e6b833"),
    ("#e9f0d9", "#1f2a17", "#4f8a3c", "#ffffff"),
    ("#fbe3c8", "#2b1a12", "#e5582b", "#fbe3c8"),
    ("#efe4f5", "#241733", "#7b5aa6", "#ffffff"),
]

def b64(path, size=None):
    im = Image.open(path).convert("RGB")
    if size: im = im.resize(size)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=90)
    return base64.b64encode(buf.getvalue()).decode()

def banner(k):
    bg, ink, acc, btxt = THEMES[k]
    logo = base64.b64encode(open(f"art/L{k+1}.png", "rb").read()).decode()
    g = [f'<rect width="1920" height="720" fill="{bg}"/>']
    g.append(f'<image href="data:image/png;base64,{logo}" x="70" y="60" width="600" height="600"/>')
    g.append(f'<text x="1330" y="170" font-family="Cooper" font-size="84" fill="{ink}" text-anchor="middle">THE MUG SHOP IS OPEN</text>')
    g.append(f'<text x="1330" y="230" font-family="FrauncesI" font-size="40" fill="{acc}" text-anchor="middle">Retro mugs for your first cup. Puns included.</text>')
    for j, m in enumerate(MUGS):
        x = 760 + j * 380
        g.append(f'<rect x="{x+8}" y="278" width="340" height="300" rx="26" fill="{ink}"/>'
                 f'<rect x="{x}" y="270" width="340" height="300" rx="26" fill="#ffffff" stroke="{ink}" stroke-width="5"/>'
                 f'<clipPath id="c{j}"><rect x="{x}" y="270" width="340" height="300" rx="26"/></clipPath>'
                 f'<image href="data:image/jpeg;base64,{b64(m, (300, 300))}" x="{x+20}" y="270" width="300" height="300" clip-path="url(#c{j})"/>')
    g.append(f'<rect x="1150" y="610" width="360" height="80" rx="40" fill="{ink}"/>'
             f'<text x="1330" y="663" font-family="Bowlby" font-size="34" fill="{btxt}" text-anchor="middle" letter-spacing="4">SHOP MUGS</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 720" width="1920" height="720">'
            f'<style>{FACES}</style>{"".join(g)}</svg>')

for k in range(5):
    open(f"svg/B{k+1}.svg", "w").write(banner(k))
