"""Charts for the GitHub profile. Values and accessible descriptions share one source."""

from calendar import month_abbr

from svg import (
    INK,
    LIME,
    MILK,
    MINT,
    PINK,
    animate,
    card,
    dot,
    flower,
    gradient,
    group,
    label,
    path,
    rect,
    rings,
    spark,
    text,
    title,
)


def totals(s):
    year = max(s["years"])
    alt = (
        f"{s['total']:,} GitHub contributions since {min(s['years'])} on "
        f"{s['active']:,} active days, including {s['years'][year]:,} contributions in {year}."
    )
    body = rings(420, 34, 32, 18, 8, MILK, 0.2)
    body += label(34, 51, f"GitHub  /  Since {min(s['years'])}", MILK)
    body += title(29, 156, f"{s['total']:,}", 129, MILK, 370)
    body += title(35, 209, "total contributions", 33, MILK)
    body += animate(spark(387, 169, 29, LIME), "pop", 130)
    body += label(36, 250, f"By month  /  {year}", MILK)
    maximum = max(1, max(s["months"]))
    for i in range(12):
        x = 36 + i * 32
        body += rect(x, 263, 25, 62, MILK, 5, 0.13)
        if i < len(s["months"]) and s["months"][i]:
            height = max(3, 62 * s["months"][i] / maximum)
            color = LIME if s["months"][i] == maximum else MILK
            body += animate(rect(x, 325 - height, 25, height, color, 5), delay=i * 22)
        body += label(x + 12, 345, month_abbr[i + 1][0], MILK, 13, "middle")
    for x, caption, value in [(34, "Active days", s["active"]), (230, f"In {year}", s["years"][year])]:
        body += rect(x, 362, 186, 88, MILK, 16, 0.13)
        body += label(x + 16, 390, caption, MILK)
        body += title(x + 15, 433, f"{value:,}", 44, MILK, 152)
    return card(450, 480, "url(#violet)", body, alt, gradient("violet", "#5c1aff", "#3605db")), alt


def streak(s):
    alt = f"Longest GitHub streak of {s['best']} days. Activity over the past 26 weeks and all-time contributions by weekday."
    body = label(34, 51, "Longest streak")
    body += title(29, 165, str(s["best"]), 145, limit=152)
    body += title(188, 129, "days", 40)
    body += title(189, 163, "in a row", 25)
    active = sum(v > 0 for v in s["grid"]) / len(s["grid"])
    body += rings(361, 110, 50, 0, 1, INK, 0.24)
    body += (
        f'<circle cx="361" cy="110" r="50" fill="none" stroke="{INK}" stroke-width="10" '
        f'transform="rotate(-90 361 110)" stroke-linecap="round" pathLength="100" '
        f'stroke-dasharray="{100 * active:.2f} 100"/>'
    )
    body += title(361, 120, f"{active:.0%}", 30, align="middle")
    body += label(361, 191, "Active days", size=12, align="middle")
    alt += f" Active on {active:.0%} of days in this grid."
    body += label(35, 216, "Last 26 weeks")
    peak = max(1, max(s["grid"]))
    for i, value in enumerate(s["grid"]):
        level = 0.1 if not value else 0.25 + 0.75 * (value / peak) ** 0.5
        body += rect(35 + i // 7 * 14.72, 230 + i % 7 * 12, 12, 10, INK, 2, level)
    body += label(35, 344, "All contributions by weekday", size=13)
    top = max(1, max(s["weekdays"]))
    for i, (day, value) in enumerate(zip(["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"], s["weekdays"])):
        h = 66 * value / top
        x = 35 + i * 55
        body += animate(rect(x, 425 - h, 48, h, INK, 7, 1 if value == top else 0.28), delay=i * 50)
        body += label(x + 24, 447, day, INK, 14, "middle")
    return card(450, 480, "url(#lime)", body, alt, gradient("lime", "#c8f546", "#e0fa91")), alt


def languages(s):
    counts = s["languages"]
    common = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    total = sum(counts.values())
    parts = common[:5]
    if len(common) > 5:
        parts.append(("Other", sum(n for _, n in common[5:])))
    name, value = parts[0]
    percent = f"{value / total:.0%}"
    alt = (
        f"Primary languages of {total} public repositories with a detected language. "
        + ", ".join(f"{key} ({n})" for key, n in parts)
        + "."
    )
    body = dot(890, -45, 150, PINK)
    body += group("translate(704 79) rotate(-29)", rect(-86, -25, 172, 50, LIME, 25))
    body += animate(spark(807, 112, 41), "pop")
    body += label(39, 51, f"Primary language of {total} public repos", MILK, 15)
    body += title(35, 145, name, 95, MILK, 457)
    body += title(504, 145, percent, 49, LIME, 105)
    colors = [LIME, PINK, "#ff9b5e", MINT, MILK, "#b7a2ff"]
    left, bars = 40, ""
    for i, (lang, n) in enumerate(parts):
        width = n / total * 820
        bars += rect(left, 177, width, 22, colors[i])
        left += width
        x = 41 + i * 137
        short = {"Jupyter Notebook": "Jupyter", "JavaScript": "JS", "TypeScript": "TS"}.get(
            lang, lang[:7]
        )
        body += dot(x + 5, 231, 6, colors[i])
        body += text(x + 20, 237, f"{short} {n / total:.0%}", 17, MILK, 700)
    body += animate(bars, "sweep", 110)
    return card(900, 273, "url(#violet)", body, alt, gradient("violet", "#743dff", "#4711f5")), alt


def projects(s):
    recent = s["recent"]
    alt = (
        f"{s['repo_count']} public non-fork repositories and {s['stars']} stars. "
        + "Recent pushes to "
        + ", ".join(r["name"] for r in recent)
        + "."
    )
    body = rings(397, 86, 24, 15, 8, INK, 0.24)
    body += label(34, 51, "Public repositories")
    body += title(30, 145, str(s["repo_count"]), 108, limit=177)
    body += spark(399, 86, 29, INK)
    body += title(207, 140, f"{s['stars']} stars", 30, limit=132)
    body += title(35, 181, f"{len(s['languages'])} languages", 33)
    body += label(36, 231, "Recently updated")
    for i, repo in enumerate(recent):
        y = 245 + i * 42
        body += rect(34, y, 381, 37, INK, 9, 0.09)
        body += title(46, y + 26, repo["name"], 22, limit=275)
        lang = (repo["primaryLanguage"] or {}).get("name", "")
        short = {"JavaScript": "JS", "TypeScript": "TS", "Jupyter Notebook": "Jupyter"}.get(lang, lang)
        body += label(402, y + 25, short[:8], size=13, align="end")
    return card(450, 397, "url(#orange)", body, alt, gradient("orange", "#ff6132", "#ff966d")), alt


def history(s):
    years = list(s["years"].items())
    year, peak = max(years, key=lambda pair: pair[1])
    alt = "GitHub contributions by year. " + ", ".join(f"{y} ({v:,})" for y, v in years) + "."
    body = label(34, 51, "Most active year")
    body += title(30, 145, str(year), 107, limit=300)
    body += title(35, 181, f"{peak:,} contributions", 31)
    body += flower(405, 43, 57, MILK)
    step = 315 / max(1, len(years) - 1)
    points = [
        (round(68 + i * step), round(317 - 89 * count / max(1, peak)))
        for i, (_, count) in enumerate(years)
    ]
    for y in [228, 272, 317]:
        body += path(f"M35 {y}H415", stroke=INK, opacity=0.15)
    line = "M" + " L".join(f"{x} {y}" for x, y in points)
    body += path(f"{line}V330H68Z", "url(#area)")
    body += (
        f'<path d="{line}" fill="none" stroke="{INK}" stroke-width="4" '
        'class="trace" pathLength="1" stroke-linejoin="round"/>'
    )
    for (x, y), (yr, value) in zip(points, years):
        body += dot(x, y, 6, INK)
        body += label(x, y - 14, f"{value:,}", size=15, align="middle")
        body += label(x, 361, str(yr), size=15, align="middle")
    defs = (
        gradient("rose", "#ff94ab", "#ff6b9b")
        + '<linearGradient id="area" x2="0" y2="1"><stop stop-color="#9b1558" stop-opacity=".6"/>'
        '<stop offset="1" stop-color="#ac1956" stop-opacity="0"/></linearGradient>'
    )
    return card(450, 397, "url(#rose)", body, alt, defs), alt
