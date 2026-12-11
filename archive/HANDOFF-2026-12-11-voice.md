# Handoff, Fri 2026-12-11, work PC, clocked out 12:57 PM

The session that wrote Frankie's voice guide and published Productivity. The handoff before this
one is `archive/HANDOFF-2026-12-11-automation.md`; its notes on how the page is built still
stand.

## What exists now

- **Live and checked:** `automation/thinking-out-loud/` has three written sections: Introduction,
  The Kid Who Loved Robots, and Productivity (new today, about 1,500 words). The other four say
  "Not written yet". The Education box gained its sources list today, because they were already
  in the draft.
- **Voice guide:** `docs/thinking-out-loud/voice.md` in `claude-workspace`. Read all of it
  before writing or editing his text.
- **How sections get written now (Frankie, 12/11):** Claude interviews him, one question at a
  time, and saves his answers word for word; then builds the section from his own sentences.
  Productivity's interview, the draft built from it, and the sources found are in
  `docs/thinking-out-loud/interview-productivity.md`. He then edits the draft file himself.
- **Lessons from Productivity, already in the guide:** the reader never sees the questions, so
  answers that only talk back to a question get cut or set up. His big example (building a game
  and site without code) was missing until he noticed, because it was in his email and never
  came up in the interview. Before writing, check the section's plan against the answers.
- **The r/aiwars thread** is filed in `docs/thinking-out-loud/` as a PDF and as sorted notes.
  Creativity's notes point to them.
- **Publishing:** `python tools/build_ai_pages.py "../Thinking Out Loud About AI.md"`, check the
  page in the browser pane, commit, push, then check the live page. Pages takes about a minute.
  The sandbox's curl can't see the live site (it gets an empty reply); use the browser pane.

## Clock-out suggestion (a rule a script could check)

The voice guide's "Check before he sees it" is mostly mechanical: no em dashes, semicolons or
exclamation marks, no banned words, no comma before a plain list's "and", no "you" in source
summaries (last handoff's suggestion, still not built). A `tools/check_voice.py` could run on a
section before `build_ai_pages.py` publishes it and list the lines that break a rule. It should
only flag, never fix: his own words may break a rule on purpose ("honestly" is his). Propose it.

## Not raised with Frankie

- Draft edits: commit Claude's edit to the draft at once with a message, so the history keeps his
  typing ("auto-sync" commits) apart from Claude's. Check that VS Code shows no unsaved marker
  first. Today no conflicts happened.
- A test agent wrote Productivity from notes alone using the guide: mechanics right, voice flat.
  That's why the guide now says interview first. Its smaller gripes (numerals, hyphens in tool
  names, quote punctuation) wait until a real section raises them.
- `pocock-transcript.txt` is still in the workspace root's `inbox/`. Not this repo's; left alone.

## Next

1. Productivity's sources list still has only the two studies from before. The Oblivion and
   "AI addiction" sources are in the interview file; read the addiction ones before they go on.
   Open: whether the Oblivion paragraph moves to a later safety section (asked once, not
   answered; don't ask again unless he brings it up).
2. His point about coders who love coding versus people who just want to build things: saved for
   Jobs and Livelihoods or Education.
3. Next section: interview him for one of Creativity and Art, Education, Jobs, The Environment.
   Creativity already has his r/aiwars words to start from.
4. File the r/antiai PDF like the r/aiwars one when he drops it.
5. The Kid Who Loved Robots still needs the part it started with (excited, alone in it, the
   taboo), and the clanker skits.
6. The book list at the bottom of the draft isn't published. Ask if it goes on the page.
7. The Introduction says "These pages"; it's one page now. His words, so he decides.
