#!/usr/bin/env python3
"""Build the site from data/*.yaml, posts/*.md and templates/.

    python3 build.py             real build, written into the repo
    python3 build.py --preview   also shows drafts; written to _preview/ (not in git)

Needs: pip install jinja2 pyyaml markdown
Each data/<name>.yaml is available in the templates as `<name>`.
Blog posts: posts/<slug>.md becomes /blog/<slug>/. Unfinished ones live in drafts/ (not in git).
A page joins the banner once it has content.
"""
import argparse
import datetime
import hashlib
import re
import shutil
from pathlib import Path

import markdown
import yaml
from jinja2 import Environment, FileSystemLoader

ROOT = Path(__file__).resolve().parent
BLOG_TITLE = "Blog"
MORE_TITLE = "More"
SITE_URL = "https://tripled0232.github.io"


def figure(match):
    """An image alone in a paragraph becomes a figure; its alt text is the caption.

    Videos (.mp4/.webm) loop silently like a GIF; put a poster frame next to them as <same name>.jpg.
    """
    tag = match.group(1)
    src = re.search(r'src="([^"]*)"', tag).group(1)
    alt = re.search(r'alt="([^"]*)"', tag).group(1)
    if src == "placeholder":
        media = '<span class="placeholder">image, GIF or video</span>'
    elif src.lower().endswith((".mp4", ".webm")):
        media = f'<video src="{src}" poster="{src.rsplit('.', 1)[0]}.jpg" autoplay muted loop playsinline></video>'
    else:
        media = f'<img src="{src}" alt="{alt}" loading="lazy" />'
    caption = f"<figcaption>{alt}</figcaption>" if alt else ""
    return f"<figure>{media}{caption}</figure>"


def render_markdown(text):
    html = markdown.markdown(text, extensions=["extra", "sane_lists"])
    return re.sub(r"<p>(<img [^>]*>)</p>", figure, html)


def load_post(path):
    _, front, body = path.read_text().split("---\n", 2)
    post = yaml.safe_load(front)
    post["html"] = render_markdown(body)
    post["slug"] = path.stem
    post["url"] = f"/blog/{path.stem}/"
    post["date_text"] = f"{post['date']:%B} {post['date'].day}, {post['date'].year}"
    return post


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--preview", action="store_true", help="include drafts, write to _preview/")
    preview = parser.parse_args().preview

    data = {p.stem: yaml.safe_load(p.read_text()) or [] for p in sorted((ROOT / "data").glob("*.yaml"))}
    paths = list((ROOT / "posts").glob("*.md"))
    if preview:
        paths += (ROOT / "drafts").glob("*.md")
    posts = sorted((load_post(p) for p in paths), key=lambda p: p["date"], reverse=True)
    post_urls = {p["slug"]: p["url"] for p in posts if not p.get("coming_soon")}

    data["projects"] = [p for p in data.get("projects", []) if preview or not p.get("draft")]
    for project in data["projects"]:
        project["post_url"] = post_urls.get(project.get("post"))
        project["url"] = project.get("url") or project["post_url"]
    more = data.get("more")
    show_more = bool(more) and (preview or not more.get("draft"))

    nav = [{"key": "about", "label": "About", "url": "/"}]
    if posts:
        nav.append({"key": "blog", "label": BLOG_TITLE, "url": "/blog/"})
    if show_more:
        nav.append({"key": "more", "label": MORE_TITLE, "url": "/more/"})

    out = ROOT
    if preview:
        out = ROOT / "_preview"
        shutil.rmtree(out, ignore_errors=True)
        out.mkdir()
        for name in ("style.css", "script.js"):
            shutil.copy(ROOT / name, out / name)
        (out / "assets").symlink_to(ROOT / "assets")

    env = Environment(loader=FileSystemLoader(ROOT / "templates"), trim_blocks=True, lstrip_blocks=True)
    shared = dict(data, posts=posts, nav=nav, preview=preview, site_url=SITE_URL, year=datetime.date.today().year)

    def write(target, template, **context):
        html = env.get_template(template).render(**shared, **context, path="/" + target.removesuffix("index.html"))
        # Open external links in a new tab.
        html = re.sub(r'<a href="(https?://[^"]+)"(?![^>]*target=)', r'<a href="\1" target="_blank" rel="noopener"', html)
        # Cache-busting: add a content hash to the CSS/JS links so browsers never mix a new page with an old file.
        for asset in ("/style.css", "/script.js"):
            digest = hashlib.sha1((ROOT / asset[1:]).read_bytes()).hexdigest()[:10]
            html = html.replace(f'"{asset}"', f'"{asset}?v={digest}"')
        path = out / target
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html)
        print(f"Wrote {path.relative_to(ROOT)}")

    write("index.html", "index.html.j2", page="about")
    if posts:
        write("blog/index.html", "blog.html.j2", page="blog", title=BLOG_TITLE)
    for post in posts:
        if post.get("coming_soon"):
            continue
        write(f"blog/{post['slug']}/index.html", "post.html.j2", page="blog", title=post["title"],
              description=post["summary"], post=post)
    if show_more:
        write("more/index.html", "more.html.j2", page="more", title=MORE_TITLE)


if __name__ == "__main__":
    main()
