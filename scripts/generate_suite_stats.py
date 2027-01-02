#!/usr/bin/env python3
"""Generate weekly GitHub snapshots for the video suite and the whole studio.

The first three repositories retain their own historical suite totals. Portfolio
totals include Core, Engineering and Labs. A release download is a count for
one asset, not a unique user or a successful install.

Outputs:
  - assets/stats.json
  - assets/suite-stats-dark.svg      (1200x180 — 3-repo Open Video Suite)
  - assets/suite-stats-light.svg     (1200x180 — 3-repo Open Video Suite)
  - assets/portfolio-stats-dark.svg  (1200x110 — Studio Portfolio Bar)
  - assets/portfolio-stats-light.svg (1200x110 — Studio Portfolio Bar)
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
import time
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
        "category": "core",
        "accent_dark": "#60A5FA",
        "accent_light": "#1D4ED8",
    },
    {
        "slug": "hotclip",
        "full_name": "xixihhhh/hotclip",
        "display_name": "HotClip",
        "category": "core",
        "accent_dark": "#F05A2B",
        "accent_light": "#D9441A",
    },
    {
        "slug": "ai-short-drama-skill",
        "full_name": "xixihhhh/ai-short-drama-skill",
        "display_name": "Dramake",
        "category": "core",
        "accent_dark": "#2DD4BF",
        "accent_light": "#0F766E",
    },
]

PORTFOLIO_EXTRA_REPOS = [
    {
        "slug": "taskproof",
        "full_name": "xixihhhh/taskproof",
        "display_name": "TaskProof",
        "category": "engineering",
        "accent_dark": "#60A5FA",
        "accent_light": "#2452BD",
    },
    {
        "slug": "revcut",
        "full_name": "xixihhhh/revcut",
        "display_name": "RevCut",
        "category": "core",
        "accent_dark": "#2DD4BF",
        "accent_light": "#0F766E",
    },
    {
        "slug": "nodereel",
        "full_name": "xixihhhh/nodereel",
        "display_name": "NodeReel",
        "category": "core",
        "accent_dark": "#FF4D2E",
        "accent_light": "#D9441A",
    },
    {
        "slug": "screenforge",
        "full_name": "xixihhhh/screenforge",
        "display_name": "ScreenForge",
        "category": "core",
        "accent_dark": "#3B82F6",
        "accent_light": "#1D4ED8",
    },
    {
        "slug": "mcptape",
        "full_name": "xixihhhh/mcptape",
        "display_name": "mcptape",
        "category": "engineering",
        "accent_dark": "#F59E0B",
        "accent_light": "#D97706",
    },
    {
        "slug": "muxgate",
        "full_name": "xixihhhh/muxgate",
        "display_name": "MuxGate",
        "category": "core",
        "accent_dark": "#34D399",
        "accent_light": "#059669",
    },
    {
        "slug": "uiproof",
        "full_name": "xixihhhh/uiproof",
        "display_name": "uiproof",
        "category": "engineering",
        "accent_dark": "#F87171",
        "accent_light": "#DC2626",
    },
    {
        "slug": "cutbridge",
        "full_name": "xixihhhh/cutbridge",
        "display_name": "CutBridge",
        "category": "core",
        "accent_dark": "#FB923C",
        "accent_light": "#C2410C",
    },
    {
        "slug": "cutstudio",
        "full_name": "xixihhhh/cutstudio",
        "display_name": "CutStudio",
        "category": "core",
        "accent_dark": "#818CF8",
        "accent_light": "#4338CA",
    },
    {
        "slug": "dubforge",
        "full_name": "xixihhhh/dubforge",
        "display_name": "DubForge",
        "category": "core",
        "accent_dark": "#F59E0B",
        "accent_light": "#D97706",
    },
    {
        "slug": "orbitreel",
        "full_name": "xixihhhh/orbitreel",
        "display_name": "OrbitReel",
        "category": "core",
        "accent_dark": "#3B82F6",
        "accent_light": "#1D4ED8",
    },
    {
        "slug": "beatdeck",
        "full_name": "xixihhhh/beatdeck",
        "display_name": "BeatDeck",
        "category": "core",
        "accent_dark": "#F43F5E",
        "accent_light": "#BE123C",
    },
    {
        "slug": "cleanscan",
        "full_name": "xixihhhh/cleanscan",
        "display_name": "CleanScan",
        "category": "labs",
        "accent_dark": "#F87171",
        "accent_light": "#DC2626",
    },
    {
        "slug": "subhunter",
        "full_name": "xixihhhh/subhunter",
        "display_name": "SubHunter",
        "category": "labs",
        "accent_dark": "#EF4444",
        "accent_light": "#B91C1C",
    },
    {
        "slug": "fapiaodesk",
        "full_name": "xixihhhh/fapiaodesk",
        "display_name": "FapiaoDesk",
        "category": "labs",
        "accent_dark": "#4ADE80",
        "accent_light": "#15803D",
    },
    {
        "slug": "culldesk",
        "full_name": "xixihhhh/culldesk",
        "display_name": "CullDesk",
        "category": "labs",
        "accent_dark": "#FBBF24",
        "accent_light": "#D97706",
    },
    {
        "slug": "loopdeck",
        "full_name": "xixihhhh/loopdeck",
        "display_name": "LoopDeck",
        "category": "labs",
        "accent_dark": "#FB923C",
        "accent_light": "#EA580C",
    },
    {
        "slug": "thumblab",
        "full_name": "xixihhhh/thumblab",
        "display_name": "ThumbLab",
        "category": "labs",
        "accent_dark": "#38BDF8",
        "accent_light": "#0284C7",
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
        "dot_repos": "#60A5FA",
        "dot_stars": "#F05A2B",
        "dot_forks": "#2DD4BF",
        "dot_releases": "#F59E0B",
        "dot_downloads": "#34D399",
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
        "dot_repos": "#1D4ED8",
        "dot_stars": "#D9441A",
        "dot_forks": "#0F766E",
        "dot_releases": "#D97706",
        "dot_downloads": "#059669",
    },
}


def github_headers() -> Dict[str, str]:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "xixihhhh-suite-stats/1.1",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token.strip()}"
    return headers


def api_get_json(url: str) -> Any:
    req = urllib.request.Request(url, headers=github_headers())
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.load(resp)
        except urllib.error.URLError as exc:
            if attempt == 3 or (isinstance(exc, urllib.error.HTTPError) and exc.code < 500):
                raise
            time.sleep(2 ** attempt)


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
        "category": spec["category"],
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
        f"Open Video Suite stats: {total_stars} total stars, "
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
  <text x="58" y="38" fill="{c['ink_2']}" font-family="{mono}" font-size="11" font-weight="600" letter-spacing="1.4">OPEN VIDEO SUITE · GITHUB METRICS</text>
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


def render_portfolio_svg(portfolio: Dict[str, Any], updated_at: str, mode: str) -> str:
    """Render compact 1200x110 Studio Portfolio Telemetry Bar across the complete portfolio."""
    c = THEMES[mode]
    totals = portfolio["totals"]
    updated_date = updated_at[:10]

    mono = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"

    total_repos = str(totals["repos"])
    counts = {
        category: sum(1 for repo in portfolio["repos"] if repo["category"] == category)
        for category in ("core", "engineering", "labs")
    }
    if sum(counts.values()) != totals["repos"]:
        raise ValueError("Every repository must be assigned to one studio section")
    sections = f"{counts['core']} CORE · {counts['engineering']} ENGINEERING · {counts['labs']} LABS"
    total_stars = format_num(totals["stars"])
    total_forks = format_num(totals["forks"])
    total_releases = format_num(totals["releases"])
    total_dl = format_num(totals["release_downloads"])

    aria_label = (
        f"xixihhhh Studio Portfolio metrics for {total_repos} repositories: "
        f"{total_stars} total stars, {total_forks} total forks, {total_releases} releases, "
        f"{total_dl} release asset downloads"
    )

    # Metric strip container: x=36..1164 (w=1128), y=46..98 (h=52)
    # 5 equal cells: 225.6px each -> x = 36, 262, 487, 713, 938
    cells = [
        {"x": 36, "label": "REPOSITORIES", "value": total_repos, "dot": c["dot_repos"], "pill": ""},
        {"x": 262, "label": "TOTAL STARS", "value": total_stars, "dot": c["dot_stars"], "pill": ""},
        {"x": 487, "label": "TOTAL FORKS", "value": total_forks, "dot": c["dot_forks"], "pill": ""},
        {"x": 713, "label": "TOTAL RELEASES", "value": total_releases, "dot": c["dot_releases"], "pill": ""},
        {"x": 938, "label": "ASSET DOWNLOADS", "value": total_dl, "dot": c["dot_downloads"], "pill": ""},
    ]

    cell_nodes: List[str] = []
    for idx, cell in enumerate(cells):
        cx = cell["x"]
        if idx > 0:
            cell_nodes.append(
                f'  <line x1="{cx}" y1="55" x2="{cx}" y2="89" stroke="{c["surface_inner_divider"]}"/>'
            )
        cell_nodes.append(
            f'  <circle cx="{cx + 22}" cy="60.5" r="2.8" fill="{cell["dot"]}"/>'
        )
        cell_nodes.append(
            f'  <text x="{cx + 31}" y="64" fill="{c["ink_3"]}" font-family="{mono}" font-size="9.5" font-weight="600" letter-spacing="0.9">{cell["label"]}</text>'
        )
        cell_nodes.append(
            f'  <text x="{cx + 19}" y="87" fill="{c["ink"]}" font-family="{mono}" font-size="20" font-weight="700">{html.escape(cell["value"])}</text>'
        )
        if cell["pill"]:
            cell_nodes.append(
                f'  <rect x="{cx + 58}" y="71" width="66" height="18" rx="4" fill="{c["pill_bg"]}" stroke="{c["pill_border"]}"/>'
            )
            cell_nodes.append(
                f'  <text x="{cx + 91}" y="83.5" text-anchor="middle" fill="{c["pill_text"]}" font-family="{mono}" font-size="9.5" font-weight="600">{cell["pill"]}</text>'
            )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="110" viewBox="0 0 1200 110" fill="none" role="img" aria-label="{html.escape(aria_label)}">
  <defs>
    <pattern id="portfolio-grid-{mode}" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="{c['grid']}" stroke-width="1"/>
    </pattern>
    <radialGradient id="portfolio-glow-{mode}" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(180 18) rotate(10) scale(340 90)">
      <stop offset="0%" stop-color="{c['glow']}" stop-opacity="{c['glow_opacity']}"/>
      <stop offset="100%" stop-color="{c['glow']}" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <!-- Canvas -->
  <rect width="1200" height="110" rx="14" fill="{c['bg']}"/>
  <rect width="1200" height="110" rx="14" fill="url(#portfolio-grid-{mode})"/>
  <rect width="1200" height="110" rx="14" fill="url(#portfolio-glow-{mode})"/>
  <rect x="0.5" y="0.5" width="1199" height="109" rx="13.5" stroke="{c['border']}"/>

  <!-- Swiss Viewfinder Registration Marks -->
  <path d="M 16 28 L 16 16 L 28 16" stroke="{c['reg_mark']}" stroke-width="1.3" stroke-linecap="square"/>
  <path d="M 1172 16 L 1184 16 L 1184 28" stroke="{c['reg_mark']}" stroke-width="1.3" stroke-linecap="square"/>
  <path d="M 16 82 L 16 94 L 28 94" stroke="{c['reg_mark']}" stroke-width="1.3" stroke-linecap="square"/>
  <path d="M 1172 94 L 1184 94 L 1184 82" stroke="{c['reg_mark']}" stroke-width="1.3" stroke-linecap="square"/>

  <!-- Top Telemetry Row -->
  <circle cx="42" cy="24" r="3.5" fill="{c['tally']}"/>
  <text x="53" y="27.5" fill="{c['ink_2']}" font-family="{mono}" font-size="10.5" font-weight="600" letter-spacing="1.4">XIXIHHHH STUDIO · OPEN SOURCE</text>
  <text x="1164" y="27.5" text-anchor="end" fill="{c['ink_3']}" font-family="{mono}" font-size="10.5" letter-spacing="0.8">{sections}  |  UPDATED {updated_date} UTC</text>
  <line x1="36" y1="38" x2="1164" y2="38" stroke="{c['divider']}"/>

  <!-- 5-Metric Strip -->
  <rect x="36" y="46" width="1128" height="52" rx="9" fill="{c['surface']}" stroke="{c['surface_border']}"/>
{chr(10).join(cell_nodes)}
</svg>
"""


def metrics_signature(payload: Dict[str, Any]) -> Dict[str, Any]:
    portfolio = payload.get("portfolio") or {}
    return {
        "totals": payload.get("totals"),
        "repos": [
            {
                "slug": r.get("slug"),
                "category": r.get("category"),
                "stars": r.get("stars"),
                "forks": r.get("forks"),
                "latest_release": r.get("latest_release"),
                "release_downloads": r.get("release_downloads"),
            }
            for r in payload.get("repos", [])
        ],
        "portfolio_totals": portfolio.get("totals"),
        "portfolio_repos": [
            {
                "slug": r.get("slug"),
                "category": r.get("category"),
                "stars": r.get("stars"),
                "forks": r.get("forks"),
                "latest_release": r.get("latest_release"),
                "release_count": r.get("release_count"),
                "release_downloads": r.get("release_downloads"),
            }
            for r in portfolio.get("repos", [])
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate live GitHub suite & portfolio stats JSON and SVGs")
    parser.add_argument(
        "--check", action="store_true",
        help="Verify the committed snapshot and all four images without network access or writes",
    )
    parser.add_argument(
        "--skip-if-unchanged",
        action="store_true",
        help="Do not rewrite files when numerical metrics and tags have not changed",
    )
    args = parser.parse_args()

    if args.check:
        saved = json.loads((ASSETS_DIR / "stats.json").read_text(encoding="utf-8"))
        rows = saved["portfolio"]["repos"]
        specs = REPOS + PORTFOLIO_EXTRA_REPOS
        if len(rows) != len(specs):
            raise ValueError("Unexpected portfolio size")
        # Weekly counts may advance before a new release is promoted in the guides.
        # Every displayed tag must still link to itself, once per project.
        links = re.findall(
            r"\[(v\d+\.\d+\.\d+)\]\(https://github\.com/xixihhhh/([\w-]+)/releases/tag/\1\)",
            (ROOT / "README.md").read_text(encoding="utf-8"),
        )
        listed = [slug for _, slug in links]
        if sorted(listed) != sorted(spec["slug"] for spec in specs):
            raise ValueError("README release links must cover each project exactly once")
        if listed[:6] != ["hotclip", "clipforge", "cutbridge", "revcut", "ai-short-drama-skill", "screenforge"]:
            raise ValueError("Unexpected order for the six featured video tools")
        for row, spec in zip(rows, specs):
            if (row["slug"], row["repo"], row["name"], row["category"]) != (
                spec["slug"], spec["full_name"], spec["display_name"], spec["category"]
            ):
                raise ValueError(f"Unexpected repository in the snapshot for {spec['slug']}")
            for key in ("stars", "forks", "release_count", "release_downloads"):
                if type(row[key]) is not int or row[key] < 0:
                    raise ValueError(f"Invalid {key} for {spec['slug']}")
        suite_entries = [
            {**row, "accent_dark": spec["accent_dark"], "accent_light": spec["accent_light"]}
            for row, spec in zip(rows, REPOS)
        ]
        extra_entries = rows[len(REPOS):]
    else:
        try:
            suite_entries = [collect_repo_stats(spec) for spec in REPOS]
            extra_entries = [collect_repo_stats(spec) for spec in PORTFOLIO_EXTRA_REPOS]
        except urllib.error.URLError as exc:
            print(f"[error] GitHub API request failed: {exc}", file=sys.stderr)
            return 1

    all_entries = suite_entries + extra_entries

    suite_totals = {
        "stars": sum(r["stars"] for r in suite_entries),
        "forks": sum(r["forks"] for r in suite_entries),
        "release_downloads": sum(r["release_downloads"] for r in suite_entries),
        "releases": sum(r["release_count"] for r in suite_entries),
    }

    portfolio_totals = {
        "repos": len(all_entries),
        "stars": sum(r["stars"] for r in all_entries),
        "forks": sum(r["forks"] for r in all_entries),
        "releases": sum(r["release_count"] for r in all_entries),
        "release_downloads": sum(r["release_downloads"] for r in all_entries),
    }

    now_iso = saved["updated_at"] if args.check else datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    public_suite_repos = [
        {k: v for k, v in r.items() if not k.startswith("accent_")} for r in suite_entries
    ]
    public_portfolio_repos = [
        {k: v for k, v in r.items() if not k.startswith("accent_")} for r in all_entries
    ]
    portfolio_payload = {
        "totals": portfolio_totals,
        "repos": public_portfolio_repos,
    }
    stats_json = {
        "updated_at": now_iso,
        "totals": suite_totals,
        "repos": public_suite_repos,
        "portfolio": portfolio_payload,
    }
    svg_context = {
        "updated_at": now_iso,
        "totals": suite_totals,
        "repos": suite_entries,
    }

    stats_path = ASSETS_DIR / "stats.json"
    dark_svg_path = ASSETS_DIR / "suite-stats-dark.svg"
    light_svg_path = ASSETS_DIR / "suite-stats-light.svg"
    portfolio_dark_path = ASSETS_DIR / "portfolio-stats-dark.svg"
    portfolio_light_path = ASSETS_DIR / "portfolio-stats-light.svg"

    if args.check:
        datetime.strptime(now_iso, "%Y-%m-%dT%H:%M:%SZ")
        if saved != stats_json:
            raise ValueError("Incorrect totals or inconsistent suite and portfolio entries")
        for theme, suite_file, portfolio_file in (
            ("dark", dark_svg_path, portfolio_dark_path), ("light", light_svg_path, portfolio_light_path)
        ):
            if suite_file.read_text(encoding="utf-8") != render_svg(svg_context, theme):
                raise ValueError(f"Outdated {suite_file.name}")
            if portfolio_file.read_text(encoding="utf-8") != render_portfolio_svg(portfolio_payload, now_iso, theme):
                raise ValueError(f"Outdated {portfolio_file.name}")
        print(f"[ok] Verified {len(all_entries)} repositories, README release links, totals and four SVGs.")
        return 0

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    all_outputs_exist = all(
        p.exists()
        for p in (stats_path, dark_svg_path, light_svg_path, portfolio_dark_path, portfolio_light_path)
    )
    if args.skip_if_unchanged and all_outputs_exist:
        existing = json.loads(stats_path.read_text(encoding="utf-8"))
        if metrics_signature(existing) == metrics_signature(stats_json):
            print("[ok] Suite & portfolio metrics unchanged; skipping rewrite.")
            return 0

    stats_path.write_text(json.dumps(stats_json, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    dark_svg_path.write_text(render_svg(svg_context, "dark"), encoding="utf-8")
    light_svg_path.write_text(render_svg(svg_context, "light"), encoding="utf-8")
    portfolio_dark_path.write_text(render_portfolio_svg(portfolio_payload, now_iso, "dark"), encoding="utf-8")
    portfolio_light_path.write_text(render_portfolio_svg(portfolio_payload, now_iso, "light"), encoding="utf-8")

    print(
        f"[ok] Wrote stats.json & 4 SVGs — "
        f"suite(3): stars={suite_totals['stars']}, forks={suite_totals['forks']}, dl={suite_totals['release_downloads']} | "
        f"portfolio({portfolio_totals['repos']}): stars={portfolio_totals['stars']}, forks={portfolio_totals['forks']}, "
        f"releases={portfolio_totals['releases']}, dl={portfolio_totals['release_downloads']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
