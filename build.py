#!/usr/bin/env python3
"""Build index.html from data/*.yaml and templates/.

    python3 build.py

Edit the YAML files in data/ (content) or templates/ (layout), then run this script.
Each data/<name>.yaml is available in the templates as `<name>`.
"""
import datetime
import hashlib
import re
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader

ROOT = Path(__file__).resolve().parent


def main():
    data = {p.stem: yaml.safe_load(p.read_text()) or [] for p in sorted((ROOT / "data").glob("*.yaml"))}
    env = Environment(
        loader=FileSystemLoader(ROOT / "templates"),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    html = env.get_template("index.html.j2").render(**data, year=datetime.date.today().year)
    # Open external links in a new tab.
    html = re.sub(r'<a href="(https?://[^"]+)"(?![^>]*target=)', r'<a href="\1" target="_blank" rel="noopener"', html)
    # Cache-busting: add a content hash to the CSS/JS links so browsers never mix a new page with an old file.
    for asset in ("style.css", "script.js"):
        digest = hashlib.sha1((ROOT / asset).read_bytes()).hexdigest()[:10]
        html = html.replace(f'"{asset}"', f'"{asset}?v={digest}"')
    (ROOT / "index.html").write_text(html)
    print(f"Wrote index.html from {', '.join(f'data/{k}.yaml' for k in data)}")


if __name__ == "__main__":
    main()
