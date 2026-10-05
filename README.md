# TripleD0232.github.io
Chen-Yu's GitHub page

## How to update
1. Edit the content in `data/` (one YAML file per section):
   - `profile.yaml`: name, photo, bio, links
   - `news.yaml`, `interests.yaml`, `publications.yaml`, `service.yaml`, `teaching.yaml`
2. Rebuild: `python3 build.py` (needs `pip install jinja2 pyyaml`). This regenerates `index.html`. Don't edit `index.html` by hand.
3. Preview: `python3 -m http.server`, then open http://localhost:8000
4. Commit and push.

Layout lives in `templates/` (`index.html.j2` plus one partial per section in `templates/partials/`).
To add a section: create `data/<name>.yaml` and `templates/partials/<name>.html.j2`, then add an
`{% include %}` line to `index.html.j2`. A section is hidden when its YAML list is empty.
