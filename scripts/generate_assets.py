#!/usr/bin/env python3
"""Generate light and dark Quality Plate SVG assets for the GitHub profile README."""

from __future__ import annotations

import argparse
import html
import sys
from pathlib import Path
from typing import Literal

Theme = Literal["light", "dark"]

FONT_SANS = (
    'ui-sans-serif, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, '
    "Helvetica, Arial, sans-serif"
)
FONT_MONO = (
    'ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, '
    '"Liberation Mono", monospace'
)

PALETTES: dict[Theme, dict[str, str]] = {
    "light": {
        "canvas": "#ffffff",
        "hero_bg": "#fbfcfc",
        "hero_border": "#7f8799",
        "hero_inset_bg": "#f1f4f3",
        "hero_inset_border": "#8890a0",
        "hero_rule": "#c8d0ce",
        "hero_shadow": "#11132b",
        "hero_shadow_opacity": "0.08",
        "text_primary": "#11132b",
        "text_secondary": "#3c405c",
        "text_tertiary": "#55597a",
        "accent": "#2f35a6",
        "mark_passed": "#2f35a6",
        "mark_flagged": "#d0306b",
        "mark_queued": "#55597a",
        "mark_proposed_fill": "#f6d35b",
        "mark_proposed_ring": "#8a6400",
        "inset_bg": "#fbfcfc",
        "inset_border": "#838b9c",
        "inset_node_bg": "#eef1f5",
        "inset_node_border": "#55597a",
        "inset_rule": "#cfd5d8",
        "inset_text": "#11132b",
        "inset_muted": "#3c405c",
        "btn_primary_bg": "#23278a",
        "btn_primary_text": "#ffffff",
        "btn_primary_border": "#23278a",
        "btn_secondary_bg": "#fbfcfc",
        "btn_secondary_text": "#11132b",
        "btn_secondary_border": "#11132b",
    },
    "dark": {
        "canvas": "#0d1117",
        "hero_bg": "#141828",
        "hero_border": "#686fb8",
        "hero_inset_bg": "#0e111f",
        "hero_inset_border": "#6067b0",
        "hero_rule": "#383f73",
        "hero_shadow": "#000000",
        "hero_shadow_opacity": "0.38",
        "text_primary": "#f6f6ff",
        "text_secondary": "#c4c7ef",
        "text_tertiary": "#a3a8d9",
        "accent": "#aeb3ff",
        "mark_passed": "#aeb3ff",
        "mark_flagged": "#ff7aa8",
        "mark_queued": "#9ea3d4",
        "mark_proposed_fill": "#f6d35b",
        "mark_proposed_ring": "#f6d35b",
        "inset_bg": "#0e1129",
        "inset_border": "#5e65b8",
        "inset_node_bg": "#181d45",
        "inset_node_border": "#7c83d6",
        "inset_rule": "#3c4382",
        "inset_text": "#f6f6ff",
        "inset_muted": "#c4c7ef",
        "btn_primary_bg": "#f6f6ff",
        "btn_primary_text": "#1b1f5e",
        "btn_primary_border": "#f6f6ff",
        "btn_secondary_bg": "#141828",
        "btn_secondary_text": "#f6f6ff",
        "btn_secondary_border": "#6e75c7",
    },
}

CARD_THEMES: dict[str, dict[Theme, dict[str, str]]] = {
    "airflow": {
        "light": {
            "bg_top": "#1b1f5e",
            "bg_bottom": "#131645",
            "border": "#4850ad",
            "title": "#f6f6ff",
            "summary": "#d8dcf8",
            "badge_bg": "#2c3282",
            "badge_text": "#f6f6ff",
            "badge_border": "#8890e0",
            "pill_bg": "#292e78",
            "pill_text": "#f6f6ff",
            "pill_border": "#8088d6",
            "arrow": "#aeb3ff",
            "inset_bg": "#fbfcfc",
            "inset_border": "#838b9c",
            "inset_node_bg": "#eef1f5",
            "inset_node_border": "#55597a",
            "inset_rule": "#cfd5d8",
            "inset_text": "#11132b",
            "inset_muted": "#3c405c",
            "inset_accent": "#2f35a6",
            "inset_highlight": "#d0306b",
        },
        "dark": {
            "bg_top": "#161a44",
            "bg_bottom": "#111436",
            "border": "#666dc7",
            "title": "#f6f6ff",
            "summary": "#c9cdf5",
            "badge_bg": "#24296b",
            "badge_text": "#f6f6ff",
            "badge_border": "#868de3",
            "pill_bg": "#20255e",
            "pill_text": "#f6f6ff",
            "pill_border": "#7a81d6",
            "arrow": "#aeb3ff",
            "inset_bg": "#0e1129",
            "inset_border": "#5c63b5",
            "inset_node_bg": "#191e47",
            "inset_node_border": "#7d84d9",
            "inset_rule": "#383f7d",
            "inset_text": "#f6f6ff",
            "inset_muted": "#c4c7ef",
            "inset_accent": "#aeb3ff",
            "inset_highlight": "#ff7aa8",
        },
    },
    "streaming": {
        "light": {
            "bg_top": "#0b3329",
            "bg_bottom": "#07231c",
            "border": "#266e5c",
            "title": "#f6f6ff",
            "summary": "#ccebe2",
            "badge_bg": "#144f40",
            "badge_text": "#f6f6ff",
            "badge_border": "#5ea894",
            "pill_bg": "#12483a",
            "pill_text": "#f6f6ff",
            "pill_border": "#5aa893",
            "arrow": "#9ae0cc",
            "inset_bg": "#fbfcfc",
            "inset_border": "#68857d",
            "inset_node_bg": "#ebf3f0",
            "inset_node_border": "#266e5c",
            "inset_rule": "#c5d6d0",
            "inset_text": "#11132b",
            "inset_muted": "#2d453f",
            "inset_accent": "#0b5442",
            "inset_highlight": "#8a6400",
        },
        "dark": {
            "bg_top": "#0a2a22",
            "bg_bottom": "#071f19",
            "border": "#3b947c",
            "title": "#f6f6ff",
            "summary": "#bfe6db",
            "badge_bg": "#13473a",
            "badge_text": "#f6f6ff",
            "badge_border": "#5ab59d",
            "pill_bg": "#114034",
            "pill_text": "#f6f6ff",
            "pill_border": "#52ab94",
            "arrow": "#8fe3cc",
            "inset_bg": "#071a15",
            "inset_border": "#388a74",
            "inset_node_bg": "#0f2e26",
            "inset_node_border": "#52b399",
            "inset_rule": "#23574a",
            "inset_text": "#f6f6ff",
            "inset_muted": "#b8ded4",
            "inset_accent": "#7de3c7",
            "inset_highlight": "#f6d35b",
        },
    },
    "ledgerlens": {
        "light": {
            "bg_top": "#2c1650",
            "bg_bottom": "#1e0e38",
            "border": "#6640a3",
            "title": "#f6f6ff",
            "summary": "#e3d7fb",
            "badge_bg": "#422575",
            "badge_text": "#f6f6ff",
            "badge_border": "#9b7bd6",
            "pill_bg": "#3c216b",
            "pill_text": "#f6f6ff",
            "pill_border": "#9775d4",
            "arrow": "#d0baff",
            "inset_bg": "#fbfcfc",
            "inset_border": "#7b6c94",
            "inset_node_bg": "#f1edf7",
            "inset_node_border": "#5a3d8a",
            "inset_rule": "#d4cce0",
            "inset_text": "#11132b",
            "inset_muted": "#3d2f54",
            "inset_accent": "#4d2b8a",
            "inset_highlight": "#d0306b",
        },
        "dark": {
            "bg_top": "#231240",
            "bg_bottom": "#1a0d30",
            "border": "#8863cc",
            "title": "#f6f6ff",
            "summary": "#ddd0fa",
            "badge_bg": "#351c61",
            "badge_text": "#f6f6ff",
            "badge_border": "#a482e3",
            "pill_bg": "#2f1957",
            "pill_text": "#f6f6ff",
            "pill_border": "#9b78db",
            "arrow": "#cfb8ff",
            "inset_bg": "#150b28",
            "inset_border": "#7b57bd",
            "inset_node_bg": "#241342",
            "inset_node_border": "#a17ee3",
            "inset_rule": "#4a3078",
            "inset_text": "#f6f6ff",
            "inset_muted": "#d5c7f5",
            "inset_accent": "#cbb3ff",
            "inset_highlight": "#ff7aa8",
        },
    },
    "geocrawl": {
        "light": {
            "bg_top": "#0d3842",
            "bg_bottom": "#08262e",
            "border": "#297485",
            "title": "#f6f6ff",
            "summary": "#cbe8ef",
            "badge_bg": "#165361",
            "badge_text": "#f6f6ff",
            "badge_border": "#60a9ba",
            "pill_bg": "#134c59",
            "pill_text": "#f6f6ff",
            "pill_border": "#5da6b8",
            "arrow": "#9ae0f0",
            "inset_bg": "#fbfcfc",
            "inset_border": "#68828a",
            "inset_node_bg": "#ebf3f5",
            "inset_node_border": "#266c7d",
            "inset_rule": "#c5d4d9",
            "inset_text": "#11132b",
            "inset_muted": "#2d4247",
            "inset_accent": "#0e5a6b",
            "inset_highlight": "#d0306b",
        },
        "dark": {
            "bg_top": "#0b2c34",
            "bg_bottom": "#082026",
            "border": "#3f92a6",
            "title": "#f6f6ff",
            "summary": "#c2e3eb",
            "badge_bg": "#134854",
            "badge_text": "#f6f6ff",
            "badge_border": "#62b5c9",
            "pill_bg": "#103f4a",
            "pill_text": "#f6f6ff",
            "pill_border": "#59acc0",
            "arrow": "#93dff0",
            "inset_bg": "#071c22",
            "inset_border": "#3b8799",
            "inset_node_bg": "#0f2f38",
            "inset_node_border": "#54aec2",
            "inset_rule": "#23535e",
            "inset_text": "#f6f6ff",
            "inset_muted": "#bae0e8",
            "inset_accent": "#85dff2",
            "inset_highlight": "#ff7aa8",
        },
    },
}


def _build_contrast_checks() -> list[tuple[str, str, str, float]]:
    checks: list[tuple[str, str, str, float]] = []
    for theme_name, p in PALETTES.items():
        checks.extend(
            [
                (f"hero_{theme_name}.title", p["text_primary"], p["hero_bg"], 4.5),
                (f"hero_{theme_name}.subtitle", p["text_secondary"], p["hero_bg"], 4.5),
                (f"hero_{theme_name}.eyebrow", p["text_tertiary"], p["hero_bg"], 4.5),
                (f"hero_{theme_name}.accent", p["accent"], p["hero_bg"], 4.5),
                (f"hero_{theme_name}.border", p["hero_border"], p["canvas"], 3.0),
                (
                    f"hero_{theme_name}.inset_text",
                    p["text_primary"],
                    p["hero_inset_bg"],
                    4.5,
                ),
                (
                    f"hero_{theme_name}.inset_label",
                    p["text_secondary"],
                    p["hero_inset_bg"],
                    4.5,
                ),
                (
                    f"hero_{theme_name}.mark_passed",
                    p["mark_passed"],
                    p["hero_bg"],
                    3.0,
                ),
                (
                    f"hero_{theme_name}.mark_flagged",
                    p["mark_flagged"],
                    p["hero_bg"],
                    3.0,
                ),
                (
                    f"hero_{theme_name}.mark_queued",
                    p["mark_queued"],
                    p["hero_bg"],
                    3.0,
                ),
                (
                    f"hero_{theme_name}.mark_proposed",
                    p["mark_proposed_ring"],
                    p["hero_bg"],
                    3.0,
                ),
                (
                    f"btn_{theme_name}.primary",
                    p["btn_primary_text"],
                    p["btn_primary_bg"],
                    4.5,
                ),
                (
                    f"btn_{theme_name}.secondary_text",
                    p["btn_secondary_text"],
                    p["btn_secondary_bg"],
                    4.5,
                ),
                (
                    f"btn_{theme_name}.secondary_border",
                    p["btn_secondary_border"],
                    p["canvas"],
                    3.0,
                ),
            ]
        )

    checks.append(
        (
            "hero_light.proposed_ring_vs_fill",
            PALETTES["light"]["mark_proposed_ring"],
            PALETTES["light"]["mark_proposed_fill"],
            3.0,
        )
    )

    for slug, themes in CARD_THEMES.items():
        for theme_name, c in themes.items():
            checks.extend(
                [
                    (f"{slug}_{theme_name}.title", c["title"], c["bg_top"], 4.5),
                    (f"{slug}_{theme_name}.summary", c["summary"], c["bg_top"], 4.5),
                    (
                        f"{slug}_{theme_name}.badge_text",
                        c["badge_text"],
                        c["badge_bg"],
                        4.5,
                    ),
                    (
                        f"{slug}_{theme_name}.pill_text",
                        c["pill_text"],
                        c["pill_bg"],
                        4.5,
                    ),
                    (
                        f"{slug}_{theme_name}.pill_border",
                        c["pill_border"],
                        c["bg_bottom"],
                        3.0,
                    ),
                    (
                        f"{slug}_{theme_name}.card_border",
                        c["border"],
                        PALETTES[theme_name]["canvas"],
                        3.0,
                    ),
                    (
                        f"{slug}_{theme_name}.inset_text",
                        c["inset_text"],
                        c["inset_bg"],
                        4.5,
                    ),
                    (
                        f"{slug}_{theme_name}.inset_muted",
                        c["inset_muted"],
                        c["inset_bg"],
                        4.5,
                    ),
                    (
                        f"{slug}_{theme_name}.inset_node_text",
                        c["inset_text"],
                        c["inset_node_bg"],
                        4.5,
                    ),
                    (
                        f"{slug}_{theme_name}.inset_node_border",
                        c["inset_node_border"],
                        c["inset_bg"],
                        3.0,
                    ),
                    (
                        f"{slug}_{theme_name}.inset_accent",
                        c["inset_accent"],
                        c["inset_bg"],
                        4.5,
                    ),
                ]
            )
    return checks


CONTRAST_CHECKS = _build_contrast_checks()


def esc(value: str) -> str:
    """Escape XML text and attribute values safely."""
    return html.escape(value, quote=True)


def render_well(
    cx: float,
    cy: float,
    r: float,
    state: str,
    palette: dict[str, str],
    clip_id: str,
) -> tuple[str, str]:
    """Return (defs_svg, group_svg) for one Quality Plate well mark."""
    stroke_w = 2.0 if r >= 7.0 else 1.5
    if state == "queued":
        body = (
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" '
            f'fill="none" stroke="{palette["mark_queued"]}" stroke-width="{stroke_w:.1f}" />'
        )
        return "", body
    if state == "flagged":
        d = r * 0.85
        defs = (
            f'<clipPath id="{esc(clip_id)}">'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" />'
            f"</clipPath>"
        )
        hatch = (
            f'<g clip-path="url(#{esc(clip_id)})" stroke="{palette["mark_flagged"]}" '
            f'stroke-width="1.5" stroke-linecap="round">'
            f'<line x1="{cx - d:.1f}" y1="{cy + d:.1f}" x2="{cx + d:.1f}" y2="{cy - d:.1f}" />'
            f'<line x1="{cx - d:.1f}" y1="{cy:.1f}" x2="{cx:.1f}" y2="{cy - d:.1f}" />'
            f'<line x1="{cx:.1f}" y1="{cy + d:.1f}" x2="{cx + d:.1f}" y2="{cy:.1f}" />'
            f"</g>"
        )
        ring = (
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" '
            f'fill="none" stroke="{palette["mark_flagged"]}" stroke-width="{stroke_w:.1f}" />'
        )
        return defs, hatch + ring
    if state == "proposed":
        body = (
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" '
            f'fill="{palette["mark_proposed_fill"]}" '
            f'stroke="{palette["mark_proposed_ring"]}" stroke-width="{stroke_w:.1f}" />'
        )
        return "", body
    if state == "passed":
        body = (
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" '
            f'fill="{palette["mark_passed"]}" />'
        )
        return "", body
    if state == "fixed":
        dot_r = max(2.2, r * 0.38)
        body = (
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" '
            f'fill="none" stroke="{palette["mark_passed"]}" stroke-width="{stroke_w:.1f}" />'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{dot_r:.1f}" '
            f'fill="{palette["mark_passed"]}" />'
        )
        return "", body
    raise ValueError(f"Unknown well state: {state!r}")


def _arrow_right(x1: float, x2: float, y: float, color: str) -> str:
    return (
        f'<line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2 - 5:.1f}" y2="{y:.1f}" '
        f'stroke="{color}" stroke-width="1.6" stroke-linecap="round" />'
        f'<polygon points="{x2:.1f},{y:.1f} {x2 - 6:.1f},{y - 3.5:.1f} {x2 - 6:.1f},{y + 3.5:.1f}" '
        f'fill="{color}" />'
    )


def render_hero(theme: Theme) -> str:
    """Render the 814x210 Quality Plate hero SVG for light or dark mode."""
    p = PALETTES[theme]
    defs_parts = [
        f'<filter id="hero-shadow-{theme}" x="-4%" y="-4%" width="108%" height="116%">'
        f'<feDropShadow dx="0" dy="4" stdDeviation="5" '
        f'flood-color="{p["hero_shadow"]}" flood-opacity="{p["hero_shadow_opacity"]}" />'
        f"</filter>"
    ]
    marks_parts: list[str] = []

    legend_items = [
        (40, "queued", "queued"),
        (112, "flagged", "flagged"),
        (192, "proposed", "proposed"),
        (280, "fixed", "fixed"),
    ]
    for idx, (cx, state, label) in enumerate(legend_items):
        w_def, w_svg = render_well(cx, 173, 5.2, state, p, f"hero-leg-{theme}-{idx}")
        if w_def:
            defs_parts.append(w_def)
        marks_parts.append(w_svg)
        marks_parts.append(
            f'<text x="{cx + 10}" y="177" font-family="{esc(FONT_MONO)}" '
            f'font-size="10.8" fill="{p["text_tertiary"]}">{esc(label)}</text>'
        )

    col_xs = [636, 674, 712, 750]
    plate_rows = [
        ("A", "contracts", ("passed", "passed", "passed", "fixed"), 76),
        ("B", "streams", ("passed", "flagged", "proposed", "fixed"), 104),
        ("C", "checks", ("queued", "flagged", "proposed", "fixed"), 132),
    ]
    for r_idx, (letter, name, states, cy) in enumerate(plate_rows):
        marks_parts.append(
            f'<text x="524" y="{cy + 4}" font-family="{esc(FONT_MONO)}" '
            f'font-size="11" font-weight="700" fill="{p["accent"]}">{letter}</text>'
        )
        marks_parts.append(
            f'<text x="541" y="{cy + 4}" font-family="{esc(FONT_MONO)}" '
            f'font-size="11" fill="{p["text_secondary"]}">{esc(name)}</text>'
        )
        for c_idx, state in enumerate(states):
            w_def, w_svg = render_well(
                col_xs[c_idx],
                cy,
                8.2,
                state,
                p,
                f"hero-well-{theme}-{r_idx}-{c_idx}",
            )
            if w_def:
                defs_parts.append(w_def)
            marks_parts.append(w_svg)

    col_headers = "".join(
        f'<text x="{cx}" y="42" text-anchor="middle" font-family="{esc(FONT_MONO)}" '
        f'font-size="10.5" font-weight="700" fill="{p["text_tertiary"]}">{idx}</text>'
        for idx, cx in enumerate(col_xs, start=1)
    )

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 814 210" '
        f'width="814" height="210" role="img">\n'
        f"  <title>Yassine Ouzaina, Data Engineer in Paris: Open-source data pipelines, "
        f"quality contracts, and transaction-safe systems.</title>\n"
        f"  <defs>\n    "
        + "\n    ".join(defs_parts)
        + "\n  </defs>\n"
        f'  <rect x="6" y="4" width="802" height="196" rx="16" '
        f'fill="{p["hero_bg"]}" stroke="{p["hero_border"]}" stroke-width="1.5" '
        f'filter="url(#hero-shadow-{theme})" />\n'
        f'  <text x="34" y="42" font-family="{esc(FONT_MONO)}" font-size="11.5" '
        f'font-weight="700" letter-spacing="1.0" fill="{p["accent"]}">'
        f"OPEN-SOURCE DATA ENGINEERING · PARIS</text>\n"
        f'  <text x="34" y="88" font-family="{esc(FONT_SANS)}" font-size="38" '
        f'font-weight="800" letter-spacing="-0.8" fill="{p["text_primary"]}">'
        f"Yassine Ouzaina</text>\n"
        f'  <text x="34" y="119" font-family="{esc(FONT_SANS)}" font-size="16.5" '
        f'font-weight="600" fill="{p["text_secondary"]}">Data Engineer</text>\n'
        f'  <text x="34" y="145" font-family="{esc(FONT_SANS)}" font-size="13.8" '
        f'fill="{p["text_secondary"]}">'
        f"Data pipelines, quality contracts, and transaction-safe systems.</text>\n"
        f'  <rect x="508" y="22" width="276" height="160" rx="12" '
        f'fill="{p["hero_inset_bg"]}" stroke="{p["hero_inset_border"]}" stroke-width="1.2" />\n'
        f'  <text x="524" y="42" font-family="{esc(FONT_MONO)}" font-size="10.2" '
        f'font-weight="700" letter-spacing="0.8" fill="{p["text_tertiary"]}">'
        f"QUALITY PLATE</text>\n"
        f"  {col_headers}\n"
        f'  <line x1="524" y1="53" x2="768" y2="53" stroke="{p["hero_rule"]}" stroke-width="1" />\n'
        + "\n  ".join(marks_parts)
        + f'\n  <line x1="524" y1="152" x2="768" y2="152" stroke="{p["hero_rule"]}" stroke-width="1" />\n'
        f'  <text x="524" y="170" font-family="{esc(FONT_MONO)}" font-size="10.2" '
        f'font-weight="600" fill="{p["text_tertiary"]}">4 PUBLIC SYSTEMS</text>\n'
        f'  <text x="768" y="170" text-anchor="end" font-family="{esc(FONT_SANS)}" '
        f'font-size="11.5" font-weight="700" font-style="italic" fill="{p["accent"]}">'
        f"OK, Y.O.</text>\n"
        f"</svg>\n"
    )


def _diagram_airflow(theme: Theme, c: dict[str, str]) -> tuple[str, str]:
    p = PALETTES[theme]
    defs: list[str] = []
    parts: list[str] = []
    steps = [
        (64, "flagged", "Check"),
        (155, "proposed", "Allowlist"),
        (246, "passed", "HITL"),
        (337, "fixed", "Apply"),
    ]
    for i in range(len(steps) - 1):
        parts.append(_arrow_right(steps[i][0] + 18, steps[i + 1][0] - 18, 82, c["inset_accent"]))

    for idx, (cx, state, label) in enumerate(steps):
        w_def, w_svg = render_well(cx, 82, 12.5, state, p, f"af-well-{theme}-{idx}")
        if w_def:
            defs.append(w_def)
        parts.append(w_svg)
        parts.append(
            f'<text x="{cx}" y="112" text-anchor="middle" font-family="{esc(FONT_MONO)}" '
            f'font-size="10.5" font-weight="600" fill="{c["inset_text"]}">{esc(label)}</text>'
        )

    parts.append(
        f'<line x1="32" y1="124" x2="370" y2="124" stroke="{c["inset_rule"]}" stroke-width="1" />'
    )
    parts.append(
        f'<text x="201" y="141" text-anchor="middle" font-family="{esc(FONT_MONO)}" '
        f'font-size="10.5" fill="{c["inset_muted"]}">'
        f"SERIALIZABLE recheck · model never writes SQL</text>"
    )
    return "\n    ".join(defs), "\n  ".join(parts)


def _diagram_streaming(theme: Theme, c: dict[str, str]) -> tuple[str, str]:
    parts = [
        f'<rect x="25" y="61" width="58" height="48" rx="8" fill="{c["inset_node_bg"]}" '
        f'stroke="{c["inset_node_border"]}" stroke-width="1.2" />',
        f'<text x="54" y="83" text-anchor="middle" font-family="{esc(FONT_SANS)}" '
        f'font-size="12" font-weight="700" fill="{c["inset_text"]}">Kafka</text>',
        f'<text x="54" y="99" text-anchor="middle" font-family="{esc(FONT_MONO)}" '
        f'font-size="9.5" fill="{c["inset_muted"]}">events</text>',
        _arrow_right(85, 97, 85, c["inset_accent"]),
        f'<rect x="99" y="54" width="186" height="60" rx="8" fill="{c["inset_bg"]}" '
        f'stroke="{c["inset_accent"]}" stroke-width="1.5" stroke-dasharray="4 3" />',
        f'<text x="192" y="70" text-anchor="middle" font-family="{esc(FONT_MONO)}" '
        f'font-size="10" font-weight="700" fill="{c["inset_accent"]}">1 ATOMIC TX</text>',
        f'<rect x="106" y="79" width="46" height="24" rx="5" fill="{c["inset_node_bg"]}" '
        f'stroke="{c["inset_node_border"]}" stroke-width="1" />',
        f'<text x="129" y="95" text-anchor="middle" font-family="{esc(FONT_MONO)}" '
        f'font-size="10" fill="{c["inset_text"]}">facts</text>',
        f'<rect x="157" y="79" width="70" height="24" rx="5" fill="{c["inset_node_bg"]}" '
        f'stroke="{c["inset_node_border"]}" stroke-width="1" />',
        f'<text x="192" y="95" text-anchor="middle" font-family="{esc(FONT_MONO)}" '
        f'font-size="10" fill="{c["inset_text"]}">outcomes</text>',
        f'<rect x="232" y="79" width="46" height="24" rx="5" fill="{c["inset_node_bg"]}" '
        f'stroke="{c["inset_node_border"]}" stroke-width="1" />',
        f'<text x="255" y="95" text-anchor="middle" font-family="{esc(FONT_MONO)}" '
        f'font-size="10" fill="{c["inset_text"]}">offset</text>',
        _arrow_right(287, 299, 85, c["inset_accent"]),
        f'<rect x="301" y="61" width="76" height="48" rx="8" fill="{c["inset_node_bg"]}" '
        f'stroke="{c["inset_node_border"]}" stroke-width="1.2" />',
        f'<text x="339" y="83" text-anchor="middle" font-family="{esc(FONT_SANS)}" '
        f'font-size="11.5" font-weight="700" fill="{c["inset_text"]}">PostgreSQL</text>',
        f'<text x="339" y="99" text-anchor="middle" font-family="{esc(FONT_MONO)}" '
        f'font-size="9.5" fill="{c["inset_muted"]}">daily rollup</text>',
        f'<line x1="25" y1="124" x2="377" y2="124" stroke="{c["inset_rule"]}" stroke-width="1" />',
        f'<text x="201" y="141" text-anchor="middle" font-family="{esc(FONT_MONO)}" '
        f'font-size="10.5" fill="{c["inset_muted"]}">2,004 events/s · 49.7k backfill/s</text>',
    ]
    return "", "\n  ".join(parts)


def _diagram_ledgerlens(theme: Theme, c: dict[str, str]) -> tuple[str, str]:
    stages = [
        (39, "Upload", c["inset_node_border"]),
        (123, "Check", c["inset_highlight"]),
        (207, "Revise", c["inset_node_border"]),
        (291, "Resolve", c["inset_accent"]),
    ]
    roles = ["ingest", "checker", "reviewer", "audit"]
    parts: list[str] = []

    for i, (x, label, stroke_color) in enumerate(stages):
        cx = x + 36
        parts.append(
            f'<rect x="{x}" y="56" width="72" height="25" rx="6" '
            f'fill="{c["inset_node_bg"]}" stroke="{stroke_color}" stroke-width="1.3" />'
        )
        parts.append(
            f'<text x="{cx}" y="72" text-anchor="middle" font-family="{esc(FONT_SANS)}" '
            f'font-size="11" font-weight="700" fill="{c["inset_text"]}">{esc(label)}</text>'
        )
        if i < len(stages) - 1:
            parts.append(_arrow_right(x + 73, x + 83, 68.5, c["inset_accent"]))

        parts.append(
            f'<line x1="{cx}" y1="81" x2="{cx}" y2="91" '
            f'stroke="{c["inset_node_border"]}" stroke-width="1.5" />'
        )
        parts.append(
            f'<rect x="{x}" y="91" width="72" height="22" rx="5" '
            f'fill="{c["inset_bg"]}" stroke="{c["inset_node_border"]}" stroke-width="1" />'
        )
        parts.append(
            f'<text x="{cx}" y="106" text-anchor="middle" font-family="{esc(FONT_MONO)}" '
            f'font-size="10" fill="{c["inset_muted"]}">{esc(roles[i])}</text>'
        )

    parts.append(
        f'<line x1="39" y1="124" x2="363" y2="124" stroke="{c["inset_rule"]}" stroke-width="1" />'
    )
    parts.append(
        f'<text x="201" y="141" text-anchor="middle" font-family="{esc(FONT_MONO)}" '
        f'font-size="10.5" fill="{c["inset_muted"]}">'
        f"4 DB roles · RLS · advisory locks · replay</text>"
    )
    return "", "\n  ".join(parts)


def _diagram_geocrawl(theme: Theme, c: dict[str, str]) -> tuple[str, str]:
    parts = [
        f'<rect x="26" y="57" width="52" height="54" rx="7" fill="{c["inset_node_bg"]}" '
        f'stroke="{c["inset_node_border"]}" stroke-width="1.2" />',
        f'<text x="35" y="72" font-family="{esc(FONT_MONO)}" font-size="10" '
        f'font-weight="700" fill="{c["inset_text"]}">T0</text>',
        f'<rect x="35" y="79" width="34" height="4" rx="2" fill="{c["inset_node_border"]}" />',
        f'<rect x="35" y="88" width="26" height="4" rx="2" fill="{c["inset_node_border"]}" />',
        f'<rect x="35" y="97" width="30" height="4" rx="2" fill="{c["inset_node_border"]}" />',
        f'<rect x="86" y="57" width="52" height="54" rx="7" fill="{c["inset_node_bg"]}" '
        f'stroke="{c["inset_highlight"]}" stroke-width="1.3" />',
        f'<text x="95" y="72" font-family="{esc(FONT_MONO)}" font-size="10" '
        f'font-weight="700" fill="{c["inset_text"]}">T1</text>',
        f'<rect x="95" y="79" width="34" height="4" rx="2" fill="{c["inset_node_border"]}" />',
        f'<rect x="95" y="88" width="32" height="4" rx="2" fill="{c["inset_highlight"]}" />',
        f'<rect x="95" y="97" width="24" height="4" rx="2" fill="{c["inset_highlight"]}" />',
        _arrow_right(142, 158, 84, c["inset_accent"]),
        f'<rect x="160" y="60" width="94" height="48" rx="8" fill="{c["inset_node_bg"]}" '
        f'stroke="{c["inset_node_border"]}" stroke-width="1.2" />',
        f'<text x="207" y="81" text-anchor="middle" font-family="{esc(FONT_SANS)}" '
        f'font-size="12" font-weight="700" fill="{c["inset_text"]}">DuckDB</text>',
        f'<text x="207" y="97" text-anchor="middle" font-family="{esc(FONT_MONO)}" '
        f'font-size="9.5" fill="{c["inset_muted"]}">3-word diff</text>',
        _arrow_right(258, 274, 84, c["inset_accent"]),
        f'<rect x="276" y="60" width="98" height="48" rx="8" fill="{c["inset_node_bg"]}" '
        f'stroke="{c["inset_accent"]}" stroke-width="1.3" />',
        f'<text x="325" y="81" text-anchor="middle" font-family="{esc(FONT_MONO)}" '
        f'font-size="11.5" font-weight="700" fill="{c["inset_text"]}">SHA-256</text>',
        f'<text x="325" y="97" text-anchor="middle" font-family="{esc(FONT_MONO)}" '
        f'font-size="9.5" fill="{c["inset_muted"]}">manifest</text>',
        f'<line x1="26" y1="124" x2="376" y2="124" stroke="{c["inset_rule"]}" stroke-width="1" />',
        f'<text x="201" y="141" text-anchor="middle" font-family="{esc(FONT_MONO)}" '
        f'font-size="10.5" fill="{c["inset_muted"]}">'
        f"13 pages · 1,694 new words · live explorer</text>",
    ]
    return "", "\n  ".join(parts)


CARD_SPECS = [
    {
        "slug": "airflow",
        "filename_key": "card-airflow",
        "title": "airflow-dq-agent",
        "badge": "01 · REMEDIATION",
        "line1": "Airflow 3 data-quality engine with allow-listed fixes",
        "line2": "and human approval before any warehouse write.",
        "pills": ["Python", "Airflow 3", "Polars", "PostgreSQL"],
        "diagram": _diagram_airflow,
    },
    {
        "slug": "streaming",
        "filename_key": "card-streaming",
        "title": "api-usage-streaming",
        "badge": "02 · STREAMING",
        "line1": "Kafka-to-PostgreSQL pipeline committing accepted",
        "line2": "facts, outcomes, and next offset in one atomic tx.",
        "pills": ["Python", "Kafka", "PostgreSQL"],
        "diagram": _diagram_streaming,
    },
    {
        "slug": "ledgerlens",
        "filename_key": "card-ledgerlens",
        "title": "LedgerLens",
        "badge": "03 · WORKBENCH",
        "line1": "FastAPI and PostgreSQL 16 invoice triage workbench",
        "line2": "with version-checked resolution and offline replay.",
        "pills": ["FastAPI", "PostgreSQL 16", "RLS"],
        "diagram": _diagram_ledgerlens,
    },
    {
        "slug": "geocrawl",
        "filename_key": "card-geocrawl",
        "title": "geocrawl",
        "badge": "04 · PROVENANCE",
        "line1": "Crawl-freshness pipeline comparing web archives",
        "line2": "with visible-prose diffing and manifest provenance.",
        "pills": ["Python", "DuckDB", "SHA-256"],
        "diagram": _diagram_geocrawl,
    },
]


def render_card(spec: dict[str, object], theme: Theme) -> str:
    """Render one 402x252 clickable project card SVG."""
    slug = str(spec["slug"])
    title = str(spec["title"])
    badge = str(spec["badge"])
    line1 = str(spec["line1"])
    line2 = str(spec["line2"])
    pills = list(spec["pills"])  # type: ignore[arg-type]
    diagram_fn = spec["diagram"]  # type: ignore[assignment]

    p = PALETTES[theme]
    c = CARD_THEMES[slug][theme]
    diag_defs, diag_body = diagram_fn(theme, c)

    badge_width = max(108, len(badge) * 7 + 20)
    badge_x = 384 - badge_width

    pill_parts: list[str] = []
    px = 20
    for pill in pills:
        pw = max(44, len(pill) * 7 + 16)
        pill_parts.append(
            f'<rect x="{px}" y="209" width="{pw}" height="22" rx="6" '
            f'fill="{c["pill_bg"]}" stroke="{c["pill_border"]}" stroke-width="1" />'
        )
        pill_parts.append(
            f'<text x="{px + pw / 2:.1f}" y="223.5" text-anchor="middle" '
            f'font-family="{esc(FONT_MONO)}" font-size="10.5" font-weight="600" '
            f'fill="{c["pill_text"]}">{esc(pill)}</text>'
        )
        px += pw + 7

    defs_block = (
        f'<linearGradient id="card-grad-{slug}-{theme}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{c["bg_top"]}" />'
        f'<stop offset="100%" stop-color="{c["bg_bottom"]}" />'
        f"</linearGradient>"
        f'<filter id="card-shadow-{slug}-{theme}" x="-4%" y="-4%" width="108%" height="114%">'
        f'<feDropShadow dx="0" dy="4" stdDeviation="4" '
        f'flood-color="{p["hero_shadow"]}" flood-opacity="{p["hero_shadow_opacity"]}" />'
        f"</filter>"
    )
    if diag_defs:
        defs_block += "\n    " + diag_defs

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 402 252" '
        f'width="402" height="252" role="img">\n'
        f"  <title>{esc(title)}: {esc(line1)} {esc(line2)}</title>\n"
        f"  <defs>\n    {defs_block}\n  </defs>\n"
        f'  <rect x="4" y="4" width="394" height="240" rx="16" '
        f'fill="url(#card-grad-{slug}-{theme})" stroke="{c["border"]}" stroke-width="1.5" '
        f'filter="url(#card-shadow-{slug}-{theme})" />\n'
        f'  <text x="20" y="31" font-family="{esc(FONT_SANS)}" font-size="18" '
        f'font-weight="700" fill="{c["title"]}">{esc(title)}</text>\n'
        f'  <rect x="{badge_x}" y="14" width="{badge_width}" height="22" rx="11" '
        f'fill="{c["badge_bg"]}" stroke="{c["badge_border"]}" stroke-width="1" />\n'
        f'  <text x="{badge_x + badge_width / 2:.1f}" y="28.5" text-anchor="middle" '
        f'font-family="{esc(FONT_MONO)}" font-size="9.8" font-weight="700" '
        f'fill="{c["badge_text"]}">{esc(badge)}</text>\n'
        f'  <rect x="18" y="46" width="366" height="106" rx="10" '
        f'fill="{c["inset_bg"]}" stroke="{c["inset_border"]}" stroke-width="1.2" />\n'
        f"  {diag_body}\n"
        f'  <text x="20" y="174" font-family="{esc(FONT_SANS)}" font-size="12.5" '
        f'fill="{c["summary"]}">{esc(line1)}</text>\n'
        f'  <text x="20" y="192" font-family="{esc(FONT_SANS)}" font-size="12.5" '
        f'fill="{c["summary"]}">{esc(line2)}</text>\n'
        + "  "
        + "\n  ".join(pill_parts)
        + f'\n  <text x="380" y="224" text-anchor="end" font-family="{esc(FONT_MONO)}" '
        f'font-size="14" font-weight="700" fill="{c["arrow"]}">-&gt;</text>\n'
        f"</svg>\n"
    )


def render_button(
    key: str,
    width: int,
    label: str,
    theme: Theme,
    primary: bool,
    mono: bool = False,
) -> str:
    """Render one 40px-tall footer action pill SVG."""
    p = PALETTES[theme]
    bg = p["btn_primary_bg"] if primary else p["btn_secondary_bg"]
    fg = p["btn_primary_text"] if primary else p["btn_secondary_text"]
    border = p["btn_primary_border"] if primary else p["btn_secondary_border"]
    font = FONT_MONO if mono else FONT_SANS
    font_size = "12" if mono else "12.5"
    font_weight = "700" if primary else "600"

    icon_svg = ""
    text_x = width / 2.0
    if primary:
        icon_svg = (
            f'  <circle cx="23" cy="20" r="6" fill="none" stroke="{fg}" stroke-width="1.6" />\n'
            f'  <circle cx="23" cy="20" r="2.2" fill="{fg}" />\n'
        )
        text_x = (width + 16) / 2.0

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 40" '
        f'width="{width}" height="40" role="img">\n'
        f"  <title>{esc(label)}</title>\n"
        f'  <rect x="2" y="2" width="{width - 4}" height="36" rx="18" '
        f'fill="{bg}" stroke="{border}" stroke-width="1.5" />\n'
        f"{icon_svg}"
        f'  <text x="{text_x:.1f}" y="24" text-anchor="middle" font-family="{esc(font)}" '
        f'font-size="{font_size}" font-weight="{font_weight}" fill="{fg}">{esc(label)}</text>\n'
        f"</svg>\n"
    )


def render_all() -> dict[str, str]:
    """Return mapping of asset filename -> deterministic SVG source."""
    assets: dict[str, str] = {}
    for theme in ("light", "dark"):
        t: Theme = theme
        assets[f"hero-{t}.svg"] = render_hero(t)
        for spec in CARD_SPECS:
            assets[f'{spec["filename_key"]}-{t}.svg'] = render_card(spec, t)
        assets[f"btn-portfolio-{t}.svg"] = render_button(
            "portfolio", 248, "Portfolio & CV · youzaina.fr", t, primary=True
        )
        assets[f"btn-linkedin-{t}.svg"] = render_button(
            "linkedin", 128, "LinkedIn", t, primary=False
        )
        assets[f"btn-email-{t}.svg"] = render_button(
            "email", 188, "work@youzaina.fr", t, primary=False, mono=True
        )
    return assets


def write_all(assets_dir: Path) -> list[Path]:
    """Write all generated SVGs to assets_dir."""
    assets_dir.mkdir(parents=True, exist_ok=True)
    rendered = render_all()
    written: list[Path] = []
    for filename, content in rendered.items():
        path = assets_dir / filename
        path.write_text(content, encoding="utf-8")
        written.append(path)
    return written


def check_all(assets_dir: Path) -> list[str]:
    """Return list of missing or mismatched assets in assets_dir."""
    rendered = render_all()
    errors: list[str] = []
    for filename, expected in rendered.items():
        path = assets_dir / filename
        if not path.is_file():
            errors.append(f"Missing asset: {path}")
            continue
        actual = path.read_text(encoding="utf-8")
        if actual != expected:
            errors.append(f"Out-of-date asset: {path}")
    existing = {p.name for p in assets_dir.glob("*.svg")} if assets_dir.exists() else set()
    for extra in sorted(existing - set(rendered.keys())):
        errors.append(f"Unexpected extra SVG: {assets_dir / extra}")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify that assets/ matches generated SVG output without writing files.",
    )
    args = parser.parse_args(argv)

    repo_root = Path(__file__).resolve().parent.parent
    assets_dir = repo_root / "assets"

    if args.check:
        errors = check_all(assets_dir)
        if errors:
            for err in errors:
                print(err, file=sys.stderr)
            return 1
        print(f"{len(render_all())} assets verified")
        return 0

    written = write_all(assets_dir)
    print(f"Generated {len(written)} assets in {assets_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
