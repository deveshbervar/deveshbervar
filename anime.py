"""Original anime-style night scene plus avatar portrait. Put your own art in assets/custom-banner.jpg to replace the scene."""
import base64, io, os, random
from build import CFG, THEMES, text, save

def uri(img):
    buf = io.BytesIO(); img.save(buf, "JPEG", quality=85)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()

def art(t, mode):
    if os.path.exists("assets/custom-banner.jpg"):
        from PIL import Image, ImageOps
        im = ImageOps.fit(Image.open("assets/custom-banner.jpg").convert("RGB"), (880, 330))
        return f'<image href="{uri(im)}" width="880" height="330"/>'
    d = mode == "dark"
    sky, moon, far, near = ("#2b1466", "#e9dcff", "#3b2385", "#12092b") if d else ("#cdb9ff", "#ffffff", "#9d7ce8", "#3d2482")
    r = random.Random(7)
    s = (f'<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{t["bg"]}"/><stop offset="1" stop-color="{sky}"/></linearGradient></defs>'
         f'<rect width="880" height="330" fill="url(#s)"/>')
    for i in range(90):
        s += f'<circle cx="{r.randint(5,875)}" cy="{r.randint(5,220)}" r="{r.choice([.8,1,1.6])}" fill="{moon}"><animate attributeName="opacity" values="1;.2;1" dur="{r.randint(3,7)}s" repeatCount="indefinite"/></circle>'
    s += f'<circle cx="720" cy="110" r="96" fill="{moon}" opacity=".18"/><circle cx="720" cy="110" r="74" fill="{moon}"/>'
    s += f'<ellipse cx="720" cy="110" rx="140" ry="32" fill="none" stroke="{t["accent"]}" stroke-width="2" transform="rotate(-18 720 110)"/>'
    s += f'<path d="M0 270L110 215 210 262 330 205 450 265 560 225 660 262 880 190V330H0Z" fill="{far}"/>'
    s += f'<path d="M0 305Q200 270 420 310T640 270Q720 232 790 262T880 285V330H0Z" fill="{near}"/>'
    # stargazer: flowing scarf, coat, head with swept hair, telescope
    s += f'<g fill="{near}"><path d="M695 176q-35-4-70 14 28-2 40 4-22 8-30 22 34-20 62-22z" fill="{t["accent"]}"/>'
    s += '<path d="M688 180q14-8 28 2l12 76h-14l-7-36-10 36h-18z"/><circle cx="702" cy="162" r="15"/>'
    s += '<path d="M686 164q-4-24 20-22 18 2 17 20l12 8q-18 2-25-12-8 10-24 6z"/></g>'
    s += f'<g stroke="{near}" stroke-width="5" fill="none"><path d="M762 212l-16 48M762 212l18 46M762 212v44"/><path d="M738 224l52-30" stroke-width="12"/></g>'
    return s

def scene(t, mode):
    s = art(t, mode)
    name = CFG["name"]
    s += f'<text x="222" y="150" fill="{t["text"]}" stroke="{t["accent"]}" stroke-width="3" paint-order="stroke" font-size="84" font-weight="900" font-style="italic" font-family="Impact,Arial Black,sans-serif" letter-spacing="4">{name}</text>'
    s += f'<path d="M222 168h330l-24 7H210z" fill="{t["accent"]}"/>'
    s += f'<rect x="212" y="188" width="450" height="56" rx="8" fill="{t["bg"]}" opacity=".75"/>'
    s += text(224, 210, CFG["tagline"], t["text"], 13, 'textLength="426" lengthAdjust="spacingAndGlyphs"')
    return s + text(224, 232, CFG["place"], t["dim"], 12)

def portrait(t):
    if not os.path.exists("photo.jpg"):
        return ""
    from PIL import Image, ImageOps
    g = ImageOps.posterize(ImageOps.autocontrast(ImageOps.fit(Image.open("photo.jpg").convert("L"), (240, 240))).convert("RGB"), 3).convert("L")
    im = ImageOps.colorize(g, "#12062e", "#f1e8ff", mid="#8b4dff")
    return (f'<clipPath id="c"><circle cx="112" cy="165" r="78"/></clipPath><image href="{uri(im)}" x="34" y="87" width="156" height="156" clip-path="url(#c)"/>'
            f'<circle cx="112" cy="165" r="80" fill="none" stroke="{t["accent"]}" stroke-width="4"/>')

def main():
    t = THEMES["dark"]
    save("anime-banner", 330, scene(t, "dark"), t)

if __name__ == "__main__":
    main()
