"""Shorter copy and larger type for narrow GitHub profile columns."""

from svg import (
    BLUE,
    INK,
    LIME,
    MILK,
    MINT,
    ORANGE,
    PANEL,
    PINK,
    SOFT,
    arrow,
    card,
    dot,
    heatmap,
    pair,
    path,
    rect,
    rings,
    spark,
    title,
)


def contributions(s, alt):
    return pair(activity(s, "totals", alt), activity(s, "streak", alt), 501, alt)


def activity(s, name, alt):
    year = max(s["years"])
    if name == "totals":
        bg = BLUE
        body = rings(400, 30, 16, 25, 6, MILK, 0.24)
        body += title(30, 78, "GitHub since 2023", 37, MILK, native=True)
        body += title(26, 204, f"{s['total']:,}", 139, MILK, 390)
        body += title(34, 278, "contributions", 52, MILK)
        peak = max(1, max(s["months"]))
        for i, n in enumerate(s["months"]):
            h = max(3, n / peak * 83)
            body += rect(35 + i * 32, 395 - h, 24, h, LIME if n == peak else MILK, 5)
        body += title(33, 456, f"{s['years'][year]:,} in {year}", 42, MILK, native=True)
    elif name == "streak":
        bg = LIME
        body = title(30, 78, "Longest streak", 42, native=True)
        body += title(27, 205, s["best"], 139, limit=151)
        body += title(195, 161, "days", 55) + title(196, 207, "in a row", 39, native=True)
        body += title(33, 299, "Last 26 weeks", 37, native=True)
        body += heatmap(s["grid"], 326, 18, 15)
    elif name == "projects":
        bg = ORANGE
        body = rings(422, 44, 15, 23, 6, INK, 0.24) + spark(350, 90, 42, INK)
        body += title(31, 162, s["repo_count"], 157, limit=280)
        body += title(34, 237, "public repos", 55, limit=382)
        body += title(34, 349, f"{len(s['languages'])} languages", 43, limit=382, native=True)
        body += title(34, 417, f"{s['stars']} stars", 43, limit=382, native=True)
    elif name == "history":
        bg = PINK
        best, count = max(s["years"].items(), key=lambda p: p[1])
        body = title(30, 78, "Most active year", 40, native=True)
        body += title(28, 195, best, 124)
        body += title(33, 264, f"{count:,} contributions", 39, limit=386, native=True)
        step = 375 / len(s["years"])
        for i, (y, n) in enumerate(s["years"].items()):
            h = max(3, 97 * n / max(count, 1))
            x = 36 + i * step
            body += rect(x, 401 - h, step - 8, h, INK, 7, 1 if y == best else 0.4)
            body += title(
                x + (step - 8) / 2, 449, str(y), 32, limit=step - 9, align="middle", native=True
            )
    return card(450, 501, bg, body, alt)


def languages(s, alt):
    common = sorted(s["languages"].items(), key=lambda p: (-p[1], p[0]))
    total = sum(n for _, n in common)
    body = title(37, 73, f"Primary languages of {total} repos", 42, MILK, native=True)
    body += dot(875, -22, 158, PINK) + spark(760, 142, 52)
    body += title(32, 187, common[0][0], 107, MILK, 506)
    body += title(565, 187, f"{common[0][1] / total:.0%}", 65, LIME, 135)
    x = 41
    for color, (_, n) in zip(
        [LIME, PINK, MINT, MILK], common[:3] + [("Other", sum(n for _, n in common[3:]))]
    ):
        w = 818 * n / total
        body += rect(x, 229, w, 30, color)
        x += w
    for i, (name, n) in enumerate(common[1:3]):
        x = 42 + i * 426
        body += dot(x + 10, 315, 10, [PINK, MINT][i])
        body += title(x + 40, 328, f"{name} {n / total:.0%}", 43, MILK, 363, native=True)
    return card(900, 376, BLUE, body, alt)


def timeline(name, entries, accent, alt):
    body = title(32, 78, name, 52, MILK, 318)
    body += arrow(387, 61, accent, 1.75)
    for i, (org, period, role, *_) in enumerate(entries):
        y = 169 + i * 175
        body += path(f"M32 {y - 50}h375", stroke="#49484e", width=3)
        body += title(34, y, org, 41, accent, 375, native=True)
        body += title(34, y + 49, role.replace("Developer", "Dev"), 34, MILK, 380, native=True)
        body += title(34, y + 94, period, 33, SOFT, native=True)
    return card(450, 671, PANEL, body, alt)


def stack(rows, alt):
    body = title(40, 83, "Tech stack", 58, MILK)
    for i, (_, *skills) in enumerate(rows):
        body += title(
            40, 171 + i * 73, "   /   ".join(skills), 45, [LIME, MINT, PINK][i], 815, native=True
        )
    return card(900, 371, PANEL, body, alt)
