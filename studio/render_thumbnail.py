#!/usr/bin/env python3
"""
100% Local Free High-CTR Thumbnail & IG Reel Cover Generator.
Uses Playwright + local Chrome to render crisp 16:9 (1280x720) & 9:16 (1080x1920) PNGs.
Zero external APIs, zero text mangling.
"""
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright

TEMPLATE_PATH = Path(__file__).resolve().parent / "templates" / "thumbnail_renderer.html"


def _launch_browser(p):
    chrome = Path("/usr/bin/google-chrome")
    if chrome.exists():
        return p.chromium.launch(executable_path=str(chrome), headless=True, args=["--no-sandbox"])
    return p.chromium.launch(headless=True, args=["--no-sandbox"])


def render_thumbnail(spec: dict, out_png: Path) -> Path:
    width = int(spec.get("width", 1280))
    height = int(spec.get("height", 720))
    out_png.parent.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = _launch_browser(p)
        page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
        page.goto(TEMPLATE_PATH.as_uri(), wait_until="load")
        page.evaluate("(cfg) => window.renderThumbnail(cfg)", spec)
        page.wait_for_timeout(120)
        page.screenshot(path=str(out_png), type="png")
        browser.close()

    print(f"[thumbnail] Saved {out_png} ({width}x{height})")
    return out_png


def main() -> None:
    parser = argparse.ArgumentParser(description="Render a local PNG thumbnail or Reel cover from JSON spec.")
    parser.add_argument("spec_json", type=Path, help="Path to JSON thumbnail spec")
    parser.add_argument("-o", "--output", type=Path, required=True, help="Output PNG path")
    args = parser.parse_args()

    spec = json.loads(args.spec_json.read_text(encoding="utf-8"))
    render_thumbnail(spec, args.output)


if __name__ == "__main__":
    main()
