"""Live GitHub statistics. Needs GITHUB_TOKEN (the workflow provides it)."""
import json, os, urllib.request
from build import CFG, THEMES, text, title, save

def api(path, body=None):
    req = urllib.request.Request("https://api.github.com/" + path, data=json.dumps(body).encode() if body else None,
                                 headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "profile"})
    with urllib.request.urlopen(req, timeout=30) as r:
        out = json.load(r)
    if isinstance(out, dict) and out.get("errors"):
        raise RuntimeError(out["errors"])
    return out

def waiting(name, label):
    t = THEMES["dark"]
    save(name, 100, title(t, label, "") + text(24, 70, "Waiting for the first workflow run", t["dim"]), t)

def main():
    if not os.getenv("GITHUB_TOKEN"):
        return waiting("stats", "stats")
    t, u = THEMES["dark"], api("users/" + CFG["user"])
    repos = api(f"users/{CFG['user']}/repos?per_page=100&type=owner")
    items = [("public repos", u["public_repos"]), ("original repos", sum(not r["fork"] for r in repos)),
             ("stars", sum(r["stargazers_count"] for r in repos)), ("followers", u["followers"])]
    b = title(t, "stats", "gh api /users")
    for i, (k, v) in enumerate(items):
        x = 24 + i*211
        b += f'<rect x="{x}" y="52" width="199" height="76" rx="10" fill="{t["card"]}"/>'
        b += text(x+16, 92, v, t["accent"], 30, 'font-weight="700"') + text(x+16, 114, k, t["dim"], 12)
    save("stats", 150, b, t)

if __name__ == "__main__":
    main()
