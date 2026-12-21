"""Static sections of the profile."""

from svg import (
    BLUE,
    INK,
    LIME,
    MILK,
    MINT,
    PANEL,
    PINK,
    SOFT,
    animate,
    arrow,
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
    star,
    text,
    title,
)


def research():
    alt = (
        "I co-authored an IEEE ICoDSA 2026 paper on Smart Campus Assistant. "
        "It combines keyword and semantic search to answer questions about university guidelines."
    )
    body = rings(782, 110, 58, 18, 8, INK, 0.2)
    body += label(38, 50, "Research  /  IEEE ICoDSA 2026  /  Co-author", size=15)
    body += title(36, 114, "Smart Campus Assistant", 54, INK, 613)
    body += text(39, 155, "We combined keyword and semantic search to help students", 21)
    body += text(39, 184, "find answers in university guidelines.", 21)
    body += rect(38, 208, 197, 39, INK, 20)
    body += text(58, 234, "Read the paper", 18, MILK, 700) + arrow(211, 228, MINT, 0.86)
    book = path("M0 0Q25-15 68-7V95Q26 84 0 99Q-26 84-68 95V-7Q-25-15 0 0", INK)
    book += path(
        "M0 13V84M-53 16Q-37 14-15 21M-53 32Q-37 30-15 37M-53 48Q-37 46-15 53", stroke=MINT, width=4
    )
    book += spark(34, 37, 27, MINT)
    body += group("translate(755 89) rotate(10)", book)
    body += spark(687, 62, 25, INK) + spark(849, 184, 14, INK)
    return card(900, 279, "url(#aqua)", body, alt, gradient("aqua", "#41e6c6", "#35bec7")), alt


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
        body += title(61, y + 39, org, 30, MILK, 347)
        body += text(62, y + 68, role, 19, MILK, 700)
        body += text(62, y + 96, a, 18, SOFT)
        body += text(62, y + 119, b, 18, SOFT)
    return card(450, 604, PANEL, body, alt), alt


def section(title_text, caption):
    body = spark(45, 49, 22, LIME)
    body += title(80, 61, title_text, 36, MILK)
    body += label(854, 54, caption, SOFT, 15, "end")
    return card(900, 99, PANEL, body, title_text, radius=24), title_text


def art(key, bg, fg):
    """Miniature illustrations for the six linked projects."""

    def line(d, width=5):
        return path(d, stroke=fg, width=width)

    if key == "notes":
        icon = group("rotate(-10)", rect(-45, -38, 81, 85, fg, 12))
        front = rect(-33, -40, 76, 78, bg, 10)
        front += line("M-11-16H21M-11-3H12M-11 13L-3 20 18 6")
        icon += group(
            "rotate(11)",
            front + line("M-25-40H32Q43-40 43-29V28Q43 38 34 38H-23Q-33 38-33 26V-30Q-33-40-25-40Z"),
        )
    elif key == "chat":
        icon = path("M-47-19Q-47-40-23-40H22Q48-40 48-17V7Q48 29 25 29H-9L-35 46V26Q-47 24-47 8Z", fg)
        icon += spark(-5, -5, 27, bg) + spark(17, -17, 10, bg)
    elif key == "map":
        icon = line("M-22 13 -54 25V45L-23 35 15 46 54 34V11L29 17", 4)
        icon += path("M0 30Q-33-1-33-20A33 33 0 0 1 33-20Q33-1 0 30Z", fg) + dot(0, -20, 13, bg)
    elif key == "album":
        icon = group("rotate(-10)", rect(-55, -33, 101, 77, fg, 9))
        front = rect(-44, -35, 94, 67, bg, 7)
        front += line("M-36-35H42Q50-35 50-27V24Q50 32 42 32H-36Q-44 32-44 24V-27Q-44-35-36-35Z", 4)
        front += path("M-37 25L-15-3 0 11 18-12 43 25Z", fg) + dot(-21, -18, 7, fg)
        icon += group("rotate(9)", front)
    elif key == "earth":
        icon = line(
            "M0-45A45 45 0 1 0 0 45A45 45 0 1 0 0-45M0-45C-30-45-30 45 0 45C30 45 30-45 0-45M-45 0H45M-39-22H39M-39 22H39",
            4,
        )
        icon = group("rotate(-24)", icon)
    elif key == "food":
        icon = path("M-54-3H54Q51 30 16 38H-16Q-51 30-54-3", fg)
        icon += line(
            "M-17 41H17M-24-16C-36-28-11-28-23-41M0-16C-14-32 14-31 1-48M24-16C12-28 37-28 25-41"
        )
        icon += path("M-31 9Q-27 19-17 21", stroke=bg, width=4)
    else:
        raise ValueError(key)
    return group("translate(85 85)", icon)


def project(name, lines, stack, key, color):
    alt = f"{name}. {' '.join(lines)} {stack}."
    fg = MILK if color == BLUE else INK
    image = rect(18, 18, 264, 137, color, 20)
    image += rings(245, 145, 23, 14, 8, fg, 0.23)
    image += art(key, color, fg)
    image += dot(247, 51, 18, fg) + arrow(247, 51, color, 0.85)
    image += animate(spark(180, 104, 19, fg), "pop")
    image += spark(200, 88, 8, fg)
    body = '<clipPath id="art">' + rect(18, 18, 264, 137, "white", 20) + "</clipPath>"
    body += f'<g clip-path="url(#art)">{image}</g>'
    body += title(26, 196, name, 26, MILK, 248)
    body += text(27, 229, lines[0], 17.5, SOFT) + text(27, 253, lines[1], 17.5, SOFT)
    body += label(27, 297, stack, LIME if color == BLUE else color, 14)
    return card(300, 330, PANEL, body, alt), alt


def stack(rows):
    alt = "Tech stack. " + ". ".join(", ".join(row) for row in rows) + "."
    body = spark(45, 49, 22, LIME) + title(80, 61, "Tech stack", 36, MILK)
    for row, (category, *skills) in enumerate(rows):
        y = 90 + row * 60
        body += label(36, y + 32, category, SOFT, 15)
        for i, name in enumerate(skills):
            x = 183 + i * 172
            body += rect(x, y, 164, 50, "#2a292e", 14)
            body += title(x + 82, y + 33, name, 22, [LIME, MINT, PINK][row], 149, align="middle")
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
