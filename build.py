"""Builds the profile SVGs. Edit LOG / TAGLINE, then run: python build.py"""
import json, math, os
from html import escape

NAME = "DEVESH"
TAGLINE = "Physics undergrad exploring AI and scientific computing"
PLACE = "Haryana, India"
LOG = [  # (message, when) - newest first
    ("building AI + physics projects", "now"),
    ("preparing for research internships", "now"),
    ("forked MNE-Python and HSF Phoenix to dig into", "2026"),
    ("wrote small Python projects: calculator, list", "2025"),
    ("started exploring open source: pandas, scikit-learn", "2024"),
    ("init: B.Sc. Physics (Hons.), Central University of Haryana", "uni"),
]
THEMES = {
    "dark":  dict(bg="#160b0d", line="#2c1719", tile="#211113", text="#f5e9ea", dim="#9d8486", red="#ff2d3a", off="#2a1214"),
    "light": dict(bg="#fdf1ec", line="#f3ddd5", tile="#f8e5df", text="#2a1415", dim="#8c6f70", red="#d9101f", off="#f5ded8"),
}
FONT = {"D": ["11110","10001","10001","10001","10001","10001","11110"],
        "E": ["11111","10000","10000","11110","10000","10000","11111"],
        "V": ["10001","10001","10001","10001","10001","01010","00100"],
        "S": ["01111","10000","10000","01110","00001","00001","11110"],
        "H": ["10001","10001","10001","11111","10001","10001","10001"]}

def text(x, y, s, fill, size=13, extra=""):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" {extra}>{escape(s)}</text>'

def save(name, theme, h, body):
    t = THEMES[theme]
    with open(f"assets/{name}-{theme}.svg", "w") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="880" height="{h}" viewBox="0 0 880 {h}" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace">'
                f'<rect width="880" height="{h}" rx="10" fill="{t["bg"]}" stroke="{t["line"]}"/>{body}</svg>')

def title(t, label, cmd):
    return (f'<rect x="24" y="24" width="8" height="8" fill="{t["red"]}"/>'
            + text(40, 33, label, t["text"], 14, 'font-weight="700"')
            + text(40 + len(label) * 9 + 12, 33, cmd, t["dim"], 12))

def portrait(t, dark):
    out = []
    if os.path.exists("photo.jpg"):
        from PIL import Image, ImageOps
        n = 48
        im = ImageOps.autocontrast(ImageOps.fit(Image.open("photo.jpg").convert("L"), (n, n)))
        for y in range(n):
            for x in range(n):
                v = im.getpixel((x, y)) / 255
                a = v if dark else 1 - v
                out.append(f'<circle cx="{26+x*4.6:.1f}" cy="{22+y*4.6:.1f}" r="2" fill="{t["red"]}" opacity="{0.08+0.92*a:.2f}"/>')
    else:  # dotted atom until a photo is available
        for tilt in (0, 60, 120):
            c, s = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
            for i in range(60):
                a = i * math.tau / 60
                x, y = 105 * math.cos(a), 38 * math.sin(a)
                out.append(f'<circle cx="{135+x*c-y*s:.1f}" cy="{132+x*s+y*c:.1f}" r="2.4" fill="{t["red"]}"/>')
        out.append(f'<circle cx="135" cy="132" r="13" fill="{t["red"]}"/>')
    return "".join(out)

icons = json.load(open("icons.json"))
for theme, t in THEMES.items():
    b = portrait(t, theme == "dark")
    for i, ch in enumerate(NAME):
        for r, row in enumerate(FONT[ch]):
            for c, bit in enumerate(row):
                b += f'<rect x="{272+(i*6+c)*16.6:.1f}" y="{42+r*19}" width="13" height="15" rx="2" fill="{t["red" if bit=="1" else "off"]}"/>'
    b += text(272, 209, TAGLINE, t["text"], 15, 'font-weight="700"')
    b += f'<rect x="272" y="227" width="7" height="7" fill="{t["red"]}"/>' + text(286, 235, PLACE, t["dim"], 12)
    save("hero", theme, 264, b)

    b = title(t, "about", "git log --graph")
    b += f'<path d="M36 66V{66+(len(LOG)-1)*28}" stroke="{t["red"]}" stroke-width="2"/>'
    for i, (msg, when) in enumerate(LOG):
        y = 66 + i * 28
        b += f'<circle cx="36" cy="{y}" r="5" fill="{t["bg"] if i == 0 else t["red"]}" stroke="{t["red"]}" stroke-width="2"/>'
        sha = f"{abs(hash_ := sum(map(ord, msg)) * 2654435761) % 16**7:07x}"
        x = 130
        b += text(56, y+4, sha, t["dim"], 12)
        if i == 0:
            b += text(x, y+4, "(HEAD -> main)", t["red"], 12, 'font-weight="700"'); x += 112
        b += text(x, y+4, msg, t["text"], 12) + text(852, y+4, when, t["dim"], 11, 'text-anchor="end"')
    save("log", theme, 66 + len(LOG) * 28, b)

    b = title(t, "stack", f"ls ~/stack | wc -l  {len(icons)}")
    for i, (name, (path, hexc)) in enumerate(icons.items()):
        x = 24 + i * 105
        lum = sum(int(hexc[k:k+2], 16) for k in (0, 2, 4)) / 3
        col = t["text"] if (theme == "dark" and lum < 100) or (theme == "light" and lum > 190) else f"#{hexc}"
        b += f'<rect x="{x}" y="52" width="97" height="92" rx="8" fill="{t["tile"]}"/>'
        b += f'<path transform="translate({x+32} 66) scale(1.4)" fill="{col}" d="{path}"/>'
        b += text(x+48, 128, name, t["text"], 11, 'text-anchor="middle"')
    save("stack", theme, 168, b)
