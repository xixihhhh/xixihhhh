#!/usr/bin/env python3
"""Fetch live GitHub metrics for the Open AI Video Suite and generate dual-theme SVG cards.

Read-only GitHub REST API queries for:
  - xixihhhh/clipforge
  - xixihhhh/hotclip
  - xixihhhh/ai-short-drama-skill

Outputs:
  - assets/stats.json
  - assets/suite-stats-dark.svg  (1200x180)
  - assets/suite-stats-light.svg (1200x180)
"""

from __future__ import annotations

import argparse
import html
import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"

REPOS = [
    {
        "slug": "clipforge",
        "full_name": "xixihhhh/clipforge",
        "display_name": "ClipForge",
        "accent_dark": "#60A5FA",
        "accent_light": "#1D4ED8",
    },
    {
        "slug": "hotclip",
        "full_name": "xixihhhh/hotclip",
        "display_name": "HotClip",
        "accent_dark": "#F05A2B",
        "accent_light": "#D9441A",
    },
    {
        "slug": "ai-short-drama-skill",
        "full_name": "xixihhhh/ai-short-drama-skill",
        "display_name": "Dramake",
        "accent_dark": "#2DD4BF",
        "accent_light": "#0F766E",
    },
]

THEMES = {
    "dark": {
        "bg": "#0B0C0E",
        "grid": "#181C22",
        "border": "#242830",
        "reg_mark": "#3E4552",
        "divider": "#1E222A",
        "surface": "#121417",
        "surface_border": "#2A2F3A",
        "surface_inner_divider": "#22262F",
        "pill_bg": "#1B1F27",
        "pill_border": "#2E3440",
        "pill_text": "#C4C9D4",
        "ink": "#F3F4F6",
        "ink_2": "#A6ACB8",
        "ink_3": "#7D8594",
        "tally": "#F05A2B",
        "glow": "#F05A2B",
        "glow_opacity": "0.12",
    },
    "light": {
        "bg": "#F7F6F2",
        "grid": "#EAE7DF",
        "border": "#DDDAD0",
        "reg_mark": "#BCB8AC",
        "divider": "#E5E2D8",
        "surface": "#FFFFFF",
        "surface_border": "#DDDAD0",
        "surface_inner_divider": "#ECEAE2",
        "pill_bg": "#F2F0E9",
        "pill_border": "#DDDAD0",
        "pill_text": "#4A4D52",
        "ink": "#111214",
        "ink_2": "#4A4D52",
        "ink_3": "#6C7076",
        "tally": "#D9441A",
        "glow": "#D9441A",
        "glow_opacity": "0.08",
    },
}


def github_headers() -> Dict[str, str]:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "xixihhhh-suite-stats/1.0",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token.strip()}"
    return headers


def api_get_json(url: str) -> Any:
    req = urllib.request.Request(url, headers=github_headers())
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_all_releases(full_name: str) -> List[Dict[str, Any]]:
    releases: List[Dict[str, Any]] = []
    page = 1
    while True:
        url = f"https://api.github.com/repos/{full_name}/releases?per_page=100&page={page}"
        batch = api_get_json(url)
        if not isinstance(batch, list) or not batch:
            break
        releases.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    return releases


def collect_repo_stats(spec: Dict[str, str]) -> Dict[str, Any]:
    full_name = spec["full_name"]
    repo_data = api_get_json(f"https://api.github.com/repos/{full_name}")
    releases = fetch_all_releases(full_name)

    published = [r for r in releases if not r.get("draft")]
    latest_tag = "n/a"
    for rel in published:
        if not rel.get("prerelease"):
            latest_tag = str(rel.get("tag_name") or "n/a")
            break
    if latest_tag == "n/a" and published:
        latest_tag = str(published[0].get("tag_name") or "n/a")

    total_downloads = 0
    for rel in published:
        for asset in rel.get("assets") or []:
            total_downloads += int(asset.get("download_count") or 0)

    return {
        "slug": spec["slug"],
        "repo": full_name,
        "name": spec["display_name"],
        "stars": int(repo_data.get("stargazers_count") or 0),
        "forks": int(repo_data.get("forks_count") or 0),
        "latest_release": latest_tag,
        "release_count": len(published),
        "release_downloads": total_downloads,
        "license": (repo_data.get("license") or {}).get("spdx_id") or "",
        "accent_dark": spec["accent_dark"],
        "accent_light": spec["accent_light"],
    }


def format_num(value: int, compact_threshold: int = 100000) -> str:
    if value >= 1_000_000:
        return f"{value / 1_000_000:.1f}M"
    if value >= compact_threshold:
        return f"{value / 1_000:.1f}k"
    return f"{value:,}"


def render_svg(stats: Dict[str, Any], mode: str) -> str:
    c = THEMES[mode]
    totals = stats["totals"]
    repos = stats["repos"]
    updated_date = stats["updated_at"][:10]

    mono = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"
    sans = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

    # Left summary card: x=40..426 (w=386)
    # Right 3 repo cards: w=230, gap=15 -> x=440, 685, 930 (end=1160)
    repo_cards_svg: List[str] = []
    start_x = 440
    card_w = 230
    gap = 15

    for idx, repo in enumerate(repos):
        rx = start_x + idx * (card_w + gap)
        accent = repo["accent_dark"] if mode == "dark" else repo["accent_light"]
        name_esc = html.escape(repo["name"])
        tag_esc = html.escape(repo["latest_release"])
        stars_str = format_num(repo["stars"], compact_threshold=10000)
        forks_str = format_num(repo["forks"], compact_threshold=10000)
        dl_str = format_num(repo["release_downloads"], compact_threshold=10000)

        pill_w = max(54, min(78, len(tag_esc) * 7 + 16))
        pill_x = rx + card_w - 14 - pill_w

        repo_cards_svg.append(
            f"""  <!-- Repo Card {idx + 1}: {name_esc} -->
  <clipPath id="card-clip-{mode}-{idx}">
    <rect x="{rx}" y="62" width="{card_w}" height="96" rx="10"/>
  </clipPath>
  <rect x="{rx}" y="62" width="{card_w}" height="96" rx="10" fill="{c['surface']}" stroke="{c['surface_border']}"/>
  <rect x="{rx}" y="62" width="{card_w}" height="3.5" fill="{accent}" clip-path="url(#card-clip-{mode}-{idx})"/>
  <rect x="{rx}" y="62" width="{card_w}" height="96" rx="10" fill="none" stroke="{c['surface_border']}"/>
  <circle cx="{rx + 20}" cy="86" r="4" fill="{accent}"/>
  <text x="{rx + 32}" y="91" fill="{c['ink']}" font-family="{sans}" font-size="14.5" font-weight="700">{name_esc}</text>
  <rect x="{pill_x}" y="75" width="{pill_w}" height="20" rx="5" fill="{c['pill_bg']}" stroke="{c['pill_border']}"/>
  <text x="{pill_x + pill_w / 2:.1f}" y="89" text-anchor="middle" fill="{c['pill_text']}" font-family="{mono}" font-size="10.5" font-weight="600">{tag_esc}</text>
  <line x1="{rx + 14}" y1="104" x2="{rx + card_w - 14}" y2="104" stroke="{c['surface_inner_divider']}"/>
  <text x="{rx + 16}" y="122" fill="{c['ink_3']}" font-family="{mono}" font-size="9.5" font-weight="600" letter-spacing="0.6">STARS</text>
  <text x="{rx + 16}" y="143" fill="{c['ink']}" font-family="{mono}" font-size="14" font-weight="700">{stars_str}</text>
  <text x="{rx + 88}" y="122" fill="{c['ink_3']}" font-family="{mono}" font-size="9.5" font-weight="600" letter-spacing="0.6">FORKS</text>
  <text x="{rx + 88}" y="143" fill="{c['ink']}" font-family="{mono}" font-size="14" font-weight="700">{forks_str}</text>
  <text x="{rx + 154}" y="122" fill="{c['ink_3']}" font-family="{mono}" font-size="9.5" font-weight="600" letter-spacing="0.6">DL</text>
  <text x="{rx + 154}" y="143" fill="{c['ink']}" font-family="{mono}" font-size="14" font-weight="700">{dl_str}</text>"""
        )

    total_stars = format_num(totals["stars"])
    total_forks = format_num(totals["forks"])
    total_dl = format_num(totals["release_downloads"])

    aria_label = (
        f"Open AI Video Suite live stats: {total_stars} total stars, "
        f"{total_forks} total forks, {total_dl} total release downloads across ClipForge, HotClip, and Dramake"
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="180" viewBox="0 0 1200 180" fill="none" role="img" aria-label="{html.escape(aria_label)}">
  <defs>
    <pattern id="stats-grid-{mode}" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="{c['grid']}" stroke-width="1"/>
    </pattern>
    <radialGradient id="stats-glow-{mode}" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(180 28) rotate(14) scale(340 140)">
      <stop offset="0%" stop-color="{c['glow']}" stop-opacity="{c['glow_opacity']}"/>
      <stop offset="100%" stop-color="{c['glow']}" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <!-- Canvas -->
  <rect width="1200" height="180" rx="16" fill="{c['bg']}"/>
  <rect width="1200" height="180" rx="16" fill="url(#stats-grid-{mode})"/>
  <rect width="1200" height="180" rx="16" fill="url(#stats-glow-{mode})"/>
  <rect x="0.5" y="0.5" width="1199" height="179" rx="15.5" stroke="{c['border']}"/>

  <!-- Viewfinder Registration Marks -->
  <path d="M 20 34 L 20 20 L 34 20" stroke="{c['reg_mark']}" stroke-width="1.4" stroke-linecap="square"/>
  <path d="M 1166 20 L 1180 20 L 1180 34" stroke="{c['reg_mark']}" stroke-width="1.4" stroke-linecap="square"/>
  <path d="M 20 146 L 20 160 L 34 160" stroke="{c['reg_mark']}" stroke-width="1.4" stroke-linecap="square"/>
  <path d="M 1166 160 L 1180 160 L 1180 146" stroke="{c['reg_mark']}" stroke-width="1.4" stroke-linecap="square"/>

  <!-- Top Telemetry Row -->
  <circle cx="46" cy="34" r="4" fill="{c['tally']}"/>
  <text x="58" y="38" fill="{c['ink_2']}" font-family="{mono}" font-size="11" font-weight="600" letter-spacing="1.4">LIVE SUITE METRICS · GITHUB REST API</text>
  <text x="1160" y="38" text-anchor="end" fill="{c['ink_3']}" font-family="{mono}" font-size="11" letter-spacing="0.9">UPDATED {updated_date} UTC  |  3 REPOS</text>
  <line x1="40" y1="50" x2="1160" y2="50" stroke="{c['divider']}"/>

  <!-- Combined Totals Card -->
  <rect x="40" y="62" width="386" height="96" rx="10" fill="{c['surface']}" stroke="{c['surface_border']}"/>
  <text x="58" y="84" fill="{c['ink_3']}" font-family="{mono}" font-size="10.5" font-weight="600" letter-spacing="1.1">SUITE TOTALS · ALL RELEASES</text>
  <line x1="58" y1="95" x2="408" y2="95" stroke="{c['surface_inner_divider']}"/>

  <!-- Total Stars -->
  <text x="58" y="116" fill="{c['ink_3']}" font-family="{mono}" font-size="10" font-weight="600" letter-spacing="0.8">STARS</text>
  <text x="58" y="144" fill="{c['ink']}" font-family="{mono}" font-size="22" font-weight="700">{total_stars}</text>

  <!-- Vertical Separator 1 -->
  <line x1="178" y1="106" x2="178" y2="146" stroke="{c['surface_inner_divider']}"/>

  <!-- Total Forks -->
  <text x="194" y="116" fill="{c['ink_3']}" font-family="{mono}" font-size="10" font-weight="600" letter-spacing="0.8">FORKS</text>
  <text x="194" y="144" fill="{c['ink']}" font-family="{mono}" font-size="22" font-weight="700">{total_forks}</text>

  <!-- Vertical Separator 2 -->
  <line x1="294" y1="106" x2="294" y2="146" stroke="{c['surface_inner_divider']}"/>

  <!-- Total Downloads -->
  <text x="310" y="116" fill="{c['ink_3']}" font-family="{mono}" font-size="10" font-weight="600" letter-spacing="0.8">DOWNLOADS</text>
  <text x="310" y="144" fill="{c['ink']}" font-family="{mono}" font-size="22" font-weight="700">{total_dl}</text>

{chr(10).join(repo_cards_svg)}
</svg>
"""


def metrics_signature(payload: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "totals": payload.get("totals"),
        "repos": [
            {
                "slug": r.get("slug"),
                "stars": r.get("stars"),
                "forks": r.get("forks"),
                "latest_release": r.get("latest_release"),
                "release_downloads": r.get("release_downloads"),
            }
            for r in payload.get("repos", [])
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate live GitHub suite stats JSON and SVGs")
    parser.add_argument(
        "--skip-if-unchanged",
        action="store_true",
        help="Do not rewrite files when numerical metrics and tags have not changed",
    )
    args = parser.parse_args()

    try:
        repo_entries = [collect_repo_stats(spec) for spec in REPOS]
    except urllib.error.URLError as exc:
        print(f"[error] GitHub API request failed: {exc}", file=sys.stderr)
        return 1

    totals = {
        "stars": sum(r["stars"] for r in repo_entries),
        "forks": sum(r["forks"] for r in repo_entries),
        "release_downloads": sum(r["release_downloads"] for r in repo_entries),
        "releases": sum(r["release_count"] for r in repo_entries),
    }

    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    public_repos = [
        {k: v for k, v in r.items() if not k.startswith("accent_")} for r in repo_entries
    ]
    stats_json = {
        "updated_at": now_iso,
        "totals": totals,
        "repos": public_repos,
    }
    svg_context = {
        "updated_at": now_iso,
        "totals": totals,
        "repos": repo_entries,
    }

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    stats_path = ASSETS_DIR / "stats.json"
    dark_svg_path = ASSETS_DIR / "suite-stats-dark.svg"
    light_svg_path = ASSETS_DIR / "suite-stats-light.svg"

    if args.skip_if_unchanged and stats_path.exists() and dark_svg_path.exists() and light_svg_path.exists():
        existing = json.loads(stats_path.read_text(encoding="utf-8"))
        if metrics_signature(existing) == metrics_signature(stats_json):
            print("[ok] Suite metrics unchanged; skipping rewrite.")
            return 0

    stats_path.write_text(json.dumps(stats_json, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    dark_svg_path.write_text(render_svg(svg_context, "dark"), encoding="utf-8")
    light_svg_path.write_text(render_svg(svg_context, "light"), encoding="utf-8")

    print(
        f"[ok] Wrote stats.json & dual-theme SVGs: "
        f"stars={totals['stars']}, forks={totals['forks']}, downloads={totals['release_downloads']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
