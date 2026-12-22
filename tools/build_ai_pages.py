"""Builds the Thinking Out Loud About AI page from Frankie's draft file.

The draft lives in the private claude-workspace repo. For each "## Page:" heading, the
text between the two "====" bars and the "### Sources" list are copied here. The notes
stay private.

Run from this repo's root:
    python tools/build_ai_pages.py "../Thinking Out Loud About AI.md"

For a test build, add an output folder after the draft. The pages are written there and the
live ones are left alone.

It warns, without stopping, about em dashes and the words the workspace CLAUDE.md bans under
"Writing". Some are deliberate quotes.

The Introduction and a list of topics go on the main page. Every other section gets its own
page in a folder named after it (Frankie, 12/11: "Let's do both", pages and subheadings).
A line in the writing that starts with "#### " is a subheading. A section's "Last updated"
date only changes when its text does.

Sources (Frankie, 12/11): they go in one box at the end of each page, each with a date.
A source the text leans on is cited like Wikipedia: put [^key] in the writing where the
citation goes, and start that source's line in the Sources list with [^key]. The page numbers
citations in the order they first appear. Sources nobody cites are listed after them as
further reading.

Read aloud (Frankie, 12/14): a written section gets a player under its text when
build_ai_audio.py has made its MP3. Run that script first when the writing changes.
"""

import datetime
import hashlib
import html
import json
import re
import sys
from pathlib import Path

HOME = Path("automation/thinking-out-loud")
# The contents box is split into groups (Frankie, 12/14), from one person out to the long run.
# Each group is named by its first page. The colors are Claude's choice.
GROUPS = {
    "The Kid Who Loved Robots": ("Up Close", "#f2a65a"),
    "Education": ("Around Us", "#f0d264"),
    "Jobs and Livelihoods": ("Society", "#8bd17c"),
    "Long-Term Safety": ("The Long Run", "#8fb3ff"),
}
CSS = Path(__file__).with_name("ai_pages.css").read_text(encoding="utf-8")
# The read-aloud audio: one file per written section, and a record of the words each one says.
AUDIO_NAME = "read-aloud.mp3"
FINGERPRINTS = Path(__file__).with_name("ai_audio.json")
# From "Writing" in the workspace CLAUDE.md. A warning only.
BANNED = re.compile(
    r"\u2014|\b(?:landed|circling|sits|lives|carries|surfaces|points at|worth doing|worth measuring"
    r"|costs almost nothing|genuinely|honestly|the right worry|this matters|rider|hinge question"
    r"|not about [^.!?]{1,60}?, (?:it['\u2019]s|but) about)\b", re.I)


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


def style_warnings(sections):
    """One line for each em dash or banned word in the writing and the source lines."""
    found = []
    for title, paragraphs, sources in sections:
        for where, texts in (("writing", paragraphs), ("sources", sources)):
            for text in texts:
                for m in BANNED.finditer(text):
                    word = "an em dash" if m.group() == "\u2014" else f'"{m.group()}"'
                    near = text[max(0, m.start() - 30) : m.end() + 30]
                    found.append(f"WARNING: {word} in {title} ({where}): ...{near}...")
    return found


def slug(title):
    """'The Kid Who Loved Robots' -> 'the-kid-who-loved-robots', for #links."""
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def audio_folder(number, title):
    """Where a section's audio goes. Section 0 is the Introduction, on the main page."""
    return HOME if number == 0 else HOME / slug(title)


def spoken_chunks(title, paragraphs):
    """What the player says, as (kind, text) pairs: the writing without its markup. A picture
    and its caption are skipped."""
    chunks = [("heading", title)]
    for text in paragraphs:
        if re.match(r"!\[[^\]]*\]\([^)\s]+\)", text):
            continue
        kind = "heading" if text.startswith("#### ") else "paragraph"
        text = text.removeprefix("#### ")
        text = re.sub(r"\[\^[\w-]+\]", "", text)                # citation marks
        text = re.sub(r"\[([^\]]+)\]\([^)\s]+\)", r"\1", text)   # a link's words, not its address
        text = re.sub(r"\*([^*]+)\*", r"\1", text)               # italics
        text = re.sub(r"(?<=[A-Z])_(?=[A-Z])", " ", text)        # STUDENT_NAME is said as two words
        chunks.append((kind, text))
    return chunks


def fingerprint(chunks):
    return hashlib.sha256(json.dumps(chunks).encode("utf-8")).hexdigest()


def player_html(number, title, paragraphs, out=HOME):
    """The "Listen to this section" player, or nothing when there's no audio to play."""
    folder = audio_folder(number, title)
    if not paragraphs:
        return ""
    # A test build uses its own audio if it made some, and the live audio otherwise.
    mine = out / folder.relative_to(HOME)
    record = FINGERPRINTS
    if out != HOME and (mine / AUDIO_NAME).exists():
        record = out / FINGERPRINTS.name
    elif not (folder / AUDIO_NAME).exists():
        print(f"WARNING: no audio for {title}. Run tools/build_ai_audio.py, then build again.")
        return ""
    made = json.loads(record.read_text(encoding="utf-8")) if record.exists() else {}
    mark = made.get(folder.as_posix(), "")
    if mark != fingerprint(spoken_chunks(title, paragraphs)):
        print(f"WARNING: the audio for {title} no longer matches the text. "
              "Run tools/build_ai_audio.py, then build again.")
    # ?v= changes with the words, so a browser never plays a saved copy of the old audio.
    return ('      <div class="listen">\n'
            '        <p>Listen to this section</p>\n'
            f'        <audio controls preload="none" src="{AUDIO_NAME}?v={mark[:8]}" '
            f'aria-label="Listen to {title}"></audio>\n'
            '      </div>')


def paragraph_html(text, cite):
    """A paragraph that starts with a quote mark is shown as a quote. [^key] becomes [1].
    [text](url) becomes a link; write ( and ) in a url as %28 and %29.
    A paragraph that is ![alt](/path.png) then an optional caption becomes a figure."""
    safe = html.escape(text, quote=False)
    safe = re.sub(r"\[\^([\w-]+)\]", lambda m: cite(m.group(1)), safe)
    img = re.match(r"!\[([^\]]*)\]\(([^)\s]+)\)\s*(.*)$", safe, re.S)
    if img:
        alt, src, caption = img.groups()
        caption = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', caption)
        alt = alt.replace('"', "&quot;")
        cap = f"<figcaption>{caption}</figcaption>" if caption else ""
        return f'      <figure><img src="{src}" alt="{alt}" loading="lazy">{cap}</figure>'
    safe = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', safe)
    if text.startswith("#### "):
        return f'      <h3 id="{slug(text[5:])}">{safe[5:]}</h3>'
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


def section_html(title, paragraphs, old_page, cite, player=""):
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
    if player:
        # Kept out of `body`, so adding or changing audio never moves "Last updated".
        lines.append(player)
    lines.append("    </section>")
    return "\n".join(lines), (date if paragraphs else None)


def sources_html(sources, order):
    """One box at the end of a page: cited sources numbered, then the rest."""
    keyed = dict(split_key(x) for x in sources if split_key(x)[0])
    missing = [k for k in order if k not in keyed]
    if missing:
        sys.exit(f"Cited but not in that page's Sources list: {', '.join(missing)}")
    rest = [x for x in sources if not split_key(x)[0]]
    if not sources:
        return ""
    parts = ['    <section class="box" id="sources">', "      <h2>Sources</h2>"]
    if order:
        items = "\n".join(
            source_html(keyed[k], f' id="ref-{n}"').replace(
                "<li", f'<li', 1).replace(">", f'><a class="back" href="#cite-{n}">^</a> ', 1)
            for n, k in enumerate(order, 1)
        )
        parts.append(f'      <ol class="sources">\n{items}\n      </ol>')
    if rest:
        if order:
            parts.append("      <h3>Further reading</h3>")
        items = "\n".join(source_html(x) for x in rest)
        parts.append(f'      <ul class="sources">\n{items}\n      </ul>')
    parts.append("    </section>")
    return "\n".join(parts)


def render(title, about, depth, inner, extra=""):
    up = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} · Frankie's Projects</title>
  <meta name="description" content="{about}">
  <link rel="icon" type="image/png" href="{up}logo/logo-64.png">
  <link rel="stylesheet" href="/shell.css">
  <style>
{CSS}  </style>
</head>
<body>
  <script src="/shell.js"></script>
  <main>
{inner}
  </main>
  <script src="/sky.js"></script>{extra}
</body>
</html>
"""


def page_body(title, paragraphs, sources, old_page, player=""):
    """A section box and its Sources box, with citations numbered for this page."""
    order, seen = [], set()

    def cite(key):
        if key not in order:
            order.append(key)
        n = order.index(key) + 1
        # Only the first citation of a source gets the id its reference links back to.
        first = "" if n in seen else f' id="cite-{n}"'
        seen.add(n)
        return f'<sup class="cite"{first}><a href="#ref-{n}">[{n}]</a></sup>'

    box, date = section_html(title, paragraphs, old_page, cite, player)
    refs = sources_html(sources, order)
    return box + ("\n\n" + refs if refs else ""), date


def contents_html(sections, here):
    """The contents box at the top of every page (Frankie, 12/11). 'here' is the open page's
    title, or None on the main page. The open page also lists its own subheadings.
    Dates and "Not written yet" are on the pages themselves (Frankie, 12/14)."""
    up = "" if here is None else "../"
    rows = []
    for n, (title, words, _) in enumerate(sections):
        if title in GROUPS:
            # A new group starts here: close the last list, then its colored name and a new list.
            name, color = GROUPS[title]
            rows.append(f'      </ul>\n      <h3 style="--g: {color}">{name}</h3>\n      <ul style="--g: {color}">')
        if n == 0:
            link = "#introduction" if here is None else "../"
        else:
            link = "#" if title == here else f"{up}{slug(title)}/"
        on = ' class="on"' if title == here or (n == 0 and here is None) else ""
        if not words and not on:
            on = ' class="todo" title="Not written yet"'  # greyed out (Frankie, 12/14)
        row = f'        <li><a href="{link}"{on}>{title}</a>'
        if title == here:
            subs = [p[5:] for p in words if p.startswith("#### ")]
            if subs:
                row += "\n          <ul>\n" + "\n".join(
                    f'            <li><a href="#{slug(h)}">{html.escape(h, quote=False)}</a></li>' for h in subs
                ) + "\n          </ul>\n        "
        rows.append(row + "</li>")
    return '    <nav class="box contents">\n      <h2>Contents</h2>\n      <ul>\n' + "\n".join(rows) + "\n      </ul>\n    </nav>"


def main():
    sections = read_sections(Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else HOME
    out.mkdir(parents=True, exist_ok=True)
    for line in style_warnings(sections):
        print(line)
    index = HOME / "index.html"
    old_index = index.read_text(encoding="utf-8") if index.exists() else ""

    (intro_title, intro_words, intro_sources), topics = sections[0], sections[1:]

    # First pass: each topic's body and date, before the pages are written.
    built = []
    for number, (title, words, sources) in enumerate(topics, 1):
        path = HOME / slug(title) / "index.html"
        old = (path.read_text(encoding="utf-8") if path.exists() else "") + old_index
        body, _ = page_body(title, words, sources, old, player_html(number, title, words, out))
        built.append((title, words, out / slug(title) / "index.html", body))

    for n, (title, words, path, body) in enumerate(built):
        # Previous and Next under every page (Frankie, 12/11). Before the first topic is the
        # Introduction on the main page.
        if n == 0:
            links = [f'<a href="../">&larr; Previous: {intro_title}</a>']
        else:
            prev = built[n - 1][0]
            links = [f'<a href="../{slug(prev)}/">&larr; Previous: {prev}</a>']
        if n + 1 < len(built):
            nxt = built[n + 1][0]
            links.append(f'<a class="next" href="../{slug(nxt)}/">Next: {nxt} &rarr;</a>')
        inner = f"""    <header>
      <img class="pixel ai" src="../../../icons/automation.png" alt="">
      <div>
        <h1>{title}</h1>
        <p><a href="../">Thinking Out Loud About AI</a></p>
      </div>
    </header>

{contents_html(sections, title)}

{body}

    <nav class="pager">{" ".join(links)}</nav>"""
        path.parent.mkdir(exist_ok=True)
        path.write_text(render(f"{title} · Thinking Out Loud About AI",
                               f"Frankie on AI: {title}.", 3, inner), encoding="utf-8")
        print(f"{'written' if words else 'empty':8} {title}")

    body, _ = page_body(intro_title, intro_words, intro_sources, old_index,
                        player_html(0, intro_title, intro_words, out))
    inner = f"""    <header>
      <img class="pixel ai" src="../../icons/automation.png" alt="">
      <div>
        <h1>Thinking Out Loud About AI</h1>
        <p>A developing view, not a final answer.</p>
      </div>
    </header>

{contents_html(sections, None)}

{body}

    <nav class="pager"><a class="next" href="{slug(topics[0][0])}/">Next: {topics[0][0]} &rarr;</a></nav>"""
    # Old links like #creativity-and-art go to that topic's own page now.
    names = ", ".join(f'"{slug(t)}"' for t, _, _ in topics)
    extra = f"""
  <script>
    if ([{names}].includes(location.hash.slice(1))) location.replace(location.hash.slice(1) + "/");
  </script>"""
    (out / "index.html").write_text(render("Thinking Out Loud About AI",
                            "Frankie's developing view on the debate around AI.", 2, inner, extra),
                     encoding="utf-8")
    print(f"{'written':8} {intro_title} (main page)")


if __name__ == "__main__":
    main()
