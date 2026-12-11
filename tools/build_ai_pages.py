"""Builds the Thinking Out Loud About AI page from Frankie's draft file.

The draft lives in the private claude-workspace repo. For each "## Page:" heading, the
text between the two "====" bars and the "### Sources" list are copied here. The notes
stay private.

Run from this repo's root:
    python tools/build_ai_pages.py "../Thinking Out Loud About AI.md"

Everything goes on one page, one box per section. A section's "Last updated" date
only changes when its text does.

Sources (Frankie, 12/11): all of them go in one box at the end of the page, each with a date.
A source the text leans on is cited like Wikipedia: put [^key] in the writing where the
citation goes, and start that source's line in the Sources list with [^key]. The page numbers
citations in the order they first appear. Sources nobody cites are listed after them, under
the name of their section, as further reading.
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


def paragraph_html(text, cite):
    """A paragraph that starts with a quote mark is shown as a quote. [^key] becomes [1]."""
    safe = html.escape(text, quote=False)
    safe = re.sub(r"\[\^([\w-]+)\]", lambda m: cite(m.group(1)), safe)
    if text.startswith('"'):
        return f"      <blockquote>{safe}</blockquote>"
    return f"      <p>{safe}</p>"


def split_key(source):
    """'[^ebert] [Title](url): note' -> ('ebert', '[Title](url): note'). No key -> None."""
    m = re.match(r"\[\^([\w-]+)\]\s*", source)
    return (m.group(1), source[m.end():]) if m else (None, source)


def source_html(text, attrs=""):
    """Turn [text](url) into a link and *text* into italics."""
    safe = html.escape(text, quote=False)
    safe = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', safe)
    safe = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", safe)
    return f"        <li{attrs}>{safe}</li>"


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


def section_html(title, paragraphs, old_page, cite):
    section_id = slug(title)
    if paragraphs:
        body = "\n".join(paragraph_html(p, cite) for p in paragraphs)
        d = datetime.date.today()
        date = old_date(old_page, section_id, body) or f"{d:%B} {d.day}, {d.year}"
        status = f'      <p class="updated">Last updated {date}</p>'
    else:
        body = '      <p class="muted">Not written yet.</p>'
        status = ""

    lines = [f'    <section class="box" id="{section_id}">', f"      <h2>{title}</h2>"]
    if status:
        lines.append(status)
    lines.append(body)
    lines.append("    </section>")
    return "\n".join(lines)


def sources_html(sections, order):
    """One box at the end: cited sources numbered, then the rest by section."""
    keyed = {}
    for _, _, sources in sections:
        for src in sources:
            key, text = split_key(src)
            if key:
                keyed[key] = text
    missing = [k for k in order if k not in keyed]
    if missing:
        sys.exit(f"Cited but not in any Sources list: {', '.join(missing)}")

    parts = ['    <section class="box" id="sources">', "      <h2>Sources</h2>"]
    if order:
        items = "\n".join(
            source_html(f"[^](#cite-{n}) " + keyed[k], f' id="ref-{n}"').replace(
                '<a href="#cite-', '<a class="back" href="#cite-'
            )
            for n, k in enumerate(order, 1)
        )
        parts.append(f'      <ol class="sources">\n{items}\n      </ol>')
    rest = [(t, [x for x in s if not split_key(x)[0]]) for t, _, s in sections]
    rest = [(t, s) for t, s in rest if s]
    if rest:
        parts.append("      <h3>Further reading</h3>")
        for t, s in rest:
            items = "\n".join(source_html(x) for x in s)
            parts.append(f'      <h4>{t}</h4>\n      <ul class="sources">\n{items}\n      </ul>')
    parts.append("    </section>")
    return "\n".join(parts)


def main():
    sections = read_sections(Path(sys.argv[1]).read_text(encoding="utf-8"))
    old_page = PAGE.read_text(encoding="utf-8") if PAGE.exists() else ""

    contents = "\n".join(
        f'        <li><a href="#{slug(t)}">{t}</a>{"" if p else " <span class=muted>(not written yet)</span>"}</li>'
        for t, p, _ in sections
    )
    order = []  # citation keys, in the order they first appear

    def cite(key):
        if key not in order:
            order.append(key)
        n = order.index(key) + 1
        # Only the first citation of a source gets the id the reference links back to.
        first = "" if f'id="cite-{n}"' in "".join(seen) else f' id="cite-{n}"'
        seen.append(first)
        return f'<sup class="cite"{first}><a href="#ref-{n}">[{n}]</a></sup>'

    seen = []
    body = "\n\n".join(section_html(t, p, old_page, cite) for t, p, s in sections)
    body += "\n\n" + sources_html(sections, order)
    contents += '\n        <li><a href="#sources">Sources</a></li>'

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
