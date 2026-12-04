#!/usr/bin/env python3
"""Generate light and dark minimal monochrome hero SVGs for the GitHub profile README."""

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
        "title": "#1f2328",
        "tagline": "#4b535d",
        "meta": "#57606a",
        "rule": "#d0d7de",
        "connector": "#c5ccd3",
        "mark_queued": "#656d76",
        "mark_flagged": "#57606a",
        "mark_passed": "#32383f",
        "mark_fixed": "#1f2328",
    },
    "dark": {
        "canvas": "#0d1117",
        "title": "#f0f6fc",
        "tagline": "#b1bac4",
        "meta": "#8b949e",
        "rule": "#30363d",
        "connector": "#3b434b",
        "mark_queued": "#8b949e",
        "mark_flagged": "#9ea7b3",
        "mark_passed": "#c9d1d9",
        "mark_fixed": "#f0f6fc",
    },
}


def _build_contrast_checks() -> list[tuple[str, str, str, float]]:
    checks: list[tuple[str, str, str, float]] = []
    for theme_name, p in PALETTES.items():
        canvas = p["canvas"]
        checks.extend(
            [
                (f"hero_{theme_name}.title", p["title"], canvas, 4.5),
                (f"hero_{theme_name}.tagline", p["tagline"], canvas, 4.5),
                (f"hero_{theme_name}.meta", p["meta"], canvas, 4.5),
                (f"hero_{theme_name}.mark_queued", p["mark_queued"], canvas, 3.0),
                (f"hero_{theme_name}.mark_flagged", p["mark_flagged"], canvas, 3.0),
                (f"hero_{theme_name}.mark_passed", p["mark_passed"], canvas, 3.0),
                (f"hero_{theme_name}.mark_fixed", p["mark_fixed"], canvas, 3.0),
            ]
        )
    return checks


CONTRAST_CHECKS = _build_contrast_checks()


def esc(value: str) -> str:
    """Escape XML text and attribute values safely."""
    return html.escape(value, quote=True)


def render_marks(theme: Theme, p: dict[str, str]) -> tuple[str, str]:
    """Return (defs_svg, group_svg) for the top monochrome state progression."""
    cy = 24.0
    r = 6.5
    d = r * 0.85
    clip_id = f"hero-flag-clip-{theme}"

    defs = (
        f'<clipPath id="{esc(clip_id)}">'
        f'<circle cx="270.0" cy="{cy:.1f}" r="{r:.1f}" />'
        f"</clipPath>"
    )

    connectors = "\n  ".join(
        f'<line x1="{x1:.1f}" y1="{cy:.1f}" x2="{x2:.1f}" y2="{cy:.1f}" '
        f'stroke="{p["connector"]}" stroke-width="1.2" stroke-linecap="round" />'
        for x1, x2 in ((239.5, 260.5), (279.5, 300.5), (319.5, 340.5))
    )

    queued = (
        f'<circle cx="230.0" cy="{cy:.1f}" r="{r:.1f}" '
        f'fill="none" stroke="{p["mark_queued"]}" stroke-width="1.6" />'
    )
    flagged = (
        f'<g clip-path="url(#{esc(clip_id)})" stroke="{p["mark_flagged"]}" '
        f'stroke-width="1.4" stroke-linecap="round">'
        f'<line x1="{270.0 - d:.1f}" y1="{cy + d:.1f}" x2="{270.0 + d:.1f}" y2="{cy - d:.1f}" />'
        f'<line x1="{270.0 - d:.1f}" y1="{cy:.1f}" x2="270.0" y2="{cy - d:.1f}" />'
        f'<line x1="270.0" y1="{cy + d:.1f}" x2="{270.0 + d:.1f}" y2="{cy:.1f}" />'
        f"</g>\n  "
        f'<circle cx="270.0" cy="{cy:.1f}" r="{r:.1f}" '
        f'fill="none" stroke="{p["mark_flagged"]}" stroke-width="1.6" />'
    )
    passed = f'<circle cx="310.0" cy="{cy:.1f}" r="{r:.1f}" fill="{p["mark_passed"]}" />'
    fixed = (
        f'<circle cx="350.0" cy="{cy:.1f}" r="{r:.1f}" '
        f'fill="none" stroke="{p["mark_fixed"]}" stroke-width="1.8" />\n  '
        f'<circle cx="350.0" cy="{cy:.1f}" r="2.4" fill="{p["mark_fixed"]}" />'
    )

    body = "\n  ".join([connectors, queued, flagged, passed, fixed])
    return defs, body


def render_hero(theme: Theme) -> str:
    """Render the 580x168 minimal monochrome hero SVG for light or dark mode."""
    p = PALETTES[theme]
    mark_defs, mark_body = render_marks(theme, p)

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 168" '
        f'width="580" height="168" role="img">\n'
        f"  <title>Yassine Ouzaina, Data Engineer in Paris: "
        f"Data pipelines that fail loud, commit clean, and leave receipts.</title>\n"
        f"  <defs>\n    {mark_defs}\n  </defs>\n"
        f"  {mark_body}\n"
        f'  <text x="290" y="80" text-anchor="middle" font-family="{esc(FONT_SANS)}" '
        f'font-size="38" font-weight="800" letter-spacing="-1.0" fill="{p["title"]}">'
        f"Yassine Ouzaina</text>\n"
        f'  <text x="290" y="114" text-anchor="middle" font-family="{esc(FONT_SANS)}" '
        f'font-size="16" font-weight="400" fill="{p["tagline"]}">'
        f"Data pipelines that fail loud, commit clean, and leave receipts.</text>\n"
        f'  <text x="290" y="142" text-anchor="middle" font-family="{esc(FONT_MONO)}" '
        f'font-size="11.5" font-weight="600" letter-spacing="1.6" fill="{p["meta"]}">'
        f"DATA ENGINEER · PARIS</text>\n"
        f'  <line x1="258" y1="162" x2="322" y2="162" stroke="{p["rule"]}" stroke-width="1" />\n'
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
