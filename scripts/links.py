"""After the build, every page the sitemap lists (words, conjugations, their modes and tenses) that
was not written gets a symbolic link to the shared page (404.html), so that its address answers as
any page does: GitHub's action that packs the site turns each link into a copy, which counts in the
site's size (build.py leaves room for them)."""
import gzip
import os
import re
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
SITEMAPS = ROOT / "static" / "sitemap"


def main():
    made = skipped = 0
    for sitemap in sorted(SITEMAPS.glob("*.xml.gz")):
        for url in re.findall(r"<loc>([^<]+)</loc>", gzip.decompress(sitemap.read_bytes()).decode()):
            path = unquote(url.split("/", 3)[3])
            page = BUILD / path / "index.html"
            if page.exists() or page.is_symlink():
                continue
            try:
                page.parent.mkdir(parents=True, exist_ok=True)
                page.symlink_to(os.path.relpath(BUILD / "404.html", page.parent))
                made += 1
            except OSError:
                # A name too long for the disk, or a step that is already a file
                skipped += 1
    print(made, "links to the shared page,", skipped, "addresses left out")


main()
