#!/usr/bin/env python3
"""Builds profile/stats.svg and profile/top-langs.svg from the GitHub API.

Needs the GitHub CLI. Locally it uses your `gh` login, in Actions it uses GH_TOKEN.
If the API call fails, the script exits without touching the existing cards.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

from theme import BG, BORDER, ACCENT, MUTED, SAND, STEEL, TEXT, svg, text, window

OUT = Path(__file__).resolve().parent.parent / "profile"
LOGIN = os.environ.get("GITHUB_REPOSITORY_OWNER", "TheLinuxGuy-ssh")

QUERY = """
query($login: String!) {
  user(login: $login) {
    pullRequests(states: MERGED) { totalCount }
    contributionsCollection {
      totalCommitContributions
      contributionCalendar {
        totalContributions
        weeks { contributionDays { contributionCount } }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      nodes {
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name } }
        }
      }
    }
  }
}
"""


def fetch():
    result = subprocess.run(
        ["gh", "api", "graphql", "-f", f"query={QUERY}", "-f", f"login={LOGIN}"],
        capture_output=True, text=True)
    if result.returncode != 0:
        sys.exit(f"GitHub API call failed: {result.stderr.strip()}")
    return json.loads(result.stdout)["data"]["user"]


def stats_card(user):
    w, h = 436, 230
    contributions = user["contributionsCollection"]
    calendar = contributions["contributionCalendar"]
    b = window(w, h, "~/stats", delay=2, right="past 12 months")
    figures = [
        (22, calendar["totalContributions"], "contributions"),
        (162, contributions["totalCommitContributions"], "commits"),
        (286, user["pullRequests"]["totalCount"], "PRs merged, all time"),
    ]
    for x, value, label in figures:
        b += text(x, 74, f"{value:,}", 28, ACCENT, weight=700)
        b += text(x, 94, label, 10.5, MUTED, mono=True)

    weeks = [sum(d["contributionCount"] for d in wk["contributionDays"]) for wk in calendar["weeks"]][-52:]
    peak = max(weeks) or 1
    step = 392 / len(weeks)
    for i, count in enumerate(weeks):
        # square root keeps quiet weeks visible next to very busy ones
        height = max(3, 80 * (count / peak) ** .5)
        opacity = .3 + .7 * (count / peak) ** .5
        b += (f'<rect x="{22 + i * step:.1f}" y="{196 - height:.1f}" width="{step - 2:.1f}" '
              f'height="{height:.1f}" rx="1.5" fill="{ACCENT}" fill-opacity="{opacity:.2f}" '
              f'class="bar" style="animation-delay:{i * .02:.2f}s"/>')
    b += f'<line x1="22" y1="198.5" x2="414" y2="198.5" stroke="{BORDER}"/>'
    b += text(22, 215, "weekly activity", 10, MUTED, mono=True)
    css = (".bar { transform-box: fill-box; transform-origin: bottom; animation: rise .6s ease both; } "
           "@keyframes rise { from { transform: scaleY(0); } }")
    label = (f"{calendar['totalContributions']} contributions in the past year, "
             f"{user['pullRequests']['totalCount']} pull requests merged")
    return svg(w, h, b, label, css)


def languages_card(user):
    w, h = 436, 230
    totals = {}
    for repo in user["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            totals[name] = totals.get(name, 0) + edge["size"]
    top = sorted(totals.items(), key=lambda item: -item[1])[:6]
    shown = sum(size for _, size in top) or 1
    colours = [ACCENT, STEEL, SAND, TEXT, "#8F7A9E", MUTED]

    b = window(w, h, "~/languages", delay=5, right="public repos")
    b += f'<clipPath id="bar"><rect x="22" y="52" width="392" height="14" rx="7"/></clipPath>'
    b += f'<rect x="22" y="52" width="392" height="14" rx="7" fill="{BG}"/><g clip-path="url(#bar)">'
    x = 22
    for (_, size), colour in zip(top, colours):
        width = 392 * size / shown
        b += f'<rect x="{x:.1f}" y="52" width="{width:.1f}" height="14" fill="{colour}"/>'
        x += width
    b += "</g>"
    for i, ((name, size), colour) in enumerate(zip(top, colours)):
        y = 96 + i * 22
        b += f'<rect x="22" y="{y - 9}" width="10" height="10" rx="2" fill="{colour}"/>'
        b += text(42, y, name, 12.5, TEXT)
        b += text(414, y, f"{100 * size / shown:.1f}%", 11.5, MUTED, mono=True, anchor="end")
    label = "Top languages: " + ", ".join(name for name, _ in top)
    return svg(w, h, b, label)


if __name__ == "__main__":
    data = fetch()
    OUT.mkdir(exist_ok=True)
    (OUT / "stats.svg").write_text(stats_card(data))
    (OUT / "top-langs.svg").write_text(languages_card(data))
    print("wrote profile/stats.svg and profile/top-langs.svg")
