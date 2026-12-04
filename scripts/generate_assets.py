#!/usr/bin/env python3
"""Generate light and dark Quality Plate hero SVGs for the GitHub profile README."""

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
        "plate_top": "#ffffff",
        "plate_bottom": "#f6f8f7",
        "plate_check_surface": "#f6f8f7",
        "plate_border": "#c5cdd2",
        "hero_shadow": "#11132b",
        "hero_shadow_opacity": "0.07",
        "wordmark": "#2f35a6",
        "text_primary": "#11132b",
        "text_secondary": "#3c405c",
        "text_tertiary": "#55597a",
        "strip_bg": "#1b1f5e",
        "strip_rule": "#1b1f5e",
        "strip_stack": "#f0f2ff",
        "strip_location": "#c4c7ef",
        "mark_passed": "#2f35a6",
        "mark_flagged": "#d0306b",
        "mark_queued": "#55597a",
        "mark_proposed_fill": "#f6d35b",
        "mark_proposed_ring": "#8a6400",
    },
    "dark": {
        "plate_top": "#181d33",
        "plate_bottom": "#121626",
        "plate_check_surface": "#181d33",
        "plate_border": "#3a4173",
        "hero_shadow": "#000000",
        "hero_shadow_opacity": "0.38",
        "wordmark": "#aeb3ff",
        "text_primary": "#f6f6ff",
        "text_secondary": "#c4c7ef",
        "text_tertiary": "#a3a8d9",
        "strip_bg": "#23286e",
        "strip_rule": "#3e4596",
        "strip_stack": "#f6f6ff",
        "strip_location": "#c4c7ef",
        "mark_passed": "#aeb3ff",
        "mark_flagged": "#ff7aa8",
        "mark_queued": "#9ea3d4",
        "mark_proposed_fill": "#f6d35b",
        "mark_proposed_ring": "#f6d35b",
    },
}


def _build_contrast_checks() -> list[tuple[str, str, str, float]]:
    checks: list[tuple[str, str, str, float]] = []
    for theme_name, p in PALETTES.items():
        surface = p["plate_check_surface"]
        strip_bg = p["strip_bg"]
        checks.extend(
            [
                (f"hero_{theme_name}.wordmark", p["wordmark"], surface, 4.5),
                (f"hero_{theme_name}.title", p["text_primary"], surface, 4.5),
                (f"hero_{theme_name}.subtitle", p["text_secondary"], surface, 4.5),
                (f"hero_{theme_name}.tagline", p["text_tertiary"], surface, 4.5),
                (f"hero_{theme_name}.strip_stack", p["strip_stack"], strip_bg, 4.5),
                (f"hero_{theme_name}.strip_location", p["strip_location"], strip_bg, 4.5),
                (f"hero_{theme_name}.mark_passed", p["mark_passed"], surface, 3.0),
                (f"hero_{theme_name}.mark_flagged", p["mark_flagged"], surface, 3.0),
                (f"hero_{theme_name}.mark_queued", p["mark_queued"], surface, 3.0),
                (f"hero_{theme_name}.mark_proposed", p["mark_proposed_ring"], surface, 3.0),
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
    stroke_w = 1.9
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
        dot_r = max(2.2, r * 0.36)
        body = (
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" '
            f'fill="none" stroke="{palette["mark_passed"]}" stroke-width="{stroke_w:.1f}" />'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{dot_r:.1f}" '
            f'fill="{palette["mark_passed"]}" />'
        )
        return "", body
    raise ValueError(f"Unknown well state: {state!r}")


def render_hero(theme: Theme) -> str:
    """Render the 814x232 Quality Plate hero SVG for light or dark mode."""
    p = PALETTES[theme]
    defs_parts = [
        f'<linearGradient id="plate-grad-{theme}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{p["plate_top"]}" />'
        f'<stop offset="100%" stop-color="{p["plate_bottom"]}" />'
        f"</linearGradient>",
        f'<clipPath id="plate-clip-{theme}">'
        f'<rect x="8" y="6" width="798" height="212" rx="16" />'
        f"</clipPath>",
        f'<filter id="hero-shadow-{theme}" x="-5%" y="-5%" width="110%" height="120%">'
        f'<feDropShadow dx="0" dy="5" stdDeviation="6" '
        f'flood-color="{p["hero_shadow"]}" flood-opacity="{p["hero_shadow_opacity"]}" />'
        f"</filter>",
    ]

    well_parts: list[str] = []
    wells = [
        (689.0, "queued"),
        (715.0, "flagged"),
        (741.0, "proposed"),
        (767.0, "fixed"),
    ]
    for idx, (cx, state) in enumerate(wells):
        w_def, w_svg = render_well(cx, 36.0, 8.5, state, p, f"hero-well-{theme}-{idx}")
        if w_def:
            defs_parts.append(w_def)
        well_parts.append(w_svg)

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 814 232" '
        f'width="814" height="232" role="img">\n'
        f"  <title>Yassine Ouzaina, Data Engineer in Paris: open-source data pipelines, "
        f"quality contracts, and transaction-safe systems.</title>\n"
        f"  <defs>\n    "
        + "\n    ".join(defs_parts)
        + "\n  </defs>\n"
        f'  <rect x="8" y="6" width="798" height="212" rx="16" '
        f'fill="{p["plate_bottom"]}" filter="url(#hero-shadow-{theme})" />\n'
        f'  <g clip-path="url(#plate-clip-{theme})">\n'
        f'    <rect x="8" y="6" width="798" height="212" fill="url(#plate-grad-{theme})" />\n'
        f'    <rect x="8" y="180" width="798" height="38" fill="{p["strip_bg"]}" />\n'
        f'    <line x1="8" y1="180" x2="806" y2="180" stroke="{p["strip_rule"]}" stroke-width="1" />\n'
        f"  </g>\n"
        f'  <rect x="8" y="6" width="798" height="212" rx="16" '
        f'fill="none" stroke="{p["plate_border"]}" stroke-width="1.2" />\n'
        f'  <text x="38" y="40" font-family="{esc(FONT_MONO)}" font-size="12.5" '
        f'font-weight="700" fill="{p["wordmark"]}">youzaina.fr</text>\n'
        + "  "
        + "\n  ".join(well_parts)
        + f'\n  <text x="38" y="102" font-family="{esc(FONT_SANS)}" font-size="38" '
        f'font-weight="800" letter-spacing="-0.9" fill="{p["text_primary"]}">'
        f"Yassine Ouzaina</text>\n"
        f'  <text x="38" y="130" font-family="{esc(FONT_SANS)}" font-size="16" '
        f'font-weight="600" fill="{p["text_secondary"]}">Data Engineer</text>\n'
        f'  <text x="38" y="156" font-family="{esc(FONT_SANS)}" font-size="14" '
        f'font-weight="400" fill="{p["text_tertiary"]}">'
        f"Open-source data pipelines, quality contracts, and transaction-safe systems.</text>\n"
        f'  <text x="38" y="203" font-family="{esc(FONT_MONO)}" font-size="11.5" '
        f'font-weight="500" fill="{p["strip_stack"]}">'
        f"Python · SQL · Airflow · Kafka · Polars · DuckDB · PostgreSQL</text>\n"
        f'  <text x="776" y="203" text-anchor="end" font-family="{esc(FONT_MONO)}" '
        f'font-size="11.5" font-weight="600" fill="{p["strip_location"]}">Paris</text>\n'
        f"</svg>\n"
    )


def render_all() -> dict[str, str]:
    """Return mapping of asset filename -> deterministic SVG source."""
    return {
        "hero-light.svg": render_hero("light"),
        "hero-dark.svg": render_hero("dark"),
    }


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
