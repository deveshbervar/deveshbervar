"""Recently pushed repositories."""
import os
from build import CFG, THEMES, text, title, save
from stats import api, waiting

def main():
    if not os.getenv("GITHUB_TOKEN"):
        return waiting("activity", "activity")
    t = THEMES["dark"]
    repos = api(f"users/{CFG['user']}/repos?sort=pushed&per_page=20&type=owner")
    repos = [r for r in repos if r["name"] != CFG["user"]][:5]
    b = title(t, "activity", "recently pushed")
    for i, r in enumerate(repos):
        y = 66 + i*28
        b += text(24, y, r["name"][:48], t["text"], 13) + text(470, y, ("fork, " if r["fork"] else "") + (r["language"] or "other"), t["accent"], 12)
        b += text(852, y, r["pushed_at"][:10], t["dim"], 12, 'text-anchor="end"')
    save("activity", 200, b, t)

if __name__ == "__main__":
    main()
