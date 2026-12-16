"""Main SVG engine: hero, about log and stack. Also holds shared helpers."""
import hashlib, json
from html import escape
CFG = json.load(open("config.json", encoding="utf-8"))
THEMES = CFG["themes"]

def text(x, y, s, fill, size=13, extra=""):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" {extra}>{escape(str(s))}</text>'

def save(name, h, body, t):
    with open(f"assets/{name}.svg", "w", encoding="utf-8") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="880" height="{h}" viewBox="0 0 880 {h}" font-family="ui-monospace,Menlo,Consolas,monospace">'
                f'<rect x="1" y="1" width="878" height="{h-2}" rx="14" fill="{t["bg"]}" stroke="{t["line"]}" stroke-width="1.5"/>{body}</svg>')

def title(t, label, cmd):
    return (f'<rect x="24" y="24" width="9" height="9" fill="{t["accent"]}"/>' + text(42, 34, label, t["text"], 15, 'font-weight="700"')
            + text(52 + len(label)*10, 34, cmd, t["dim"], 12))

def main():
    from anime import scene, portrait
    icons = json.load(open("icons.json"))
    for mode, t in THEMES.items():
        save(f"hero-{mode}", 330, scene(t, mode) + portrait(t), t)
        log = CFG["log"]
        b = title(t, "about", "git log --graph") + f'<path d="M36 66V{66+(len(log)-1)*28}" stroke="{t["accent"]}" stroke-width="2"/>'
        for i, (msg, when) in enumerate(log):
            y = 66 + i*28
            b += f'<circle cx="36" cy="{y}" r="5" fill="{t["accent"]}"/>' + text(56, y+4, hashlib.sha1(msg.encode()).hexdigest()[:7], t["dim"], 12)
            x = 130
            if i == 0:
                b += text(x, y+4, "(HEAD -> main)", t["accent"], 12); x += 112
            b += text(x, y+4, msg, t["text"], 12) + text(852, y+4, when, t["dim"], 11, 'text-anchor="end"')
        save(f"log-{mode}", 66 + len(log)*28, b, t)
        b = title(t, "stack", f"ls ~/stack | wc -l  {len(icons)}")
        for i, (name, (path, hexc)) in enumerate(icons.items()):
            x = 24 + i*105
            lum = sum(int(hexc[k:k+2], 16) for k in (0, 2, 4)) / 3
            col = t["text"] if (mode == "dark" and lum < 100) or (mode == "light" and lum > 190) else "#" + hexc
            b += f'<rect x="{x}" y="52" width="97" height="92" rx="10" fill="{t["card"]}" stroke="{t["line"]}"/>'
            b += f'<path transform="translate({x+32} 66) scale(1.4)" fill="{col}" d="{path}"/>' + text(x+48, 128, name, t["text"], 11, 'text-anchor="middle"')
        save(f"stack-{mode}", 168, b, t)

if __name__ == "__main__":
    main()
