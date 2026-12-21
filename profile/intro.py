"""The banner borrows the smiling star from yudnata.tech."""

from svg import (
    INK,
    LIME,
    MILK,
    SOFT,
    animate,
    arrow,
    card,
    dot,
    flower,
    gradient,
    label,
    path,
    rect,
    rings,
    spark,
    star,
    text,
    title,
)


def landscape():
    sky = rings(719, 197, 155, 18, 7, "#b594ff", 0.32)
    sky += dot(719, 201, 121, "url(#sun)")
    sky += path(
        "M340 440Q525 365 588 293L632 261 681 235 721 191 754 198 783 227 "
        "823 246Q860 268 917 273V470H340Z",
        "url(#peak)",
    )
    sky += path("M721 191 700 239 651 286 662 259 614 293 681 235Z", "#a388ff")
    sky += path("M738 195 756 233 798 262 773 238 784 245 754 198Z", "#9061ff")
    sky += path("M419 453Q607 319 710 313T920 234V465H419Z", "#3210ba")
    for i in range(12):
        y = 10 * i
        sky += path(
            f"M475 {418 + y}Q590 {331 + y} 709 {325 + y}T928 {227 + y}",
            stroke="#9279ff",
            width=1.5,
            opacity=0.7,
        )
    sky += path("M532 448Q660 383 750 347T930 335V460H532Z", "#181328")
    sky += animate(flower(827, 358, 116), "pop", 100)
    sky += spark(827, 358, 40) + spark(521, 136, 25) + spark(546, 113, 9, LIME)
    sky += spark(842, 146, 22, MILK) + spark(652, 380, 15, LIME)
    return sky


def hero(alt, compact=False):
    defs = (
        gradient("sun", "#e4ff83", "#bef44a", 0, 1)
        + gradient("peak", "#7541ff", "#4012dd", 0, 1)
        + '<radialGradient id="sky" cx=".8" cy=".56" r=".48">'
        '<stop stop-color="#4616ae"/><stop offset="1" stop-color="#121214"/>'
        "</radialGradient>"
    )
    body = landscape()
    body += star(40, 28, 36) + label(85, 52, "@yudnata", LIME, 17)
    body += rect(683, 32, 180, 38, LIME, 19)
    body += text(702, 57, "yudnata.tech", 19, INK, 700) + arrow(840, 51, INK, 0.86)
    body += title(42, 158, "Yudhi", 121, MILK, tracking=-0.01)
    body += title(42, 253, "Adinata", 124, LIME, tracking=-0.01)
    if compact:
        body += title(45, 321, "Full-Stack & Mobile", 49, MILK)
        body += title(45, 377, "Developer in Bali", 49, MILK)
        return card(900, 430, "url(#sky)", body, alt, defs)
    body += title(46, 301, "Full-Stack & Mobile Developer", 34, MILK, 491, -0.004)
    body += text(48, 339, "I build web and mobile apps at Viskal and PLEY.", 20, SOFT)
    body += path("M48 364h394", stroke="#4b4951")
    body += label(48, 395, "Denpasar, Bali", MILK, 15)
    body += dot(201, 390, 3, LIME) + label(220, 395, "Udayana University", MILK, 15)
    return card(900, 430, "url(#sky)", body, alt, defs)
