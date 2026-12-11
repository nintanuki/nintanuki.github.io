# Handoff, Fri 2026-12-11, cloud session, clocked out 3:57 PM

The session that put two guides on the site and opened the For Teachers page. The handoff before
this one is `archive/HANDOFF-2026-12-11-sidebar.md`; its "Next" list still stands (copied below).
Other sessions were working on Thinking Out Loud at the same time; this one didn't touch it.

## What exists now (live and checked on nintanuki.github.io)

- **AI for Not-Computer People:** `automation/guides/ai-for-not-computer-people/`. Linked from
  the Automation page's Guides box and the sidebar. Started as a private claude.ai artifact
  (Sept 24); outdated parts fixed (model names dropped, Cowork steps checked against Anthropic's
  help pages), a "Check it" line on every example, a "Last checked December 2026" line on top.
- **AI for Not-Computer Teachers:** `education/ai-for-not-computer-teachers/`. Same chapters,
  rewritten for teachers: district policy and FERPA, student codes instead of names, a
  "You're still the teacher" section (check every grade), classroom examples, students and AI
  (tutor, not ghostwriter). No Git bonus.
- **For Teachers page:** `education/`. The sidebar's Education entry now links there.
- Both guides share `guide.css` and `guide.js` (the Copy buttons) at the root.
- What's new has a line for them. Frankie's calls are in `STATUS.md` under **Guides** (12/11).

## Frankie's calls this session (also in STATUS.md)

- Two versions of one guide, People and Teachers. Anyone can adapt them: nothing about how he
  uses AI himself, no project names.
- Everything AI makes gets checked. If AI helps grade, the teacher checks every grade; it speeds
  the work up but doesn't take the responsibility.
- The Lesson Planning Punch List stays off the site.

## Not raised with Frankie

- Two other private artifacts, "How Frank Uses Claude" (Oct 6) and "How My Claude Code Setup
  Works" (Oct 9), could feed the "How I Use AI" box or a third guide ("Your First Claude Code
  Project"). Both are dated (five repos, clock in/out before skills) and the first has personal
  details that can't go public as is. He didn't pick them up this time.
- For Teachers lives in this repo. STATUS used to say "own repo later"; it now says "if it grows."

## Clock-out suggestion (a rule a script could check)

The guides say "Last checked December 2026" because the Cowork steps go stale. The
`tools/check_site.py` on `TODO.md` could also warn when any page's "Last checked" date is more
than three months old, so the guides get rechecked before they mislead someone.

## Next

1. Recheck both guides around March 2027 (the "Last checked" line).
2. Ask about the sidebar on Game Corner, if he brings Game Corner up.
3. More Game Corner games: Breakout, Pong, Snake, Runner are the easy ones (each needs the async
   loop fix). The tribute copies of commercial games carry takedown risk on a public page; he was told.
4. Thinking Out Loud, still open: Productivity's extra sources; coders who love coding versus
   people who want to build things; interview him for the next section (Education, Jobs or The
   Environment); file the r/antiai PDF; The Kid Who Loved Robots' missing part; the unpublished
   book list; "These pages".
