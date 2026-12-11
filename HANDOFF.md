# Handoff, Fri 2026-12-11, cloud session (from mobile), clocked out 10:40 AM

The session that opened the Automation section. The handoff before this one is
`archive/HANDOFF-2026-12-10-site.md`; its "Next" list still stands.

## What exists now (all live and checked)

- **Front page:** the Automating with AI card is a link to `/automation/` ("Read").
- **`automation/index.html`:** three boxes. Thinking Out Loud About AI links on; How I Use AI and
  Guides and Tutorials say "Coming soon".
- **`automation/thinking-out-loud/index.html`:** one page. Contents box, then one box per section,
  each with its own "Last updated" date and its sources. Order: Introduction, The Kid Who Loved
  Robots, Productivity, Creativity and Art, Education, Jobs and Livelihoods, The Environment.
  Only the first two have Frankie's text; the rest say "Not written yet".
- **The drafts:** `Thinking Out Loud About AI.md` at the root of the private `claude-workspace`
  repo (whitelisted in its `.gitignore`). Each `## Page:` is one section. Only the text between the
  `====` bars and the `### Sources` list go public; `### Notes` stay private.
- **Publishing:** from this repo's root,
  `python tools/build_ai_pages.py "../Thinking Out Loud About AI.md"`, check the page, commit,
  push. Styles are in `tools/ai_pages.css`. A section's date changes only when its text does.
- **Private reference:** Frankie's district email thread about coding certifications is filed at
  `claude-workspace/docs/thinking-out-loud/coding-certifications-email-2026-11.pdf`. It names
  colleagues: never quote it on the site. What's useful from it is already in the draft's notes.

## Clock-out suggestion (a rule a script could check)

The source summaries under each section are Claude's notes and they go public. One was written to
Frankie ("which may help you see your friends' view isn't unusual") and reached the live page
before it was caught. `build_ai_pages.py` could refuse any source line with "you" or "your" in its
own words (outside a link's title) and name the line. Not built; propose it.

## Not raised with Frankie

- The six separate section pages were live for under an hour, then removed when he chose one
  page. Their old addresses now 404. Nothing links to them.
- Twice his VS Code had an unsaved, older copy of the draft open while Claude edited the file.
  Both times he was told to close with Don't Save, and his new lines were carried over by hand.
  If he writes while Claude edits, expect it again.
- Reddit refused downloads from the cloud session (403), and the session's safety check blocked
  another try. Frankie will drop PDFs of two threads (r/aiwars and r/antiai) in the
  claude-workspace inbox. Private reference only; no usernames on the site.

## Next

1. File the two Reddit PDFs from the claude-workspace inbox and add what's useful to the
   draft's notes.
2. Frankie writes Productivity next, from the plan in its notes (memory and executive dysfunction,
   Claude as secretary, "what do people even use it for", the Star Trek computer and holodeck).
3. The Kid Who Loved Robots still needs the part it started with (excited, alone in it, the
   taboo), and the clanker skits. He may move the robot rights part to its own section.
4. The book list at the bottom of the draft isn't published. Ask if it goes on the page.
5. The Introduction says "These pages"; it's one page now. His words, so he decides.
