"""Checks what a paragraph can forget (Frankie, 12/11: TODO.md).

    python tools/check_site.py

Errors (exit code 1): a menu link in shell.js with no page behind it, or a page without the
site's shell. Warnings (exit code 0): "What's new" looks behind the last page change, or a
"Last checked" date is more than three months old.
"""

import datetime
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Menu links that are another repo's own Pages site, so there is no page for them here.
OTHER_REPOS = {"/ants/": "ants", "/games/": "games", "/nuitai/": "nuitai"}
# Pages that don't load the shell on purpose. A name ending in "/" is a whole folder.
STANDALONE = {
    "odin-landing-page/": "a course project with its own look",
    "odin-recipes/": "a course project with its own look",
    "ask-data/": "a standalone page, hidden from search engines",
    "Skills.html": "a sheet made by the workspace's tools/spellsheet.py",
}
SHELL = {
    "/shell.js": re.compile(r"""<script[^>]*\ssrc=["']/shell\.js["']"""),
    "/shell.css": re.compile(r"""<link[^>]*\shref=["']/shell\.css["']"""),
}


def git(*args):
    return subprocess.run(["git", "--no-optional-locks", "-C", str(ROOT), *args],
                          capture_output=True, text=True, check=True).stdout.strip()


def standalone(name):
    return any(name == s or (s.endswith("/") and name.startswith(s)) for s in STANDALONE)


def month_date(month, day, year):
    return datetime.datetime.strptime(f"{month} {day} {year}", "%B %d %Y").date()


def check_links(errors):
    shell = (ROOT / "shell.js").read_text(encoding="utf-8")
    projects = re.search(r"const PROJECTS = \[(.*?)\n  \];", shell, re.S)
    if not projects:
        errors.append("shell.js: can't find the PROJECTS list")
        return
    for link in re.findall(r"""\blink:\s*["'](/[^"']*)["']""", projects.group(1)):
        if link not in OTHER_REPOS and not (ROOT / link.strip("/") / "index.html").is_file():
            errors.append(f"shell.js links to {link}, which has no index.html here")


def check_shell(pages, errors):
    for name, text in pages.items():
        if standalone(name):
            continue
        for wanted, tag in SHELL.items():
            if not tag.search(text):
                errors.append(f"{name} doesn't load {wanted}")


def check_whats_new(warnings):
    front = (ROOT / "index.html").read_text(encoding="utf-8")
    dates = [month_date(*m) for m in re.findall(r"<h2>([A-Z][a-z]+) (\d{1,2}), (\d{4})</h2>", front)]
    if not dates:
        warnings.append("index.html: no dated What's new entry found")
        return
    try:
        changed = git("log", "-1", "--format=%cs", "--", "*.html",
                      *(f":(exclude){s.rstrip('/')}" for s in STANDALONE))
    except (OSError, subprocess.CalledProcessError):
        warnings.append("git didn't answer, so What's new wasn't checked")
        return
    if changed and max(dates) < datetime.date.fromisoformat(changed):
        warnings.append(f"What's new stops at {max(dates)}, but a page changed on {changed}. "
                        "Add a line only if it was a new page or feature.")


def check_last_checked(pages, warnings, today):
    for name, text in pages.items():
        # "Last checked December 2026" or "Last checked December 11, 2026"
        for month, day, year in re.findall(r"Last checked ([A-Z][a-z]+)(?: (\d{1,2}),)? (\d{4})", text):
            then = month_date(month, day or 1, year)
            months = (today.year - then.year) * 12 + today.month - then.month
            # Past the third month, or past the day in it when the date has one.
            if months > 3 or (months == 3 and day and today.day > then.day):
                warnings.append(f"{name}: last checked {month} {year}, over three months ago")


def main():
    # Committed and not-yet-committed pages, skipping whatever git ignores (the inbox).
    names = git("ls-files", "--cached", "--others", "--exclude-standard", "*.html").splitlines()
    pages = {n: (ROOT / n).read_text(encoding="utf-8") for n in names if (ROOT / n).is_file()}
    errors, warnings = [], []
    check_links(errors)
    check_shell(pages, errors)
    check_whats_new(warnings)
    check_last_checked(pages, warnings, datetime.date.today())
    for line in errors:
        print(f"ERROR: {line}")
    for line in warnings:
        print(f"WARNING: {line}")
    print(f"{len(pages)} pages checked: {len(errors)} errors, {len(warnings)} warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
