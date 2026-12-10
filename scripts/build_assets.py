#!/usr/bin/env python3
"""Builds the artwork in assets/. Edit the text here, then run:

    python3 scripts/build_assets.py
"""
import math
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


# ---------------------------------------------------------------- SkillHiive
def skillhiive():
    w, h = 880, 244
    b = window(w, h, "~/work/skillhiive", delay=6, right="flagship · building now")
    b += text(30, 84, "SkillHiive", 32, TEXT, weight=700)
    b += text(30, 116, "A community platform that values presence over performance.", 15.5, TEXT)
    b += text(30, 146, "A feed with no ranking algorithm, work rooms with live video,", 13.5, MUTED)
    b += text(30, 166, "and a backend that is self-hosted end to end. Web and mobile.", 13.5, MUTED)
    b += pills(30, 195, ["TypeScript", "React Native", "Expo", "LiveKit", "Supabase"])

    # honeycomb: cells light up as people join a room
    r = 25
    dx, dy = math.sqrt(3) * r, 1.5 * r
    lit = {(0, 1): 0, (1, 2): .7, (1, 0): 1.4, (2, 1): 2.1, (3, 2): 2.8, (3, 0): 3.5, (4, 1): 4.2}
    for row in range(4):
        for col in range(5):
            cx = 595 + col * (dx + 3) + (row % 2) * (dx + 3) / 2
            cy = 73 + row * (dy + 3)
            pts = " ".join(
                f"{cx + r * math.sin(math.pi / 3 * k):.1f},{cy - r * math.cos(math.pi / 3 * k):.1f}"
                for k in range(6))
            b += f'<polygon points="{pts}" fill="{BG}" stroke="{BORDER}" stroke-width="1.5"/>'
            if (col, row) in lit:
                d = lit[(col, row)]
                b += f'<g class="join" style="animation-delay:-{d}s">'
                b += f'<polygon points="{pts}" fill="{ACCENT}" fill-opacity=".16" stroke="{ACCENT}" stroke-width="1.5"/>'
                b += f'<circle cx="{cx:.1f}" cy="{cy - 5:.1f}" r="5.5" fill="{ACCENT}"/>'
                b += (f'<path d="M{cx - 10:.1f},{cy + 12:.1f} a10,9 0 0 1 20,0 z" fill="{ACCENT}"/>')
                b += "</g>"
    css = (".join { animation: join 7s ease-in-out infinite both; } "
           "@keyframes join { 0% { opacity: 0; } 8%, 80% { opacity: 1; } 92%, 100% { opacity: 0; } }")
    save("card-skillhiive.svg", svg(w, h, b, "SkillHiive: a community platform that values presence over "
                                             "performance, with live work rooms, self-hosted.", css))


# ---------------------------------------------------------------- project cards
def project(name, path, tag, title, lines, tags, art, delay, css=""):
    w, h = 436, 292
    b = window(w, h, path, delay=delay, right=tag)
    b += f'<rect x="12" y="43" width="412" height="112" rx="8" fill="{BG}"/>'
    b += art
    b += text(18, 187, title, 20, TEXT, weight=700)
    b += text(18, 212, lines[0], 12.8, MUTED)
    b += text(18, 231, lines[1], 12.8, MUTED)
    b += pills(18, 253, tags)
    save(f"card-{name}.svg", svg(w, h, b, f"{title}: {' '.join(lines)}", css))


def starwalk_art():
    loop = 'dur="6s" repeatCount="indefinite"'
    b = f'<line x1="112" y1="99" x2="316" y2="99" stroke="{STEEL}" stroke-width="1.5" stroke-dasharray="4 5"/>'
    b += text(214, 134, "ssh · one allowed command", 10, MUTED, mono=True, anchor="middle")
    # control plane
    b += f'<rect x="44" y="75" width="68" height="48" rx="7" fill="{PANEL}" stroke="{ACCENT}"/>'
    b += text(78, 104, "ca", 15, ACCENT, mono=True, weight=700, anchor="middle")
    # server with an expiry ring that drains, then refills when the certificate lands
    b += f'<circle cx="354" cy="99" r="36" fill="none" stroke="{BORDER}" stroke-width="4"/>'
    b += (f'<circle cx="354" cy="99" r="36" fill="none" stroke="{SAND}" stroke-width="4" pathLength="100" '
          f'stroke-dasharray="100 100" transform="rotate(-90 354 99)" stroke-linecap="round">'
          f'<animate attributeName="stroke-dasharray" values="55 100;22 100;100 100;55 100" '
          f'keyTimes="0;0.5;0.62;1" {loop}/></circle>')
    for i in range(3):
        y = 82 + i * 12
        b += f'<rect x="336" y="{y}" width="36" height="9" rx="2" fill="{PANEL}" stroke="{STEEL}"/>'
        b += f'<circle cx="342" cy="{y + 4.5}" r="1.6" fill="{SAND}"/>'
    # the travelling certificate
    b += (f'<g><rect x="-13" y="-16" width="26" height="32" rx="3" fill="{TEXT}"/>'
          f'<path d="M-7,-8 H7 M-7,-2 H7 M-7,4 H1" stroke="{BG}" stroke-width="2"/>'
          f'<circle cx="6" cy="8" r="4.5" fill="{ACCENT}"/>'
          f'<animateTransform attributeName="transform" type="translate" '
          f'values="125 99;125 99;308 99;308 99" keyTimes="0;0.12;0.5;1" {loop}/>'
          f'<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;0.12;0.5;0.58;1" {loop}/></g>')
    return b


def valence_art():
    b = ""
    posters = ["#34465A", "#5A4A34", "#3F5245", "#4A3F55", "#553F3F", "#36505A"]
    for i, colour in enumerate(posters):
        x = 28 + i * 64
        b += f'<rect x="{x}" y="53" width="54" height="68" rx="5" fill="{colour}"/>'
        b += f'<circle cx="{x + 27}" cy="78" r="11" fill="{TEXT}" fill-opacity=".13"/>'
        b += f'<rect x="{x + 9}" y="102" width="36" height="4" rx="2" fill="{TEXT}" fill-opacity=".45"/>'
        b += f'<rect x="{x + 15}" y="110" width="24" height="3" rx="1.5" fill="{TEXT}" fill-opacity=".22"/>'
    b += (f'<rect x="27" y="52" width="56" height="70" rx="6" fill="none" stroke="{ACCENT}" stroke-width="2">'
          f'<animate attributeName="x" values="27;91;155;219;283;347;27" calcMode="discrete" '
          f'dur="9s" repeatCount="indefinite"/></rect>')
    # playing bars, then the progress bar
    for i, dur in enumerate([.9, .65, 1.1, .8]):
        x = 28 + i * 6
        b += (f'<rect x="{x}" y="133" width="3.5" height="12" fill="{ACCENT}">'
              f'<animate attributeName="height" values="4;13;6;11;4" dur="{dur}s" repeatCount="indefinite"/>'
              f'<animate attributeName="y" values="141;132;139;134;141" dur="{dur}s" repeatCount="indefinite"/></rect>')
    b += f'<rect x="62" y="137" width="346" height="4" rx="2" fill="{BORDER}"/>'
    b += (f'<rect x="62" y="137" width="120" height="4" rx="2" fill="{ACCENT}">'
          f'<animate attributeName="width" values="20;346" dur="18s" repeatCount="indefinite"/></rect>')
    b += (f'<circle cx="182" cy="139" r="5" fill="{TEXT}">'
          f'<animate attributeName="cx" values="82;408" dur="18s" repeatCount="indefinite"/></circle>')
    return b


def mom_art():
    b = text(28, 66, "today's plan", 10.5, MUTED, mono=True)
    blocks = [  # start x, width, label, colour
        (28, 44, "wake", STEEL), (76, 48, "eat", SAND), (128, 104, "classes", STEEL),
        (236, 42, "eat", SAND), (282, 70, "deadline", ACCENT), (356, 52, "sleep", "#5C5F8A"),
    ]
    for i, (x, width, label, colour) in enumerate(blocks):
        b += f'<g class="plan" style="animation-delay:{i * .55:.2f}s">'
        b += f'<rect x="{x}" y="80" width="{width}" height="34" rx="5" fill="{colour}" fill-opacity=".28" stroke="{colour}"/>'
        b += text(x + width / 2, 101, label, 10, TEXT, mono=True, anchor="middle")
        b += "</g>"
    for i, hour in enumerate(["07", "11", "15", "19", "23"]):
        b += text(28 + i * 95, 141, hour + ":00", 9.5, MUTED, mono=True,
                  anchor="start" if i == 0 else "end" if i == 4 else "middle")
    b += (f'<g><line x1="0" y1="73" x2="0" y2="121" stroke="{TEXT}" stroke-width="1.5"/>'
          f'<circle cy="73" r="3.5" fill="{TEXT}"/>'
          f'<animateTransform attributeName="transform" type="translate" values="28 0;408 0" '
          f'dur="12s" repeatCount="indefinite"/></g>')
    return b


def hypr_art():
    themes = [  # wallpaper, window, accent
        ("#0F1A2B", "#1B2B45", "#7391B0"), ("#1C1710", "#2E261A", "#C8A45C"),
        ("#101A15", "#1B2D23", "#8AA68C"), ("#1A1420", "#2B2036", "#A48BB8"),
    ]

    def cycle(index, attr="fill"):
        values = ";".join(t[index] for t in themes + themes[:1])
        return f'<animate attributeName="{attr}" values="{values}" dur="12s" repeatCount="indefinite"/>'

    wall, win, accent = themes[0]
    b = f'<rect x="100" y="51" width="236" height="96" rx="6" fill="{wall}" stroke="{BORDER}">{cycle(0)}</rect>'
    b += f'<rect x="108" y="57" width="220" height="9" rx="3" fill="{win}">{cycle(1)}</rect>'
    b += f'<rect x="112" y="59.5" width="14" height="4" rx="2" fill="{accent}">{cycle(2)}</rect>'
    for x, y, width, height in [(108, 71, 108, 69), (222, 71, 106, 32), (222, 108, 106, 32)]:
        b += f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="4" fill="{win}">{cycle(1)}</rect>'
        b += f'<rect x="{x + 8}" y="{y + 8}" width="{width * .5:.0f}" height="4" rx="2" fill="{accent}">{cycle(2)}</rect>'
        b += f'<rect x="{x + 8}" y="{y + 17}" width="{width * .7:.0f}" height="3" rx="1.5" fill="{TEXT}" fill-opacity=".25"/>'
    b += (f'<rect x="108" y="71" width="108" height="69" rx="4" fill="none" stroke="{accent}" stroke-width="1.5">'
          f'{cycle(2, "stroke")}</rect>')
    for i, theme in enumerate(themes):
        b += f'<circle cx="{368}" cy="{68 + i * 21}" r="6" fill="{theme[2]}"/>'
    b += (f'<circle cx="368" cy="68" r="10" fill="none" stroke="{TEXT}">'
          f'<animate attributeName="cy" values="68;89;110;131" calcMode="discrete" dur="12s" repeatCount="indefinite"/></circle>')
    return b


def projects():
    project("starwalk", "~/work/starwalk-ca", "v1.2.0", "StarWalk CA",
            ["Certificates for internal Linux servers that renew",
             "themselves, over the SSH you already have."],
            ["Shell", "X.509", "mTLS", "auto-rollback"], starwalk_art(), delay=1)
    project("valence", "~/oss/valence", "contributor", "Valence",
            ["Self-hosted streaming for your own library. I built",
             "server-branded splash screens and player UI."],
            ["TypeScript", "open source", "4 PRs merged"], valence_art(), delay=3)
    project("mom", "~/work/mom.exe", "live demo", "Mom.exe",
            ["Your mom, but as an executable. Plans your day around",
             "classes, meals, deadlines and sleep."],
            ["SvelteKit", "TypeScript", "NVIDIA NIM"], mom_art(), delay=5,
            css=".plan { animation: plan .5s ease both; } @keyframes plan { from { opacity: 0; transform: translateY(8px); } }")
    project("hypraesthetic", "~/rice/hypraesthetic", "one command", "HyprAesthetic",
            ["Re-skin your whole Hyprland desktop at once: an",
             "installer, theme packs and a control center."],
            ["Python", "Hyprland", "MIT"], hypr_art(), delay=7)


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
