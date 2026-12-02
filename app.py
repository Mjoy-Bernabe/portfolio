import datetime
import os
import json
import re
import time
import urllib.request

from flask import Flask, render_template
from config import Config

app = Flask(__name__, static_folder="public/static", static_url_path="/static")
app.config.from_object(Config)

_cache = {"time": 0, "repos": []}
_cal_cache = {"time": 0, "data": None}


def get_repos(username, limit=6):
    """Fetch your latest public GitHub repos (cached for 10 minutes)."""
    if time.time() - _cache["time"] < 600:
        return _cache["repos"]
    repos = []
    try:
        url = f"https://api.github.com/users/{username}/repos?sort=updated&per_page=30"
        req = urllib.request.Request(url, headers={"User-Agent": "portfolio-app"})
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.load(resp)
        repos = [r for r in data if not r.get("fork")][:limit]
    except Exception:
        repos = []  # no internet / wrong username: the section just hides
    _cache.update(time=time.time(), repos=repos)
    return repos


def get_contributions(username):
    """Read your public GitHub contribution calendar (cached for 10 minutes)."""
    if time.time() - _cal_cache["time"] < 600:
        return _cal_cache["data"]
    data = None
    try:
        url = f"https://github.com/users/{username}/contributions"
        req = urllib.request.Request(url, headers={"User-Agent": "portfolio-app"})
        with urllib.request.urlopen(req, timeout=8) as resp:
            html = resp.read().decode("utf-8", "ignore")
        tips = dict(re.findall(r'<tool-tip[^>]*\sfor="([^"]+)"[^>]*>([^<]*)</tool-tip>', html))
        days = []
        for tag in re.findall(r"<td[^>]*ContributionCalendar-day[^>]*>", html):
            d = re.search(r'data-date="([^"]+)"', tag)
            lv = re.search(r'data-level="(\d)"', tag)
            i = re.search(r'\sid="([^"]+)"', tag)
            if d and lv:
                days.append({"date": d.group(1), "level": int(lv.group(1)),
                             "tip": tips.get(i.group(1), d.group(1)) if i else d.group(1)})
        days.sort(key=lambda x: x["date"])
        if days:
            offset = (datetime.date.fromisoformat(days[0]["date"]).weekday() + 1) % 7  # Sunday = 0
            months, last_col = [], -9
            for n, day in enumerate(days):
                day["col"] = (offset + n) // 7 + 2
                day["row"] = (offset + n) % 7 + 2
                dt = datetime.date.fromisoformat(day["date"])
                if dt.day == 1 or n == 0:
                    if months and day["col"] - last_col < 3 and len(months) == 1:
                        months.pop()  # drop a cramped first partial month
                    if not months or day["col"] - last_col >= 3:
                        months.append({"name": dt.strftime("%b"), "col": day["col"]})
                        last_col = day["col"]
            total = re.search(r"([\d,]+)\s+contributions?\s+in the last year", html)
            data = {"days": days, "months": months, "total": total.group(1) if total else ""}
    except Exception:
        data = None  # no internet / wrong username: the graph just hides
    _cal_cache.update(time=time.time(), data=data)
    return data


def skill_rows():
    """Flatten the skill groups (no duplicates) and split them into two carousel rows."""
    seen, flat = set(), []
    for g in Config.SKILLS:
        for s in g["items"]:
            if s["name"] not in seen:
                seen.add(s["name"])
                flat.append(s)
    return [flat[0::2], flat[1::2]]


@app.route("/")
def home():
    resume_ok = os.path.exists(os.path.join(app.static_folder, Config.RESUME))
    return render_template(
        "home.html",
        c=Config,
        resume_ok=resume_ok,
        year=datetime.date.today().year,
    )


if __name__ == "__main__":
    app.run(debug=True, port=5001)
