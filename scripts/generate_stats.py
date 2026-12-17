#!/usr/bin/env python3
"""Generate dark and light GitHub activity & language SVG cards."""

from __future__ import annotations

import argparse
import html
import json
import os
import urllib.request
from pathlib import Path

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    repositories(first: 100, privacy: PUBLIC, isFork: false, ownerAffiliations: OWNER) {
      totalCount
      nodes {
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node {
              name
              color
            }
          }
        }
      }
    }
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            contributionCount
          }
        }
      }
    }
  }
}
"""

THEMES = {
    "dark": {
        "bg": "#0a0a0b",
        "border": "#1f1f26",
        "text": "#f4f4f5",
        "muted": "#8b8b97",
        "accent": "#a78bfa",
        "accent_alt": "#38bdf8",
        "divider": "#23232a",
        "bar_bg": "#18181f",
    },
    "light": {
        "bg": "#ffffff",
        "border": "#e4e4e7",
        "text": "#18181b",
        "muted": "#52525b",
        "accent": "#6d28d9",
        "accent_alt": "#0284c7",
        "divider": "#e4e4e7",
        "bar_bg": "#f4f4f5",
    },
}


def fetch_graphql(login: str, token: str) -> dict:
    """Query GitHub GraphQL API for contribution calendar and language stats."""
    payload = json.dumps(
        {"query": GRAPHQL_QUERY, "variables": {"login": login}}
    ).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "natgurlain-profile-stats",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if "errors" in data:
        raise RuntimeError(f"GitHub GraphQL errors: {data['errors']}")
    return data


def load_input_json(path: Path) -> dict:
    """Load GraphQL JSON from disk, tolerating any leading command output text."""
    raw = path.read_text(encoding="utf-8")
    data = json.loads(raw[raw.index("{") :])
    if "errors" in data:
        raise RuntimeError(f"GitHub GraphQL errors: {data['errors']}")
    return data


def compute_metrics(data: dict) -> dict:
    """Extract KPI totals and top-5 + Other language breakdown."""
    user = data["data"]["user"]
    repos = user["repositories"]
    calendar = user["contributionsCollection"]["contributionCalendar"]

    total_contributions = calendar["totalContributions"]
    active_days = sum(
        1
        for week in calendar["weeks"]
        for day in week["contributionDays"]
        if day["contributionCount"] > 0
    )
    original_repos = repos["totalCount"]

    lang_bytes: dict[str, int] = {}
    lang_colors: dict[str, str] = {}
    for repo in repos["nodes"]:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            color = edge["node"].get("color") or "#8b8b97"
            lang_bytes[name] = lang_bytes.get(name, 0) + edge["size"]
            lang_colors.setdefault(name, color)

    total_bytes = sum(lang_bytes.values()) or 1
    sorted_langs = sorted(lang_bytes.items(), key=lambda item: -item[1])
    top = sorted_langs[:5]
    other_bytes = sum(size for _, size in sorted_langs[5:])

    languages = [
        {
            "name": name,
            "pct": size * 100.0 / total_bytes,
            "color": lang_colors[name],
        }
        for name, size in top
    ]
    other_pct = other_bytes * 100.0 / total_bytes
    if other_pct > 0.5:
        languages.append({"name": "Other", "pct": other_pct, "color": "#8b8b97"})

    return {
        "total_contributions": total_contributions,
        "active_days": active_days,
        "original_repos": original_repos,
        "languages": languages,
    }


def render_svg(login: str, metrics: dict, theme_name: str) -> str:
    """Render a 460x195 SVG stats card for the given theme."""
    t = THEMES[theme_name]
    esc_login = html.escape(f"@{login}")

    bar_x = 22
    bar_y = 124
    bar_w = 416
    bar_h = 8

    # Build stacked progress bar segments summing cleanly to bar_w
    langs = metrics["languages"]
    pct_sum = sum(item["pct"] for item in langs) or 100.0
    segments = []
    cursor = float(bar_x)
    for idx, item in enumerate(langs):
        if idx == len(langs) - 1:
            seg_w = (bar_x + bar_w) - cursor
        else:
            seg_w = bar_w * (item["pct"] / pct_sum)
        segments.append(
            f'    <rect x="{cursor:.2f}" y="{bar_y}" width="{max(seg_w, 0.0):.2f}" '
            f'height="{bar_h}" fill="{html.escape(item["color"])}"/>'
        )
        cursor += seg_w

    # Build 2-row x 3-col legend
    col_xs = (22, 162, 302)
    row_ys = (152, 174)
    legend_items = []
    for idx, item in enumerate(langs[:6]):
        cx = col_xs[idx % 3]
        cy = row_ys[idx // 3]
        name = html.escape(item["name"])
        pct_str = f"{item['pct']:.1f}%"
        color = html.escape(item["color"])
        legend_items.append(
            f'  <circle cx="{cx + 4}" cy="{cy - 4}" r="4" fill="{color}"/>\n'
            f'  <text x="{cx + 13}" y="{cy}" font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif" font-size="11" fill="{t["text"]}">{name} '
            f'<tspan fill="{t["muted"]}">{pct_str}</tspan></text>'
        )

    total_str = f"{metrics['total_contributions']:,}"
    active_str = str(metrics["active_days"])
    repos_str = str(metrics["original_repos"])

    return (
        f'<svg width="460" height="195" viewBox="0 0 460 195" fill="none" xmlns="http://www.w3.org/2000/svg">\n'
        f'  <defs>\n'
        f'    <clipPath id="barClip-{theme_name}">\n'
        f'      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="4"/>\n'
        f'    </clipPath>\n'
        f'  </defs>\n'
        f'  <rect x="0.5" y="0.5" width="459" height="194" rx="5" fill="{t["bg"]}" stroke="{t["border"]}"/>\n'
        f'  <text x="22" y="28" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11" font-weight="700" fill="{t["accent"]}" letter-spacing="0.6">GITHUB ACTIVITY (12 MO)</text>\n'
        f'  <text x="438" y="28" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11" fill="{t["muted"]}">{esc_login}</text>\n'
        f'\n'
        f'  <!-- KPI Columns -->\n'
        f'  <text x="90" y="72" text-anchor="middle" font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif" font-size="22" font-weight="700" fill="{t["text"]}">{total_str}</text>\n'
        f'  <text x="90" y="92" text-anchor="middle" font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif" font-size="11" fill="{t["muted"]}">Contributions</text>\n'
        f'\n'
        f'  <line x1="158" y1="48" x2="158" y2="96" stroke="{t["divider"]}" stroke-width="1"/>\n'
        f'\n'
        f'  <text x="232" y="72" text-anchor="middle" font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif" font-size="22" font-weight="700" fill="{t["accent"]}">{active_str}</text>\n'
        f'  <text x="232" y="92" text-anchor="middle" font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif" font-size="11" fill="{t["muted"]}">Active Days</text>\n'
        f'\n'
        f'  <line x1="306" y1="48" x2="306" y2="96" stroke="{t["divider"]}" stroke-width="1"/>\n'
        f'\n'
        f'  <text x="372" y="72" text-anchor="middle" font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif" font-size="22" font-weight="700" fill="{t["text"]}">{repos_str}</text>\n'
        f'  <text x="372" y="92" text-anchor="middle" font-family="ui-sans-serif, -apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif" font-size="11" fill="{t["muted"]}">Original Repos</text>\n'
        f'\n'
        f'  <line x1="22" y1="110" x2="438" y2="110" stroke="{t["divider"]}" stroke-width="1"/>\n'
        f'\n'
        f'  <!-- Top Languages -->\n'
        f'  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="4" fill="{t["bar_bg"]}"/>\n'
        f'  <g clip-path="url(#barClip-{theme_name})">\n'
        + "\n".join(segments)
        + "\n"
        f'  </g>\n'
        + "\n".join(legend_items)
        + "\n"
        f'</svg>\n'
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate GitHub profile stats SVGs.")
    parser.add_argument("--user", default="natgurlain", help="GitHub username")
    parser.add_argument("--out-dir", default="assets", help="Output directory for SVGs")
    parser.add_argument(
        "--input-json",
        default=None,
        help="Optional saved GraphQL JSON file instead of querying the API",
    )
    args = parser.parse_args()

    if args.input_json:
        data = load_input_json(Path(args.input_json))
    else:
        token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
        if not token:
            raise SystemExit("GITHUB_TOKEN or GH_TOKEN must be set when --input-json is omitted.")
        data = fetch_graphql(args.user, token)

    metrics = compute_metrics(data)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    for theme in ("dark", "light"):
        svg = render_svg(args.user, metrics, theme)
        (out_dir / f"github-stats-{theme}.svg").write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    main()
