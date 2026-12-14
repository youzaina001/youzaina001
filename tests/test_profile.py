"""Validation tests for the GitHub profile landing page and SVG assets."""

from __future__ import annotations

import re
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = REPO_ROOT / "assets"
SCRIPTS_DIR = REPO_ROOT / "scripts"
README_PATH = REPO_ROOT / "README.md"

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

EXPECTED_ASSETS = {
    "hero-light.svg",
    "hero-dark.svg",
}

FORBIDDEN_TERMS = (
    "owkin",
    "re:mind",
    "eviden",
    "enseirb",
    "astronomer",
    "experience",
    "education",
)

REQUIRED_LINKS = (
    "https://youzaina.fr",
    "https://www.linkedin.com/in/youzaina001/",
    "mailto:work@youzaina.fr",
)


def _srgb_channel(value: int) -> float:
    norm = value / 255.0
    if norm <= 0.04045:
        return norm / 12.92
    return ((norm + 0.055) / 1.055) ** 2.4


def _relative_luminance(hex_color: str) -> float:
    cleaned = hex_color.lstrip("#")
    if len(cleaned) != 6:
        raise ValueError(f"Expected #RRGGBB hex color, got {hex_color!r}")
    r = _srgb_channel(int(cleaned[0:2], 16))
    g = _srgb_channel(int(cleaned[2:4], 16))
    b = _srgb_channel(int(cleaned[4:6], 16))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(fg: str, bg: str) -> float:
    """Compute WCAG 2.1 contrast ratio between two #RRGGBB hex colors."""
    l1 = _relative_luminance(fg)
    l2 = _relative_luminance(bg)
    lighter = max(l1, l2)
    darker = min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


class ProfileLandingPageTests(unittest.TestCase):
    """End-to-end checks on generated SVGs, README markup, and contrast."""

    def test_generated_assets_are_in_sync(self) -> None:
        import generate_assets

        rendered = generate_assets.render_all()
        self.assertEqual(set(rendered.keys()), EXPECTED_ASSETS)
        on_disk = {p.name for p in ASSETS_DIR.glob("*.svg")}
        self.assertEqual(on_disk, EXPECTED_ASSETS)
        for filename, expected_content in rendered.items():
            actual_content = (ASSETS_DIR / filename).read_text(encoding="utf-8")
            self.assertEqual(
                actual_content,
                expected_content,
                f"Asset {filename} is out of sync with generate_assets.py",
            )

    def test_svgs_are_valid_and_github_safe(self) -> None:
        svg_files = sorted(ASSETS_DIR.glob("*.svg"))
        self.assertEqual({p.name for p in svg_files}, EXPECTED_ASSETS)

        for svg_path in svg_files:
            content = svg_path.read_text(encoding="utf-8")
            with self.subTest(svg=svg_path.name):
                content_without_svg_ns = content.replace(
                    'xmlns="http://www.w3.org/2000/svg"', ""
                )
                self.assertNotIn("http://", content_without_svg_ns)
                self.assertNotIn("https://", content_without_svg_ns)
                self.assertNotIn("@import", content)

                root = ET.fromstring(content)
                self.assertEqual(
                    root.tag,
                    "{http://www.w3.org/2000/svg}svg",
                    f"Unexpected root tag: {root.tag}",
                )
                for attr in ("viewBox", "width", "height", "role"):
                    self.assertTrue(root.attrib.get(attr), f"Missing attribute {attr}")
                self.assertEqual(root.attrib.get("role"), "img")

                titles = [
                    elem.text.strip()
                    for elem in root.iter()
                    if elem.tag.endswith("title") and elem.text and elem.text.strip()
                ]
                self.assertTrue(titles, "Missing non-empty <title> element")

                forbidden_tags = [
                    elem.tag
                    for elem in root.iter()
                    if elem.tag.endswith("script") or elem.tag.endswith("foreignObject")
                ]
                self.assertEqual(forbidden_tags, [], f"Forbidden SVG elements: {forbidden_tags}")

    def test_no_work_details_or_dashes(self) -> None:
        files_to_check = [README_PATH, *sorted(ASSETS_DIR.glob("*.svg"))]
        for file_path in files_to_check:
            text = file_path.read_text(encoding="utf-8")
            lowered = text.lower()
            with self.subTest(file=file_path.name):
                self.assertNotIn("\u2014", text, "Em dash found")
                self.assertNotIn("\u2013", text, "En dash found")
                for term in FORBIDDEN_TERMS:
                    self.assertNotIn(term, lowered, f"Forbidden work/CV term {term!r} found")

    def test_readme_structure_links_and_picture_pairs(self) -> None:
        readme = README_PATH.read_text(encoding="utf-8")
        self.assertNotIn("<style", readme.lower())

        for url in REQUIRED_LINKS:
            with self.subTest(required_link=url):
                self.assertIn(url, readme)

        asset_refs = re.findall(r'(?:srcset|src)="(\./assets/[^"]+)"', readme)
        self.assertEqual(len(asset_refs), 3)
        for ref in asset_refs:
            target = REPO_ROOT / ref.removeprefix("./")
            with self.subTest(asset_ref=ref):
                self.assertTrue(target.is_file(), f"Missing referenced asset {ref}")

        picture_blocks = re.findall(r"<picture>.*?</picture>", readme, flags=re.DOTALL)
        self.assertEqual(len(picture_blocks), 1, "Expected 1 hero picture")
        for index, block in enumerate(picture_blocks, start=1):
            with self.subTest(picture_index=index):
                self.assertIn('media="(prefers-color-scheme: dark)"', block)
                self.assertIn('media="(prefers-color-scheme: light)"', block)
                alt_match = re.search(r'<img\b[^>]*\balt="([^"]+)"', block)
                self.assertIsNotNone(alt_match, "Missing <img> with non-empty alt attribute")
                self.assertTrue(alt_match.group(1).strip())

    def test_profile_names_data_work_even_when_the_hero_image_is_hidden(self) -> None:
        readme = README_PATH.read_text(encoding="utf-8")
        for file in [README_PATH, *ASSETS_DIR.glob("*.svg")]:
            self.assertIn("Reliable pipelines for biomedical and product data", file.read_text())
        self.assertIn("Python and SQL", readme.split("</picture>")[1])
        projects = re.findall(r"^[-] \*\*\[([^\]]+)\]", readme, re.MULTILINE)
        self.assertEqual(projects[:4], ["airflow-dq-agent", "api-usage-streaming", "geocrawl", "LedgerLens"])
        self.assertIn("three runtime", readme)
        self.assertNotIn("4 least-privilege", readme)

    def test_each_selected_project_links_to_its_example(self) -> None:
        readme = README_PATH.read_text(encoding="utf-8")
        lines = [line for line in readme.splitlines() if line.startswith("- **[")]
        examples = {
            "airflow-dq-agent": "#run-airflow",
            "api-usage-streaming": "#run-streaming",
            "geocrawl": "#run-geopipeline",
            "invoice-exception-workbench": "#run-ledgerlens",
        }
        for repository, example in examples.items():
            with self.subTest(repository=repository):
                url = f"https://github.com/youzaina001/{repository}"
                row, = [line for line in lines if f"]({url})" in line]
                self.assertIn(f"](https://youzaina.fr/{example})", row)

    def test_geocrawl_distinguishes_page_counts_from_distinct_words(self) -> None:
        readme = README_PATH.read_text(encoding="utf-8")
        row, = [line for line in readme.splitlines() if line.startswith("- **[geocrawl]")]
        for count in ("1,694 distinct new words", "page counts total 1,697 words"):
            with self.subTest(count=count):
                self.assertIn(count, row)

    def test_palette_wcag_contrast(self) -> None:
        import generate_assets

        self.assertTrue(generate_assets.CONTRAST_CHECKS)
        for label, fg, bg, min_ratio in generate_assets.CONTRAST_CHECKS:
            ratio = contrast_ratio(fg, bg)
            with self.subTest(pair=label, fg=fg, bg=bg, min_ratio=min_ratio):
                self.assertGreaterEqual(
                    ratio,
                    min_ratio,
                    f"{label}: contrast {ratio:.2f}:1 is below {min_ratio}:1",
                )


if __name__ == "__main__":
    unittest.main()
