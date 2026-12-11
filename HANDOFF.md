# Handoff, Fri 2026-12-11, cloud session (from mobile), clocked out 10:40 AM

The session that opened the Automation section. The handoff before this one is
`archive/HANDOFF-2026-12-10-site.md`; its "Next" list still stands.

## Since then, same day, work PC (not a clock out)

Nothing on the site changed. All of this is notes.

- **His voice guide exists:** `docs/thinking-out-loud/voice.md` in `claude-workspace`. Read all of
  it before writing or editing his text. It also says how the essays get written from here on,
  and it ends with the questions still open for Frankie.
- **How it was built:** the draft's history in `claude-workspace` separates his typing ("auto-sync"
  commits) from Claude's edits (commits with a message). Keep it that way: commit any edit Claude
  makes to the draft at once, with a message.
- **The r/aiwars thread is filed** in the same folder, as a PDF and as notes sorted for the
  Creativity and Art section. The draft's Notes don't mention it yet, because the draft was open
  in his editor. The r/antiai PDF hasn't been dropped.
- **The degree line in the Introduction** was asked about and answered on 12/11. His wording
  stands; don't raise it again.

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

1. Productivity is live (12/11, Frankie said publish), written from an interview with him
   (`docs/thinking-out-loud/interview-productivity.md`) and edited by him. Its sources list
   still has only the two studies from before; the Oblivion and "AI addiction" sources in the
   interview file aren't on the page and the addiction ones haven't been read yet. Open: whether
   the Oblivion paragraph moves to a later safety section.
2. File the r/antiai PDF like the r/aiwars one when he drops it. Creativity's notes already
   point to the r/aiwars notes.
3. The Kid Who Loved Robots still needs the part it started with (excited, alone in it, the
   taboo), and the clanker skits. He may move the robot rights part to its own section.
4. The book list at the bottom of the draft isn't published. Ask if it goes on the page.
5. The Introduction says "These pages"; it's one page now. His words, so he decides.
