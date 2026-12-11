"""Builds the Thinking Out Loud About AI pages from Frankie's draft file.

The drafts live in the private claude-workspace repo. Only the text between the two
"====" bars under each "## Page:" heading is copied here; notes and sources stay private.

Run from this repo's root:
    python tools/build_ai_pages.py "../Thinking Out Loud About AI.md"

Each page gets its own folder under automation/thinking-out-loud/. The Introduction is
the section's front page. A page's "Last updated" date only changes when its text does.
"""

import datetime
import html
import re
import sys
from pathlib import Path

OUT = Path("automation/thinking-out-loud")

# Page title -> folder name. The Introduction is the section's own index page.
SLUGS = {
    "Introduction": "",
    "The Kid Who Loved Robots": "kid-who-loved-robots",
    "Education": "education",
    "The Environment": "environment",
    "Jobs and Livelihoods": "jobs",
    "Creativity and Art": "creativity-and-art",
    "Productivity": "productivity",
}


def read_pages(draft_text):
    """Return a list of (title, paragraphs, sources) in the order they appear in the draft."""
    pages = []
    for chunk in draft_text.split("\n## Page: ")[1:]:
        title = chunk.split("\n", 1)[0].strip()
        # The writing sits between the second and third lines of "====".
        bars = [m.start() for m in re.finditer(r"^=+$", chunk, re.M)]
        words = chunk[chunk.index("\n", bars[1]) + 1 : bars[2]].strip()
        # A blank line starts a new paragraph; a single line break doesn't.
        paragraphs = [" ".join(p.split()) for p in re.split(r"\n\s*\n", words) if p.strip()]
        sources = []
        if "\n### Sources\n" in chunk:
            listing = chunk.split("\n### Sources\n", 1)[1].split("\n---", 1)[0]
            # Each source starts with "- "; its next lines are indented.
            sources = [" ".join(item.split()) for item in re.split(r"^- ", listing, flags=re.M)[1:]]
        pages.append((title, paragraphs, sources))
    return pages


def paragraph_html(text):
    """A paragraph that starts with a quote mark is shown as a quote."""
    safe = html.escape(text, quote=False)
    if text.startswith('"'):
        return f"      <blockquote>{safe}</blockquote>"
    return f"      <p>{safe}</p>"


def source_html(text):
    """Turn [text](url) into a link and *text* into italics."""
    safe = html.escape(text, quote=False)
    safe = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', safe)
    safe = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", safe)
    return f"        <li>{safe}</li>"


def old_date(path, body):
    """Keep the old date if this page's text hasn't changed."""
    if not path.exists():
        return None
    old = path.read_text(encoding="utf-8")
    if body not in old:
        return None
    match = re.search(r"Last updated ([A-Za-z]+ \d+, \d{4})", old)
    return match.group(1) if match else None


CSS = Path(__file__).with_name("ai_pages.css").read_text(encoding="utf-8")


def build_page(title, paragraphs, sources, pages, index):
    slug = SLUGS[title]
    depth = 3 if slug else 2          # how many folders below the site root
    root = "../" * depth
    section = "./" if not slug else "../"
    path = OUT / slug / "index.html"

    if paragraphs:
        body = "\n".join(paragraph_html(p) for p in paragraphs)
        box = f'    <section class="box">\n{body}\n    </section>'
        d = datetime.date.today()
        today = f"{d:%B} {d.day}, {d.year}"
        date = old_date(path, body) or today
        status = f"Last updated {date}"
    else:
        box = '    <section class="box"><p class="muted">Not written yet.</p></section>'
        status = ""

    # Previous and next page links along the bottom.
    links = []
    if index > 0:
        prev = pages[index - 1][0]
        links.append(f'<a href="{section}{SLUGS[prev] + "/" if SLUGS[prev] else ""}">&larr; {prev}</a>')
    if index < len(pages) - 1:
        nxt = pages[index + 1][0]
        links.append(f'<a href="{section}{SLUGS[nxt]}/">{nxt} &rarr;</a>')
    pager = '    <nav class="pager">' + "".join(links) + "</nav>"

    # The Introduction also lists every page in the section.
    contents = ""
    if not slug:
        items = "\n".join(
            f'        <li><a href="{SLUGS[t]}/">{t}</a>{"" if p else " <span class=muted>(not written yet)</span>"}</li>'
            for t, p, _ in pages[1:]
        )
        contents = f'\n    <section class="box">\n      <h2>Pages</h2>\n      <ul>\n{items}\n      </ul>\n    </section>\n'

    source_box = ""
    if sources:
        items = "\n".join(source_html(x) for x in sources)
        source_box = f'\n    <section class="box sources">\n      <h2>Sources</h2>\n      <ul>\n{items}\n      </ul>\n    </section>\n'

    back = ("../", "Automating with AI") if not slug else ("../", "Thinking Out Loud About AI")
    page_title = "Thinking Out Loud About AI" if not slug else f"{title} · Thinking Out Loud About AI"
    heading = "Thinking Out Loud About AI" if not slug else title
    sub = "A developing view, not a final answer." if not slug else "Thinking Out Loud About AI"
    label = "Introduction · " if not slug else ""
    updated = f'<p class="updated">{label}{status}</p>' if status else ""

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{page_title} · Frankie's Projects</title>
  <meta name="description" content="Frankie's developing view on the debate around AI.">
  <link rel="icon" type="image/png" href="{root}logo/logo-64.png">
  <style>
{CSS}  </style>
</head>
<body>
  <main>
    <a class="back" href="{back[0]}">&larr; {back[1]}</a>

    <header>
      <img class="pixel" src="{root}icons/automation.png" alt="">
      <div>
        <h1>{heading}</h1>
        <p>{sub}</p>
      </div>
    </header>

    {updated}

{box}
{contents}{source_box}
{pager}
  </main>
  <script src="{root}sky.js"></script>
</body>
</html>
"""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(page, encoding="utf-8")
    print(f"{status or 'Not written yet':32} {path}")


def main():
    draft = Path(sys.argv[1]).read_text(encoding="utf-8")
    pages = read_pages(draft)
    for i, (title, paragraphs, sources) in enumerate(pages):
        if title not in SLUGS:
            sys.exit(f"New page '{title}': add it to SLUGS at the top of this script.")
        build_page(title, paragraphs, sources, pages, i)


if __name__ == "__main__":
    main()
