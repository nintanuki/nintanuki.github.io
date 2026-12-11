"""Builds the Thinking Out Loud About AI page from Frankie's draft file.

The draft lives in the private claude-workspace repo. For each "## Page:" heading, the
text between the two "====" bars and the "### Sources" list are copied here. The notes
stay private.

Run from this repo's root:
    python tools/build_ai_pages.py "../Thinking Out Loud About AI.md"

Everything goes on one page, one box per section. A section's "Last updated" date
only changes when its text does.
"""

import datetime
import html
import re
import sys
from pathlib import Path

PAGE = Path("automation/thinking-out-loud/index.html")
CSS = Path(__file__).with_name("ai_pages.css").read_text(encoding="utf-8")


def read_sections(draft_text):
    """Return a list of (title, paragraphs, sources) in the order they appear in the draft."""
    sections = []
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
        sections.append((title, paragraphs, sources))
    return sections


def slug(title):
    """'The Kid Who Loved Robots' -> 'the-kid-who-loved-robots', for #links."""
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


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


def old_date(old_page, section_id, body):
    """Keep a section's old date if its text hasn't changed."""
    match = re.search(
        rf'<section class="box" id="{section_id}">.*?Last updated ([A-Za-z]+ \d+, \d{{4}})(.*?)</section>',
        old_page,
        re.S,
    )
    if match and body in match.group(2):
        return match.group(1)
    return None


def section_html(title, paragraphs, sources, old_page):
    section_id = slug(title)
    if paragraphs:
        body = "\n".join(paragraph_html(p) for p in paragraphs)
        d = datetime.date.today()
        date = old_date(old_page, section_id, body) or f"{d:%B} {d.day}, {d.year}"
        status = f'      <p class="updated">Last updated {date}</p>'
    else:
        body = '      <p class="muted">Not written yet.</p>'
        status = ""

    source_list = ""
    if sources:
        items = "\n".join(source_html(x) for x in sources)
        source_list = f'\n      <h3>Sources</h3>\n      <ul class="sources">\n{items}\n      </ul>'

    lines = [f'    <section class="box" id="{section_id}">', f"      <h2>{title}</h2>"]
    if status:
        lines.append(status)
    lines.append(body + source_list)
    lines.append("    </section>")
    return "\n".join(lines)


def main():
    sections = read_sections(Path(sys.argv[1]).read_text(encoding="utf-8"))
    old_page = PAGE.read_text(encoding="utf-8") if PAGE.exists() else ""

    contents = "\n".join(
        f'        <li><a href="#{slug(t)}">{t}</a>{"" if p else " <span class=muted>(not written yet)</span>"}</li>'
        for t, p, _ in sections
    )
    body = "\n\n".join(section_html(t, p, s, old_page) for t, p, s in sections)

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Thinking Out Loud About AI · Frankie's Projects</title>
  <meta name="description" content="Frankie's developing view on the debate around AI.">
  <link rel="icon" type="image/png" href="../../logo/logo-64.png">
  <link rel="stylesheet" href="/shell.css">
  <style>
{CSS}  </style>
</head>
<body>
  <script src="/shell.js"></script>
  <main>
    <header>
      <img class="pixel ai" src="../../icons/automation.png" alt="">
      <div>
        <h1>Thinking Out Loud About AI</h1>
        <p>A developing view, not a final answer.</p>
      </div>
    </header>

    <nav class="box">
      <h2>Contents</h2>
      <ul>
{contents}
      </ul>
    </nav>

{body}
  </main>
  <script src="/sky.js"></script>
</body>
</html>
"""
    PAGE.write_text(page, encoding="utf-8")
    for t, p, _ in sections:
        print(f"{'written' if p else 'empty':8} {t}")


if __name__ == "__main__":
    main()
