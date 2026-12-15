"""Check that every internal link and asset in the generated site exists.

Run after tools/build.py: python3 tools/check_links.py  (exit code 1 on broken links)
"""
import pathlib
import re
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP = {".git", ".github", "tools", "azure", "_site", "node_modules"}


def main() -> int:
    broken = []
    for page in ROOT.rglob("*.html"):
        if SKIP & set(page.relative_to(ROOT).parts) or page.name == "404.html":
            continue  # the 404 page uses root-absolute links
        html = page.read_text(encoding="utf-8")
        for ref in re.findall(r'(?:href|src)="([^"#?]+)', html):
            if ref.startswith(("http:", "https:", "mailto:", "tel:", "data:", "/")):
                continue
            target = (page.parent / urllib.parse.unquote(ref)).resolve()
            if target.is_dir():
                target /= "index.html"
            if not target.exists():
                broken.append(f"{page.relative_to(ROOT)}: {ref}")
    for b in broken:
        print("broken:", b)
    print(f"{len(broken)} broken links")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
