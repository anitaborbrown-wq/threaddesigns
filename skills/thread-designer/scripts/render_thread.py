#!/usr/bin/env python3
"""
Forum Thread Design Renderer (Playwright + Pillow)
Renders an HTML/CSS thread design into:
  - Full vertical PNG (and optional compressed JPG/WebP for forum hosts)
  - Auto-sliced clickable PNG sections (via [data-slice] elements) + BBCode & Markdown
  - Optional looping animated GIF (via CSS animations / --t progress variable)

Usage:
  python render_thread.py input.html --out ./output --width 1200 --mode full
  python render_thread.py input.html --out ./output --width 1200 --mode sliced --dpr 2
  python render_thread.py input.html --out ./output --width 1200 --mode both --jpg
  python render_thread.py input.html --out ./output --width 800 --mode gif --frames 24 --fps 12
"""

import argparse
import os
import sys
import tempfile
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright


def launch_browser(p):
    """Try Playwright Chromium first, then fall back to system Chrome or Edge."""
    attempts = [
        lambda: p.chromium.launch(headless=True),
        lambda: p.chromium.launch(channel="chrome", headless=True),
        lambda: p.chromium.launch(channel="msedge", headless=True),
    ]
    last_err = None
    for fn in attempts:
        try:
            return fn()
        except Exception as e:
            last_err = e
    raise RuntimeError(f"Could not launch Chromium/Chrome/Edge: {last_err}")


def wait_for_assets(page):
    """Wait for web fonts and all <img> elements to finish loading."""
    page.evaluate(
        """async () => {
            if (document.fonts && document.fonts.ready) {
                await document.fonts.ready;
            }
            const imgs = Array.from(document.images);
            await Promise.all(imgs.map(img => {
                if (img.complete) return Promise.resolve();
                return new Promise(res => {
                    img.addEventListener('load', res, { once: true });
                    img.addEventListener('error', res, { once: true });
                });
            }));
        }"""
    )
    page.wait_for_timeout(300)


def measure_canvas(page, selector):
    """Get bounding box of the main poster container or document body."""
    return page.evaluate(
        """(sel) => {
            const el = sel ? document.querySelector(sel) : null;
            const target = el || document.querySelector('.thread-canvas, #thread, main') || document.body;
            const rect = target.getBoundingClientRect();
            return {
                x: Math.floor(rect.x),
                y: Math.floor(rect.y),
                width: Math.ceil(rect.width),
                height: Math.ceil(Math.max(rect.height, target.scrollHeight))
            };
        }""",
        selector,
    )


def render_full(page, out_dir: Path, stem: str, selector: str, save_jpg: bool, save_webp: bool):
    box = measure_canvas(page, selector)
    png_path = out_dir / f"{stem}.png"
    target = page.locator(selector) if selector else page.locator(".thread-canvas, #thread, main").first
    if target.count() > 0:
        target.screenshot(path=str(png_path), animations="disabled")
    else:
        page.screenshot(path=str(png_path), full_page=True, animations="disabled")

    results = [str(png_path)]
    with Image.open(png_path) as im:
        w, h = im.size
        size_kb = png_path.stat().st_size // 1024
        print(f"[FULL] {png_path.name} ({w}x{h}px, {size_kb} KB)")
        if save_jpg:
            jpg_path = out_dir / f"{stem}.jpg"
            im.convert("RGB").save(jpg_path, "JPEG", quality=90, optimize=True)
            print(f"[JPG ] {jpg_path.name} ({jpg_path.stat().st_size // 1024} KB)")
            results.append(str(jpg_path))
        if save_webp:
            webp_path = out_dir / f"{stem}.webp"
            im.save(webp_path, "WEBP", quality=90)
            print(f"[WEBP] {webp_path.name} ({webp_path.stat().st_size // 1024} KB)")
            results.append(str(webp_path))
    return results


def render_sliced(page, out_dir: Path, stem: str, dpr: float, selector: str):
    """
    Captures full canvas once, then crops seamlessly along [data-slice] element boundaries
    so there are zero 1px seams between stacked forum images.
    """
    slices_meta = page.evaluate(
        """(sel) => {
            const root = (sel ? document.querySelector(sel) : null)
                || document.querySelector('.thread-canvas, #thread, main')
                || document.body;
            const rootRect = root.getBoundingClientRect();
            const els = Array.from(root.querySelectorAll('[data-slice]'));
            return {
                root: { x: rootRect.x, y: rootRect.y, w: rootRect.width, h: rootRect.height },
                slices: els.map((el, idx) => {
                    const r = el.getBoundingClientRect();
                    return {
                        index: idx + 1,
                        name: el.getAttribute('data-slice') || `slice-${idx + 1}`,
                        url: el.getAttribute('data-url') || '',
                        alt: el.getAttribute('data-alt') || el.getAttribute('data-slice') || `Section ${idx + 1}`,
                        top: r.top - rootRect.top,
                        bottom: r.bottom - rootRect.top
                    };
                })
            };
        }""",
        selector,
    )

    slices = slices_meta["slices"]
    if not slices:
        print("[WARN] No [data-slice] elements found. Falling back to full render.")
        return render_full(page, out_dir, stem, selector, False, False)

    slices_dir = out_dir / f"{stem}_slices"
    slices_dir.mkdir(parents=True, exist_ok=True)

    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp:
        tmp_path = tmp.name

    try:
        target = page.locator(selector) if selector else page.locator(".thread-canvas, #thread, main").first
        if target.count() > 0:
            target.screenshot(path=tmp_path, animations="disabled")
        else:
            page.screenshot(path=tmp_path, full_page=True, animations="disabled")

        with Image.open(tmp_path) as full_img:
            img_w, img_h = full_img.size
            scale_y = img_h / max(1.0, slices_meta["root"]["h"])

            bbcode_lines = ["[center]"]
            md_lines = []
            saved = []

            for i, s in enumerate(slices):
                y0 = 0 if i == 0 else int(round(slices[i - 1]["bottom"] * scale_y))
                y1 = img_h if i == len(slices) - 1 else int(round(s["bottom"] * scale_y))
                y0 = max(0, min(y0, img_h - 1))
                y1 = max(y0 + 1, min(y1, img_h))

                safe_name = "".join(c if c.isalnum() or c in "-_" else "_" for c in s["name"]).strip("_")
                fname = f"{s['index']:02d}_{safe_name}.png"
                out_file = slices_dir / fname
                crop = full_img.crop((0, y0, img_w, y1))
                crop.save(out_file, "PNG", optimize=True)
                saved.append(str(out_file))
                print(f"[SLICE {s['index']:02d}] {fname} ({crop.width}x{crop.height}px) url={s['url'] or '(none)'}")

                placeholder_img = f"YOUR_IMAGE_HOST_URL/{fname}"
                if s["url"]:
                    bbcode_lines.append(f"[url={s['url']}][img]{placeholder_img}[/img][/url]")
                    md_lines.append(f"[![{s['alt']}]({placeholder_img})]({s['url']})")
                else:
                    bbcode_lines.append(f"[img]{placeholder_img}[/img]")
                    md_lines.append(f"![{s['alt']}]({placeholder_img})")

            bbcode_lines.append("[/center]")

            bb_path = slices_dir / "bbcode.txt"
            md_path = slices_dir / "markdown.md"
            bb_path.write_text("\n".join(bbcode_lines) + "\n", encoding="utf-8")
            md_path.write_text("\n".join(md_lines) + "\n", encoding="utf-8")
            print(f"[BBCODE] {bb_path}")
            print(f"[MD    ] {md_path}")
            return saved
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)


def render_gif(page, out_dir: Path, stem: str, selector: str, frames: int, fps: int):
    """
    Captures an animated thread design or banner into a smooth looping GIF.
    If the page defines `window.renderFrame(t)` (t in [0, 1)), calls it directly for
    deterministic After-Effects-style 20-30fps motion with zero timing drift.
    Otherwise sets CSS `--t` and waits `duration_ms`.
    """
    gif_path = out_dir / f"{stem}.gif"
    duration_ms = max(20, int(round(1000 / fps)))
    target = page.locator(selector) if selector else page.locator(".thread-canvas, #thread, main").first
    has_js_driver = page.evaluate("typeof window.renderFrame === 'function'")

    pil_frames = []
    with tempfile.TemporaryDirectory() as tmpdir:
        for i in range(frames):
            t = i / max(1, frames)
            if has_js_driver:
                page.evaluate(f"window.renderFrame({t:.6f})")
                page.evaluate("() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))")
            else:
                page.evaluate(f"document.documentElement.style.setProperty('--t', '{t:.4f}')")
                page.wait_for_timeout(duration_ms)
            frame_file = os.path.join(tmpdir, f"f_{i:03d}.png")
            if target.count() > 0:
                target.screenshot(path=frame_file)
            else:
                page.screenshot(path=frame_file, full_page=True)
            with Image.open(frame_file) as im:
                pil_frames.append(im.convert("RGBA").quantize(colors=256, method=Image.Quantize.FASTOCTREE))

    pil_frames[0].save(
        gif_path,
        save_all=True,
        append_images=pil_frames[1:],
        duration=duration_ms,
        loop=0,
        optimize=True,
    )
    print(f"[GIF ] {gif_path.name} ({frames} frames @ {fps}fps = {frames/fps:.1f}s, {gif_path.stat().st_size // 1024} KB)")
    return [str(gif_path)]


def main():
    parser = argparse.ArgumentParser(description="Render HTML Forum Thread Designs to PNG, Slices+BBCode, or GIF.")
    parser.add_argument("html", help="Path to the HTML file to render")
    parser.add_argument("--out", default="./render_output", help="Output directory")
    parser.add_argument("--width", type=int, default=1200, help="Viewport width in CSS px (e.g. 800, 1200, 1400, 1500)")
    parser.add_argument("--dpr", type=float, default=2.0, help="Device scale factor (1.0 for exact px, 2.0 for retina)")
    parser.add_argument("--mode", choices=["full", "sliced", "both", "gif"], default="full", help="Output mode")
    parser.add_argument("--selector", default="", help="Optional CSS selector for the poster root")
    parser.add_argument("--jpg", action="store_true", help="Also save optimized JPEG alongside full PNG")
    parser.add_argument("--webp", action="store_true", help="Also save WebP alongside full PNG")
    parser.add_argument("--frames", type=int, default=24, help="Frame count for --mode gif")
    parser.add_argument("--fps", type=int, default=12, help="Frames per second for --mode gif")
    args = parser.parse_args()

    html_path = Path(args.html).resolve()
    if not html_path.exists():
        print(f"Error: HTML file not found: {html_path}", file=sys.stderr)
        sys.exit(1)

    out_dir = Path(args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = html_path.stem

    with sync_playwright() as p:
        browser = launch_browser(p)
        context = browser.new_context(
            viewport={"width": args.width, "height": 900},
            device_scale_factor=args.dpr,
        )
        page = context.new_page()
        page.goto(html_path.as_uri(), wait_until="networkidle")
        wait_for_assets(page)

        if args.mode in ("full", "both"):
            render_full(page, out_dir, stem, args.selector, args.jpg, args.webp)
        if args.mode in ("sliced", "both"):
            render_sliced(page, out_dir, stem, args.dpr, args.selector)
        if args.mode == "gif":
            render_gif(page, out_dir, stem, args.selector, args.frames, args.fps)

        browser.close()


if __name__ == "__main__":
    main()
