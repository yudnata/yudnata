"""Small SVG helpers. Outline display type so cards work as standalone images."""

from html import escape
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

BASE = Path(__file__).parent
INK, PANEL, MILK, SOFT = "#111112", "#1b1b1e", "#f8f6ec", "#ceccd1"
LIME, PINK, ORANGE, BLUE, MINT = "#d0fa60", "#ff779c", "#ff6f42", "#4a10ef", "#45e1c2"
FONT = TTFont(BASE / "fonts/BricolageGrotesque.ttf")
GLYPHS = FONT.getGlyphSet()
CMAP = FONT.getBestCmap()
EM = FONT["head"].unitsPerEm


def title(x, y, value, size, color=INK, limit=None, tracking=-0.002, align="start", *, native=False):
    shapes = [GLYPHS[CMAP.get(ord(c), "question")] for c in str(value)]
    advance = sum(shape.width for shape in shapes) + tracking * EM * (len(shapes) - 1)
    scale = min(size / EM, limit / max(advance, 1)) if limit else size / EM
    width = advance * scale
    if align == "middle":
        x -= width / 2
    elif align == "end":
        x -= width
    # Native text keeps labels and supporting copy compact on small screens.
    if native:
        return (
            f'<text x="{x:g}" y="{y:g}" font-family="Arial,Helvetica,sans-serif" '
            f'font-weight="700" font-size="{scale * EM * 0.94:.2f}" fill="{color}" '
            f'textLength="{width:.2f}" lengthAdjust="spacingAndGlyphs">{escape(str(value))}</text>'
        )
    # Combine all glyphs in a display heading into one path.
    pen = SVGPathPen(GLYPHS)
    offset = 0.0
    for shape in shapes:
        shape.draw(TransformPen(pen, (1, 0, 0, 1, round(offset), 0)))
        offset += shape.width + tracking * EM
    return (
        f'<path transform="translate({x:.2f} {y}) scale({scale:.6f} {-scale:.6f})" '
        f'fill="{color}" aria-label="{escape(str(value))}" d="{pen.getCommands()}"/>'
    )


def text(x, y, value, size=18, color=INK, weight=500, align="start", mono=False, spacing=0):
    family = "ui-monospace,Consolas,monospace" if mono else "Arial,Helvetica,sans-serif"
    return (
        f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
        f'font-weight="{weight}" text-anchor="{align}" letter-spacing="{spacing}" '
        f'fill="{color}">{escape(str(value))}</text>'
    )


def label(x, y, value, color=INK, size=14, align="start"):
    return text(x, y, value.upper(), size, color, 700, align, True, 0.7)


def rect(x, y, w, h, fill, r=0, opacity=1):
    return (
        f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" '
        f'fill="{fill}" opacity="{opacity:g}"/>'
    )


def dot(x, y, r, fill, opacity=1):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{fill}" opacity="{opacity:g}"/>'


def path(d, fill="none", stroke="none", width=1, opacity=1):
    return (
        f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" '
        f'stroke-linecap="round" stroke-linejoin="round" opacity="{opacity:g}"/>'
    )


def group(transform, body):
    return f'<g transform="{transform}">{body}</g>'


def gradient(key, a, b, x=1, y=1):
    return (
        f'<linearGradient id="{key}" x2="{x}" y2="{y}"><stop stop-color="{a}"/>'
        f'<stop offset="1" stop-color="{b}"/></linearGradient>'
    )


def rings(x, y, r, step, count, color, opacity=0.28):
    return "".join(
        f'<circle cx="{x}" cy="{y}" r="{r + i * step}" fill="none" '
        f'stroke="{color}" opacity="{opacity}"/>'
        for i in range(count)
    )


def spark(x, y, r, color=MILK):
    shape = "M0-24Q2-2 21 0Q2 2 0 24Q-2 2-21 0Q-2-2 0-24"
    return group(f"translate({x} {y}) scale({r / 24:.4f})", path(shape, color))


def arrow(x, y, color=MILK, scale=1):
    return group(
        f"translate({x} {y}) scale({scale})", path("M-7 7 7-7M-6-7H7V6", stroke=color, width=2.8)
    )


def star(x, y, size):
    asset = (BASE / "star.svg").read_text(encoding="utf-8")
    return group(
        f"translate({x} {y}) scale({size / 64})", asset[asset.index("<g") : asset.index("</svg>")]
    )


def flower(x, y, size, color=PINK):
    petal = path("M0 3 C-16 -4 -32 -37 -21 -55 C-12 -70 16 -65 24 -48 C33 -28 14 -7 0 3Z", color)
    petals = "".join(group(f"rotate({a})", petal) for a in range(0, 360, 72))
    return group(f"translate({x} {y}) scale({size / 64}) rotate(15)", petals + dot(0, 0, 13, INK))


def card(w, h, background, body, alt, defs="", radius=29):
    frame = rect(7, 7, w - 14, h - 14, "white", radius)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<title>{escape(alt)}</title>
<defs><clipPath id="frame">{frame}</clipPath>{defs}</defs>
<g clip-path="url(#frame)">
{rect(0, 0, w, h, background)}
{body}
</g>
</svg>
"""


def heatmap(values, top, step, height):
    """One path per shade instead of a separate element for each day."""
    peak = max(max(values), 1)
    shades = [[] for _ in range(9)]
    for i, count in enumerate(values):
        level = 0 if not count else 1 + round(7 * (count / peak) ** 0.5)
        x, y = 35 + round((i // 7) * 14.72), top + i % 7 * step
        shades[level].append(f"M{x} {y}h12v{height}h-12Z")
    return "".join(
        f'<path opacity="{(0.1 if i == 0 else 0.2 + i / 10):.1f}" fill="{INK}" d="{"".join(cells)}"/>'
        for i, cells in enumerate(shades)
        if cells
    )


def pair(left, right, height, alt):
    """The two contribution charts share one link, so deliver them as one image."""

    def inner(svg, side):
        body = svg[svg.index("<defs>") : svg.index("</svg>")]
        return body.replace('id="frame"', f'id="{side}"').replace("url(#frame)", f"url(#{side})")

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{height}" '
        f'viewBox="0 0 900 {height}" role="img"><title>{escape(alt)}</title>'
        + inner(left, "totals")
        + group("translate(450)", inner(right, "streak"))
        + "</svg>\n"
    )
