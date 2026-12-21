"""Static sections of the profile."""

from svg import (
    INK,
    LIME,
    MILK,
    MINT,
    PANEL,
    PINK,
    SOFT,
    arrow,
    card,
    dot,
    flower,
    group,
    label,
    path,
    rect,
    rings,
    spark,
    star,
    text,
    title,
)


def timeline(name, entries, accent):
    alt = (
        name
        + ". "
        + " ".join(f"{org} ({period}), {role}. {a} {b}" for org, period, role, a, b in entries)
    )
    body = title(33, 63, name, 37, MILK)
    body += dot(394, 48, 20, accent) + arrow(394, 48, INK)
    body += path("M35 87H412", stroke="#454448")
    body += path("M41 119V443", stroke=accent, width=2, opacity=0.55)
    for i, (org, period, role, a, b) in enumerate(entries):
        y = 122 + i * 161
        body += dot(41, y - 3, 6, accent)
        body += label(62, y + 2, period, accent, 14)
        body += title(61, y + 39, org, 30, MILK, 347, native=True)
        body += text(62, y + 68, role, 19, MILK, 700)
        body += text(62, y + 96, a, 18, SOFT)
        body += text(62, y + 119, b, 18, SOFT)
    return card(450, 604, PANEL, body, alt), alt


def stack(rows):
    alt = "Tech stack. " + ". ".join(", ".join(row) for row in rows) + "."
    body = spark(45, 49, 22, LIME) + title(80, 61, "Tech stack", 36, MILK)
    for row, (category, *skills) in enumerate(rows):
        y = 90 + row * 60
        body += label(36, y + 32, category, SOFT, 15)
        for i, name in enumerate(skills):
            x = 183 + i * 172
            body += rect(x, y, 164, 50, "#2a292e", 14)
            body += title(
                x + 82, y + 33, name, 22, [LIME, MINT, PINK][row], 149, align="middle", native=True
            )
    return card(900, 290, PANEL, body, alt), alt


def footer():
    alt = "Get in touch with Yudhi Adinata."
    body = rings(789, 215, 40, 18, 12, LIME, 0.23)
    body += flower(833, 172, 102) + group("rotate(10 704 80)", star(641, 18, 126))
    body += title(33, 87, "Get in touch", 74, LIME)
    body += text(38, 136, "Gede Yudhi Adinata Putra Kurniawan", 24, MILK, 600)
    return card(900, 177, INK, body, alt), alt


def contact(name, color):
    body = title(22, 61, name, 34, INK, 143) + arrow(185, 49, INK, 1.15)
    return card(225, 96, color, body, name, radius=23), name
