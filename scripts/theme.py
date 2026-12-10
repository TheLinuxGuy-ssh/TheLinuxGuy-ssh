"""Shared "Graphite & Green" theme for every SVG on the profile."""
from html import escape

BG = "#0D1017"
PANEL = "#161B24"
BORDER = "#2A313D"
TEXT = "#E8E3D8"
MUTED = "#8B93A1"
ACCENT = "#5FBF87"
STEEL = "#7391B0"
SAND = "#C2AD82"

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Ubuntu, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'JetBrains Mono', Menlo, Consolas, monospace"

CSS = f"""
text {{ font-family: {SANS}; fill: {TEXT}; }}
.mono {{ font-family: {MONO}; }}
.trace {{ animation: trace 40s linear infinite; }}
@keyframes trace {{ to {{ stroke-dashoffset: -1000; }} }}
.pulse {{ animation: pulse 2.4s ease-in-out infinite; }}
@keyframes pulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: .3; }} }}
.blink {{ animation: blink 1.1s steps(1) infinite; }}
@keyframes blink {{ 50% {{ opacity: 0; }} }}
@media (prefers-reduced-motion: reduce) {{
  * {{ animation: none !important; }}
}}
"""


def text(x, y, s, size=13, fill=TEXT, mono=False, weight=400, anchor="start", extra=""):
    cls = ' class="mono"' if mono else ""
    return (f'<text x="{x}" y="{y}"{cls} font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" style="fill:{fill}" {extra}>{escape(s)}</text>')


def svg(w, h, body, label, css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">'
            f"<style>{CSS}{css}</style>{body}</svg>\n")


def frame(w, h, delay=0, accent=ACCENT, fill=PANEL, rx=12):
    """Window background with a very faint glint that drifts around the border."""
    geo = f'x="1" y="1" width="{w - 2}" height="{h - 2}" rx="{rx}"'
    return (f'<rect {geo} fill="{fill}" stroke="{BORDER}" stroke-width="1"/>'
            f'<rect {geo} fill="none" stroke="{accent}" stroke-width="1" stroke-opacity=".22" pathLength="1000" '
            f'stroke-dasharray="130 870" stroke-linecap="round" class="trace" '
            f'style="animation-delay:-{delay}s"/>')


def window(w, h, title, delay=0, right="", accent=ACCENT):
    out = frame(w, h, delay, accent)
    out += f'<rect x="16" y="13" width="7" height="7" rx="1.5" fill="{accent}"/>'
    out += text(31, 21, title, 11.5, MUTED, mono=True)
    if right:
        out += text(w - 16, 21, right, 11, accent, mono=True, anchor="end")
    out += f'<line x1="1" y1="33" x2="{w - 1}" y2="33" stroke="{BORDER}"/>'
    return out


def pills(x, y, labels):
    out = ""
    for label in labels:
        width = round(len(label) * 6.6) + 18
        out += (f'<rect x="{x}" y="{y}" width="{width}" height="21" rx="10.5" fill="{BG}" '
                f'stroke="{BORDER}"/>')
        out += text(x + width / 2, y + 14.5, label, 10.5, MUTED, mono=True, anchor="middle")
        x += width + 7
    return out
