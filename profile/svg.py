"""Small SVG helpers. Outline display type so cards work as standalone images."""

from functools import cache
from html import escape
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

BASE = Path(__file__).parent
INK, PANEL, MILK, SOFT = "#111112", "#1b1b1e", "#f8f6ec", "#ceccd1"
LIME, PINK, ORANGE, BLUE, MINT = "#d0fa60", "#ff779c", "#ff6f42", "#4a10ef", "#45e1c2"
FONT = TTFont(BASE / "fonts/BricolageGrotesque.ttf")
GLYPHS = FONT.getGlyphSet()
CMAP = FONT.getBestCmap()
EM = FONT["head"].unitsPerEm


@cache
def glyph(char):
    shape = GLYPHS[CMAP.get(ord(char), "question")]
    pen = SVGPathPen(GLYPHS)
    shape.draw(pen)
    return pen.getCommands(), shape.width


def title(x, y, value, size, color=INK, limit=None, tracking=-0.002, align="start"):
    paths, advance = [], 0.0
    for char in str(value):
        path, width = glyph(char)
        if path:
            paths.append(f'<path transform="translate({round(advance)})" d="{path}"/>')
        advance += width + tracking * EM
    width = max(1, advance - tracking * EM)
    scale = min(size / EM, limit / width) if limit else size / EM
    if align == "middle":
        x -= scale * width / 2
    if align == "end":
        x -= scale * width
    return (
        f'<g transform="translate({x:.2f} {y}) scale({scale:.6f} {-scale:.6f})" '
        f'fill="{color}" aria-label="{escape(str(value))}">{"".join(paths)}</g>'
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


def animate(body, kind="rise", delay=0):
    return f'<g class="{kind}" style="animation-delay:{delay}ms">{body}</g>'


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


CSS = """
@media (prefers-reduced-motion: no-preference) {
  .rise,.pop,.sweep,.trace {transform-box:fill-box;transform-origin:center bottom;
    animation:rise .85s cubic-bezier(.18,.8,.18,1) backwards}
  .pop {transform-origin:center;animation-name:pop;animation-duration:1.25s}
  .sweep {transform-origin:left;animation-name:sweep}
  .trace {stroke-dasharray:1;animation-name:trace;animation-duration:1.25s}
}
@keyframes rise {from {transform:scaleY(.06)}}
@keyframes pop {from {transform:scale(.4) rotate(-25deg)}}
@keyframes sweep {from {transform:scaleX(.04)}}
@keyframes trace {from {stroke-dashoffset:1} to {stroke-dashoffset:0}}
"""


def card(w, h, background, body, alt, defs="", radius=29):
    frame = rect(7, 7, w - 14, h - 14, "white", radius)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<title>{escape(alt)}</title>
<defs><clipPath id="frame">{frame}</clipPath>{defs}</defs>
<style>{CSS}</style>
<g clip-path="url(#frame)">
{rect(0, 0, w, h, background)}
{body}
</g>
</svg>
"""
