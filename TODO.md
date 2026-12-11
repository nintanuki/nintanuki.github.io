# TODO

Things Frankie asked to keep on the list. Newest at the bottom.

- [ ] **`tools/check_site.py`** (Frankie, 12/11): a script that checks what a paragraph can forget.
  - Every local link in `shell.js`'s `PROJECTS` list has an `index.html` behind it.
  - Every `.html` page in the repo loads `/shell.js` and `/shell.css`.
  - Warn when the newest "What's new" date on the front page is older than the last commit that
    changed a page.
  - Warn when a page's "Last checked" date is more than three months old (the guides; Claude's
    suggestion, 12/11).
