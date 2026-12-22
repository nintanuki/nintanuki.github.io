"""Checks the data in app-scoreboard/index.html.

    python tools/check_scoreboard.py [private-words file]

Every app needs 7 fit scores and 4 worth scores of 0 to 2, every citation has to be in
SOURCES, and the page can't name anything private. This repo is public, so the private words
are not listed here: put them one per line in "private-words.txt" in the folder above this
repo (or give another file). Without that file only the machine names below are looked for.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOLDER = ROOT / "app-scoreboard"
WORDS_FILE = ROOT.parent / "private-words.txt"
# Machine names that this repo's own notes already show.
MACHINES = ["falkor", "hal"]
SCORES = {"s": 7, "w": 4}
STRING = r'"(?:\\.|[^"\\])*"'


def js_array(page, name):
    """The array assigned to `const name`, read as JSON. Handles bare keys and trailing commas."""
    found = re.search(rf"^const {name} = (\[.*?\n\]);", page, re.S | re.M)
    if not found:
        sys.exit(f"ERROR: can't find 'const {name}' in the page")
    # Strings match first and are kept as they are, so nothing inside one is changed.
    text = re.sub(rf"({STRING})|([{{,]\s*)([A-Za-z_]\w*)\s*:",
                  lambda m: m.group(1) or f'{m.group(2)}"{m.group(3)}":', found.group(1))
    text = re.sub(rf"({STRING})|,(\s*[\]}}])", lambda m: m.group(1) or m.group(2), text)
    try:
        return json.loads(text)
    except json.JSONDecodeError as error:
        sys.exit(f"ERROR: can't read 'const {name}': {error}")


def check_data(page):
    errors = []
    ids = [source[0] for source in js_array(page, "SOURCES")]
    errors += [f"SOURCES has two '{i}' entries" for i in sorted(set(ids)) if ids.count(i) > 1]
    apps = [app for group in js_array(page, "groups") for app in group["apps"]]
    for app in apps:
        for key, count in SCORES.items():
            scores = app.get(key)
            if (not isinstance(scores, list) or len(scores) != count
                    or any(type(x) is not int or x not in (0, 1, 2) for x in scores)):
                errors.append(f"{app['name']}: '{key}' should be {count} scores of 0 to 2, not {scores}")
        errors += [f"{app['name']}: cites '{c}', which isn't in SOURCES"
                   for c in app.get("cite", []) if c not in ids]
    # The "Gave to Trump" sources, and the numbered links written straight into the page.
    trump = re.search(r"const TRUMPSRC = \{(.*?)\};", page)
    errors += [f"TRUMPSRC uses '{c}', which isn't in SOURCES"
               for c in re.findall(r'"([^"]*)"', trump.group(1) if trump else "") if c not in ids]
    errors += [f"the page links to source {n}, and there are only {len(ids)}"
               for n in re.findall(r'href="#src-(\d+)"', page) if not 1 <= int(n) <= len(ids)]
    return errors, len(apps)


def check_private(words):
    errors = []
    for path in sorted(FOLDER.glob("*.html")) + sorted(FOLDER.glob("*.js")):
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            errors += [f"{path.name} line {number} has the private word '{w}'" for w in words
                       if re.search(rf"(?<!\w){re.escape(w)}(?!\w)", line, re.I)]
    return errors


def main():
    given = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    words_file = given or WORDS_FILE
    words = list(MACHINES)
    if words_file.is_file():
        lines = words_file.read_text(encoding="utf-8-sig").splitlines()
        words += [w.strip() for w in lines if w.strip() and not w.startswith("#")]
    elif given:
        sys.exit(f"ERROR: no such private-words file: {given}")
    else:
        print(f"note: no {words_file.name} above the repo, so only machine names were looked for")
    errors, count = check_data((FOLDER / "index.html").read_text(encoding="utf-8"))
    errors += check_private(words)
    for line in errors:
        print(f"ERROR: {line}")
    print(f"{count} apps checked: {len(errors)} errors")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
