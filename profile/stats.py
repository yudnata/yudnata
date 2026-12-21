"""Read GitHub's contribution calendar and public, non-fork repositories."""

import json
import subprocess
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

LOGIN = "yudnata"
FIRST_YEAR = 2023
CACHE = Path(__file__).parent / ".cache" / "stats.json"


def github(query, **variables):
    command = ["gh", "api", "graphql", "-f", f"query={query}"]
    for key, value in variables.items():
        command.extend(["-f", f"{key}={value}"])
    raw = subprocess.check_output(command, encoding="utf-8")
    result = json.loads(raw)
    if result.get("errors"):
        raise ValueError(result["errors"])
    return result["data"]["user"]


def calendar(today):
    # GitHub limits each collection to one year. Only request day totals.
    blocks = []
    for year in range(FIRST_YEAR, today.year + 1):
        blocks.append(f"""
          y{year}: contributionsCollection(
            from: "{year}-01-01T00:00:00Z", to: "{year}-12-31T23:59:59Z"
          ) {{
            contributionCalendar {{
              totalContributions
              weeks {{ contributionDays {{ date contributionCount }} }}
            }}
          }}""")
    data = github("query($login:String!) {user(login:$login) {" + "".join(blocks) + "}}", login=LOGIN)
    days = {}
    for key, block in data.items():
        graph = block["contributionCalendar"]
        entries = {
            d["date"]: d["contributionCount"]
            for w in graph["weeks"]
            for d in w["contributionDays"]
            if d["date"].startswith(key[1:]) and d["date"] <= today.isoformat()
        }
        if not entries or sum(entries.values()) != graph["totalContributions"]:
            raise ValueError(f"Incomplete calendar for {key}")
        days.update(entries)
    return days


def repositories():
    query = """
    query($login: String!, $cursor: String) {
      user(login: $login) {
        repositories(privacy: PUBLIC, ownerAffiliations: OWNER, isFork: false,
                     first: 100, after: $cursor, orderBy: {field: PUSHED_AT, direction: DESC}) {
          nodes { name stargazerCount primaryLanguage {name} }
          pageInfo { hasNextPage endCursor }
        }
      }
    }"""
    params = {"login": LOGIN}
    repos = []
    while True:
        page = github(query, **params)["repositories"]
        repos.extend(page["nodes"])
        if not page["pageInfo"]["hasNextPage"]:
            break
        params["cursor"] = page["pageInfo"]["endCursor"]
    if not repos:
        raise ValueError("No public repositories returned")
    return repos


def load(offline=False):
    if offline:
        return json.loads(CACHE.read_text(encoding="utf-8"))
    today = datetime.now(timezone(timedelta(hours=8))).date()
    data = {"today": today.isoformat(), "days": calendar(today), "repos": repositories()}
    CACHE.parent.mkdir(exist_ok=True)
    CACHE.write_text(json.dumps(data), encoding="utf-8")
    return data


def summarize(data):
    today = date.fromisoformat(data["today"])
    days = {date.fromisoformat(k): v for k, v in data["days"].items()}
    repos = data["repos"]
    annual = Counter()
    weekdays = [0] * 7
    best = streak = 0
    cursor = date(FIRST_YEAR, 1, 1)
    while cursor <= today:
        count = days.get(cursor, 0)
        annual[cursor.year] += count
        weekdays[cursor.weekday()] += count
        streak = streak + 1 if count else 0
        best = max(best, streak)
        cursor += timedelta(days=1)
    # Use the primary language once per repo so large generated files don't dominate.
    languages = Counter(r["primaryLanguage"]["name"] for r in repos if r["primaryLanguage"])
    start = today - timedelta(days=today.weekday() + 25 * 7)
    grid = [days.get(start + timedelta(days=i), 0) for i in range((today - start).days + 1)]
    return {
        "years": annual,
        "total": sum(annual.values()),
        "best": best,
        "weekdays": weekdays,
        "active": sum(v > 0 for v in days.values()),
        "grid": grid,
        "months": [
            sum(v for d, v in days.items() if d.year == today.year and d.month == m)
            for m in range(1, today.month + 1)
        ],
        "languages": languages,
        "repo_count": len(repos),
        "stars": sum(r["stargazerCount"] for r in repos),
        "recent": [r for r in repos if r["name"] != LOGIN][:3],
    }


if __name__ == "__main__":
    stats = summarize(load())
    stats.pop("grid")
    print(stats)
