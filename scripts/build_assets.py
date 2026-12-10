#!/usr/bin/env python3
"""Builds the artwork in assets/. Edit the text here, then run:

    python3 scripts/build_assets.py
"""
import base64
from pathlib import Path

from theme import (BG, BORDER, ACCENT, MUTED, PANEL, SAND, STEEL, TEXT,
                   frame, pills, svg, text, window)

OUT = Path(__file__).resolve().parent.parent / "assets"

# Typing stats, from monkeytype.com/profile/TheLinuxGuy-ssh
WPM, ACCURACY, PERCENTILE = "111", "92%", "12.54%"


def save(name, content):
    (OUT / name).write_text(content)
    print("wrote", name)


# ---------------------------------------------------------------- header
def header():
    w, h = 880, 330
    b = frame(w, 38, delay=4, rx=10)

    # top bar: workspaces, host, status
    x = 18
    for i in range(4):
        if i == 0:
            b += f'<rect x="{x}" y="15" width="22" height="9" rx="4.5" fill="{ACCENT}"/>'
            x += 31
        else:
            b += f'<circle cx="{x + 4.5}" cy="19.5" r="4" fill="none" stroke="{MUTED}"/>'
            x += 18
    b += text(x + 10, 23.5, "Arch · Hyprland", 11.5, MUTED, mono=True)
    b += text(440, 23.5, "thelinuxguy@arch", 12, TEXT, mono=True, anchor="middle")
    b += text(w - 18, 23.5, f"{WPM} wpm  ·  zsh  ·  nvim", 11.5, MUTED, mono=True, anchor="end")

    # hero window
    b += '<g transform="translate(0,46)">'
    b += frame(w, 284, delay=0)

    # faint grid
    for gx in range(40, w, 40):
        b += f'<line x1="{gx}" y1="2" x2="{gx}" y2="282" stroke="{BORDER}" stroke-opacity=".28"/>'
    for gy in range(40, 284, 40):
        b += f'<line x1="2" y1="{gy}" x2="{w - 2}" y2="{gy}" stroke="{BORDER}" stroke-opacity=".28"/>'

    b += text(44, 56, "$ whoami", 13, ACCENT, mono=True)
    b += text(41, 112, "Rohan Sharma", 50, TEXT, weight=700, extra='letter-spacing="-1"')
    b += f'<rect x="44" y="128" width="64" height="3" rx="1.5" fill="{ACCENT}"/>'
    b += text(44, 163, "Full stack developer  ·  TheLinuxGuy", 18, TEXT, weight=500)
    b += text(44, 191, "Building client websites since 2021,", 14, MUTED)
    b += text(44, 211, "for 20+ businesses in India and overseas.", 14, MUTED)

    b += f'<rect x="44" y="232" width="214" height="30" rx="15" fill="{BG}" stroke="{ACCENT}" stroke-opacity=".55"/>'
    b += f'<circle cx="63" cy="247" r="4.5" fill="{ACCENT}" class="pulse"/>'
    b += text(77, 251.5, "Taking on new projects", 12.5, TEXT, weight=600)

    # network map with packets moving between the nodes
    nodes = {
        "edge": (545, 142), "nginx": (645, 75), "app": (668, 192),
        "postgres": (785, 130), "ca": (780, 238), "backup": (798, 48),
    }
    links = [("edge", "nginx"), ("edge", "app"), ("nginx", "app"), ("nginx", "backup"),
             ("app", "postgres"), ("app", "ca"), ("postgres", "backup")]
    for a, c in links:
        (x1, y1), (x2, y2) = nodes[a], nodes[c]
        b += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{STEEL}" stroke-opacity=".45"/>'
    for i, (a, c) in enumerate([("edge", "nginx"), ("nginx", "app"), ("app", "postgres"),
                                ("ca", "app"), ("postgres", "backup"), ("edge", "app")]):
        (x1, y1), (x2, y2) = nodes[a], nodes[c]
        b += (f'<circle r="3" fill="{ACCENT}"><animateMotion dur="{2.6 + i * .45}s" '
              f'repeatCount="indefinite" path="M{x1},{y1} L{x2},{y2}"/></circle>')
    for name, (x, y) in nodes.items():
        b += f'<circle cx="{x}" cy="{y}" r="11" fill="{BG}" stroke="{STEEL}" stroke-width="1.5"/>'
        b += f'<circle cx="{x}" cy="{y}" r="3.5" fill="{TEXT}"/>'
        b += text(x, y + 27, name, 10.5, MUTED, mono=True, anchor="middle")
    b += "</g>"

    save("header.svg", svg(w, h, b, "Rohan Sharma, full stack developer, TheLinuxGuy. "
                                    "Building client websites since 2021, for 20+ businesses in India "
                                    "and overseas. Taking on new projects."))


# ---------------------------------------------------------------- buttons
def button(name, label, width, primary=False):
    fill = ACCENT if primary else PANEL
    colour = BG if primary else TEXT
    b = f'<rect x="1" y="1" width="{width - 2}" height="36" rx="8" fill="{fill}" stroke="{ACCENT if primary else BORDER}"/>'
    b += text(width / 2, 24, label, 13.5, colour, weight=600, anchor="middle")
    save(f"btn-{name}.svg", svg(width, 38, b, label))


# ---------------------------------------------------------------- terminal
def terminal():
    w, h = 436, 282
    b = window(w, h, "kitty — fastfetch", delay=2)
    b += text(18, 57, "❯", 12, ACCENT, mono=True)
    b += text(34, 57, "fastfetch", 12, TEXT, mono=True)
    rows = [
        ("os", "Arch · Windows & macOS in VMs"),
        ("wm", "Hyprland · GNOME"),
        ("shell", "zsh"),
        ("editor", "Neovim · VSCodium"),
        ("lang", "TypeScript · JavaScript · Bash"),
        ("fw", "Next.js · React Native · Three.js"),
        ("infra", "Nginx · Docker · Postgres · Supabase"),
        ("focus", "SkillHiive · freelance · privacy"),
        ("music", "Soundtracks · Phonk · Soul"),
    ]
    y = 81
    for i, (key, value) in enumerate(rows):
        b += f'<g class="line" style="animation-delay:{.5 + i * .16:.2f}s">'
        b += text(18, y, key, 11.5, ACCENT, mono=True, weight=700)
        b += text(82, y, value, 11.5, TEXT, mono=True)
        b += "</g>"
        y += 18.5
    for i, colour in enumerate([BG, BORDER, MUTED, STEEL, SAND, ACCENT, TEXT]):
        b += f'<rect x="{82 + i * 22}" y="{y - 7}" width="22" height="11" fill="{colour}"/>'
    b += text(18, 270, "❯", 12, ACCENT, mono=True)
    b += f'<rect x="34" y="260" width="7" height="13" fill="{TEXT}" class="blink"/>'
    css = ".line { animation: appear .35s ease both; } @keyframes appear { from { opacity: 0; } }"
    label = "Terminal: " + "; ".join(f"{k}: {v}" for k, v in rows)
    save("terminal.svg", svg(w, h, b, label, css))


# ---------------------------------------------------------------- section label
def section(name, label):
    b = text(2, 23, label, 14, ACCENT, mono=True, weight=700)
    start = len(label) * 8.6 + 18
    b += f'<line x1="{start}" y1="18.5" x2="878" y2="18.5" stroke="{ACCENT}" stroke-opacity=".35"/>'
    b += f'<circle cx="876" cy="18.5" r="3" fill="{ACCENT}"/>'
    save(f"label-{name}.svg", svg(880, 34, b, label))


# ---------------------------------------------------------------- project cards
def screenshot(name, x, y, width, height):
    """Embeds assets/shots/<name>.jpg (16:10) with rounded corners."""
    data = base64.b64encode((OUT / "shots" / f"{name}.jpg").read_bytes()).decode()
    geo = f'x="{x}" y="{y}" width="{width}" height="{height}"'
    return (f'<clipPath id="shot"><rect {geo} rx="8"/></clipPath>'
            f'<image {geo} href="data:image/jpeg;base64,{data}" clip-path="url(#shot)" '
            f'preserveAspectRatio="xMidYMid slice"/>'
            f'<rect {geo} rx="8" fill="none" stroke="{BORDER}"/>')


def skillhiive():
    w, h = 880, 302
    b = window(w, h, "~/work/skillhiive", delay=6, right="flagship · building now")
    b += text(30, 94, "SkillHiive", 32, TEXT, weight=700)
    b += text(30, 128, "A community platform that values", 16, TEXT)
    b += text(30, 150, "presence over performance.", 16, TEXT)
    b += text(30, 183, "A feed with no ranking algorithm, work rooms", 13.5, MUTED)
    b += text(30, 203, "with live video, and a backend that is", 13.5, MUTED)
    b += text(30, 223, "self-hosted end to end. Web and mobile.", 13.5, MUTED)
    b += pills(30, 252, ["TypeScript", "React Native", "Expo", "LiveKit", "Supabase"])
    b += screenshot("skillhiive", 468, 45, 400, 245)
    save("card-skillhiive.svg", svg(w, h, b, "SkillHiive: a community platform that values presence over "
                                             "performance, with live work rooms, self-hosted."))


def project(name, shot, path, tag, title, lines, tags, delay):
    w, h = 436, 432
    b = window(w, h, path, delay=delay, right=tag)
    b += screenshot(shot, 12, 45, 412, 257)
    b += text(18, 332, title, 20, TEXT, weight=700)
    b += text(18, 357, lines[0], 12.8, MUTED)
    b += text(18, 376, lines[1], 12.8, MUTED)
    b += pills(18, 395, tags)
    save(f"card-{name}.svg", svg(w, h, b, f"{title}: {' '.join(lines)}"))


def projects():
    project("starwalk", "starwalk", "~/work/starwalk-ca", "v1.2.0", "StarWalk CA",
            ["Certificates for internal Linux servers that renew",
             "themselves, over the SSH you already have."],
            ["Shell", "X.509", "mTLS", "auto-rollback"], delay=1)
    project("valence", "valence", "~/oss/valence", "contributor", "Valence",
            ["Self-hosted streaming for your own library. I built",
             "server-branded splash screens and player UI."],
            ["TypeScript", "open source", "4 PRs merged"], delay=3)
    project("mom", "mom", "~/work/mom.exe", "live demo", "Mom.exe",
            ["Your mom, but as an executable. Plans your day around",
             "classes, meals, deadlines and sleep."],
            ["SvelteKit", "TypeScript", "NVIDIA NIM"], delay=5)
    project("hypraesthetic", "hypraesthetic", "~/rice/hypraesthetic", "one command", "HyprAesthetic",
            ["Re-skin your whole Hyprland desktop at once: an",
             "installer, theme packs and a control center."],
            ["Python", "Hyprland", "MIT"], delay=7)


def mini(name, title, subtitle, delay):
    w, h = 214, 70
    b = frame(w, h, delay=delay, rx=10)
    b += text(16, 31, title, 15, TEXT, weight=700)
    b += text(16, 51, subtitle, 11, MUTED)
    b += text(w - 14, 30, "↗", 13, ACCENT, anchor="end")
    save(f"mini-{name}.svg", svg(w, h, b, f"{title}: {subtitle}"))


# ---------------------------------------------------------------- typing
def typing():
    w, h = 880, 96
    b = frame(w, h, delay=8)
    for x, value, label in [(30, WPM, "wpm best"), (142, ACCURACY, "accuracy"), (250, PERCENTILE, "top worldwide")]:
        b += text(x, 50, value, 26, ACCENT, weight=700)
        b += text(x, 72, label, 11, MUTED, mono=True)
    b += f'<line x1="385" y1="20" x2="385" y2="76" stroke="{BORDER}"/>'
    phrase = "the quick brown fox runs arch, by the way"
    width = len(phrase) * 9
    b += text(412, 53, phrase, 15, BORDER, mono=True, extra=f'textLength="{width}"')
    b += f'<clipPath id="typed"><rect x="412" y="30" height="34" width="{width}" class="grow"/></clipPath>'
    b += f'<g clip-path="url(#typed)">{text(412, 53, phrase, 15, TEXT, mono=True, extra=f"textLength={chr(34)}{width}{chr(34)}")}</g>'
    b += f'<rect x="412" y="38" width="2" height="19" fill="{ACCENT}" class="caret"/>'
    b += text(412, 76, "monkeytype · time 60s ↗", 10.5, MUTED, mono=True)
    n = len(phrase)
    css = (f".grow {{ animation: grow 7s steps({n}) infinite; }} "
           f"@keyframes grow {{ 0% {{ width: 0; }} 70%, 100% {{ width: {width}px; }} }} "
           f".caret {{ animation: caret 7s steps({n}) infinite; transform: translateX({width}px); }} "
           f"@keyframes caret {{ 0% {{ transform: translateX(0); }} 70%, 100% {{ transform: translateX({width}px); }} }}")
    save("card-typing.svg", svg(w, h, b, f"Typing: {WPM} words per minute, {ACCURACY} accuracy, "
                                         f"top {PERCENTILE} on Monkeytype.", css))


def footer():
    b = text(440, 22, "self-hosted infra  ·  privacy first  ·  arch btw", 12, MUTED, mono=True, anchor="middle")
    b += f'<line x1="2" y1="18" x2="238" y2="18" stroke="{ACCENT}" stroke-opacity=".35"/>'
    b += f'<line x1="642" y1="18" x2="878" y2="18" stroke="{ACCENT}" stroke-opacity=".35"/>'
    save("footer.svg", svg(880, 36, b, "Self-hosted infra, privacy first, Arch by the way"))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    header()
    button("call", "Book a call", 140, primary=True)
    button("site", "linuxguy.tech", 140)
    button("linkedin", "LinkedIn", 108)
    button("instagram", "Instagram", 114)
    terminal()
    section("work", "~/selected-work")
    section("more", "~/also-built")
    section("activity", "~/activity")
    skillhiive()
    projects()
    mini("duskmeter", "Duskmeter", "light pollution, corrected", 0)
    mini("darwinx", "DarwinX", "macOS in your browser", 2)
    mini("portfolio", "Portfolio", "SvelteKit, built for speed", 4)
    mini("startpage", "Start Page", "your browser's new tab", 6)
    typing()
    footer()
