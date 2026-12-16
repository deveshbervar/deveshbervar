"""Contribution graph for the last year."""
import os
from build import CFG, THEMES, text, title, save
from stats import api, waiting

def main():
    if not os.getenv("GITHUB_TOKEN"):
        return waiting("contributions", "contributions")
    q = "query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount weekday}}}}}}"
    cal = api("graphql", {"query": q, "variables": {"u": CFG["user"]}})["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    t = THEMES["dark"]
    b = title(t, "contributions", f"{cal['totalContributions']} in the last year")
    for w, week in enumerate(cal["weeks"]):
        for day in week["contributionDays"]:
            n = day["contributionCount"]
            op = 0 if not n else min(1, .35 + n/10)
            x, y = 24 + w*15.7, 54 + day["weekday"]*15
            b += f'<rect x="{x:.1f}" y="{y}" width="12" height="12" rx="3" fill="{t["card"]}"/><rect x="{x:.1f}" y="{y}" width="12" height="12" rx="3" fill="{t["accent"]}" opacity="{op:.2f}"/>'
    save("contributions", 180, b, t)

if __name__ == "__main__":
    main()
