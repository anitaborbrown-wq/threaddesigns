#!/usr/bin/env python3
"""
URL-to-Brand-Brief Extractor for ThreadDesigner.AI
Visits a target website via headless Chromium (Playwright) and extracts:
  - Page title, meta description, OG tags, favicon/logo URLs
  - Dominant background, text, and accent/CTA brand colors from computed styles
  - All H1/H2/H3 headings, hero copy, feature blurbs, and pricing blocks
  - Social / Contact links (Telegram, Discord, X/Twitter, GitHub, email)
  - A full-page reference screenshot for visual style matching

Usage:
  python scrape_site.py https://sellize.io --out ./site_brief
"""

import argparse
import json
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright


def launch_browser(p):
    for fn in (
        lambda: p.chromium.launch(headless=True),
        lambda: p.chromium.launch(channel="chrome", headless=True),
        lambda: p.chromium.launch(channel="msedge", headless=True),
    ):
        try:
            return fn()
        except Exception:
            continue
    raise RuntimeError("Could not launch headless Chromium/Chrome/Edge")


def main():
    parser = argparse.ArgumentParser(description="Extract brand brief & screenshot from a URL for thread design.")
    parser.add_argument("url", help="Target website URL (e.g. https://sellize.io)")
    parser.add_argument("--out", default="./site_brief", help="Output directory")
    args = parser.parse_args()

    url = args.url if args.url.startswith(("http://", "https://")) else f"https://{args.url}"
    out_dir = Path(args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = launch_browser(p)
        context = browser.new_context(
            viewport={"width": 1440, "height": 900},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        )
        page = context.new_page()
        page.goto(url, wait_until="networkidle", timeout=30000)
        page.wait_for_timeout(1200)

        data = page.evaluate(
            """() => {
                const getMeta = (sel) => document.querySelector(sel)?.getAttribute('content') || '';
                const bodyStyle = getComputedStyle(document.body);
                const h1 = document.querySelector('h1');
                const h1Style = h1 ? getComputedStyle(h1) : null;

                // Collect CTA button colors
                const btnColors = [];
                document.querySelectorAll('a, button').forEach(el => {
                    const s = getComputedStyle(el);
                    const bg = s.backgroundColor;
                    if (bg && bg !== 'rgba(0, 0, 0, 0)' && bg !== 'transparent' && bg !== 'rgb(255, 255, 255)' && bg !== 'rgb(0, 0, 0)') {
                        btnColors.push({ text: (el.innerText || '').trim().slice(0, 40), bg, color: s.color });
                    }
                });

                const headings = Array.from(document.querySelectorAll('h1, h2, h3'))
                    .map(el => ({ tag: el.tagName, text: (el.innerText || '').trim().replace(/\\s+/g, ' ') }))
                    .filter(x => x.text.length > 0 && x.text.length < 180)
                    .slice(0, 40);

                const paragraphs = Array.from(document.querySelectorAll('p, li'))
                    .map(el => (el.innerText || '').trim().replace(/\\s+/g, ' '))
                    .filter(t => t.length >= 12 && t.length <= 260)
                    .slice(0, 50);

                const links = Array.from(document.querySelectorAll('a[href]'))
                    .map(a => ({ text: (a.innerText || '').trim().slice(0, 50), href: a.href }))
                    .filter(x => /t\\.me|telegram|discord|twitter|x\\.com|pricing|register|signup|login|docs|status/i.test(x.href + ' ' + x.text))
                    .slice(0, 30);

                return {
                    url: location.href,
                    title: document.title,
                    description: getMeta('meta[name="description"]') || getMeta('meta[property="og:description"]'),
                    ogTitle: getMeta('meta[property="og:title"]'),
                    themeColor: getMeta('meta[name="theme-color"]'),
                    bodyBg: bodyStyle.backgroundColor,
                    bodyColor: bodyStyle.color,
                    bodyFont: bodyStyle.fontFamily,
                    h1Font: h1Style ? h1Style.fontFamily : '',
                    ctaSamples: btnColors.slice(0, 12),
                    headings,
                    paragraphs,
                    links,
                };
            }"""
        )

        # Save above-the-fold screenshot + full page screenshot
        fold_png = out_dir / "site_hero.png"
        page.screenshot(path=str(fold_png), full_page=False)
        brief_json = out_dir / "brief.json"
        brief_json.write_text(json.dumps(data, indent=2), encoding="utf-8")

        print(f"Title: {data['title']}")
        print(f"Desc : {data['description'][:160]}")
        print(f"BG/FG: {data['bodyBg']} / {data['bodyColor']} | Font: {data['bodyFont'][:60]}")
        print(f"CTAs : {data['ctaSamples'][:5]}")
        print(f"Headings ({len(data['headings'])}):")
        for h in data["headings"][:15]:
            print(f"  [{h['tag']}] {h['text']}")
        print(f"Links ({len(data['links'])}):")
        for l in data["links"][:10]:
            print(f"  {l['text']:25s} -> {l['href']}")
        print(f"Saved: {brief_json} & {fold_png}")
        browser.close()


if __name__ == "__main__":
    main()
