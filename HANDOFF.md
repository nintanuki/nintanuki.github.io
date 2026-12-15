# Handoff, Tue 2026-12-15, work PC `13618BD7K44`, clocked out 10:50 AM

A morning interview for Thinking Out Loud, run from the workspace root. Yesterday evening's handoff
is `archive/HANDOFF-2026-12-14-evening.md`, and the full rewrite's is
`archive/HANDOFF-2026-12-14-full-rewrite.md`; its "Things learned" still hold, so read them before
writing any essay text.

Frankie said the next sitting will be a cloud session.

## Done, live

- **Accessibility is written and published,** from an interview. Five pages are written now. It has
  three subheadings and a read-aloud player (3:07).
- One paragraph of the draft was held back (Claude's choice, and he was told). It and the reason are
  in the draft's Notes for that page, under "HELD OFF THE SITE". It needs his answer.
- Two calls of his about what the essays may say are in that page's Notes and in `voice.md`
  (12/15). Read both before writing another page. `STATUS.md` only points to them, because this repo
  is public.

## How this page was built (do it this way on a machine with auto-sync)

Auto-sync is installed for this repo on the work PC. It pushes every two minutes, so a build made in
this folder is live before anyone has looked at it. This time the repo was copied to a scratch
folder (without `.git`), both builders were run there, the page was checked in the browser pane, and
only then were `automation/` and `tools/ai_audio.json` copied back.

The builders, run from the repo root (or the scratch copy), in this order:
`python tools/build_ai_audio.py "<path to the draft>"`, then
`python tools/build_ai_pages.py "<path to the draft>"`. The audio needs
`pip install edge-tts lameenc`. A cloud session probably can't reach the voice service; if it can't,
write the text, leave the build for a PC, and say so.

## Where things are (in `claude-workspace`)

- `Thinking Out Loud About AI.md`: the draft. Each page's Notes hold his answers word for word.
- `docs/thinking-out-loud/voice.md`: the essay standard. Log entries for 12/15 are new.
- `docs/thinking-out-loud/review-2026-12-14.md`, Part 5: sources and interview questions for every
  unwritten page.

## Clock-out suggestion (a rule a script could check)

New: `build_ai_pages.py` and `build_ai_audio.py` could take an output folder, so a test build doesn't
need a copy of the repo. Rule 2 of `CLAUDE.md` (check before it's live) can't be kept any other way
where auto-sync runs. Carried: `tools/who_wrote.py "phrase"` in `claude-workspace`; the clock out
skill checking whether `HANDOFF.md` changed in the last hour; the page builder warning on an em dash
or a banned word.

## Next

1. **His answer on the held paragraph** (draft, Accessibility Notes). One question, asked once.
2. **Accessibility's open lines:** "What would change my mind" was asked and not answered, so it's a
   placeholder. "How other disabled people use it" has sources waiting (review file, 5.9) and no
   story of his. The page names the Productivity page without linking it.
3. **Nobody has heard the new audio.** Check "Giancarlo Esposito", "LLM" and "AI BAD RAWR" by ear,
   on top of yesterday's list: Megaman, R2D2, HAL 9000, GlaDOS, Chappie, SETI, LLMs, Nuitai,
   Karpathy, PixelLab.
4. **Then AI Companionship and Privacy,** by interview. His first thought on each is in its Notes.
5. **Education** has new raw material from today (a comparison he made, with Claude's reading of it,
   which he confirmed). Its first question still waits: what do you tell your students about AI in
   the first week of class? The district email thread is private; colleagues' views in general terms
   only.
6. **The Introduction** has new raw material too: why saying "I don't know" is a good thing, and
   what it feels like to talk about this at all. Where it goes is his call.
7. A second ChatGPT analysis nobody has gone through:
   `docs/thinking-out-loud/chatgpt-editorial-analysis-2026-12-14.pdf`. It quotes text from before
   the rewrite, so check each suggestion against the live pages first.
8. Productivity's open Outline lines (review file, 2.8 and 2.10). Long-Term Safety: check the Hugging
   Face follow-up first (2.9). Creativity's open Outline lines.
9. Still open from before: coders who love coding vs people who just want to build, the r/antiai
   PDF, the unpublished book list.
10. Auto-sync isn't installed for this repo on falkor (it is on the work PC). See "How this page was
    built" before installing it there.
11. The branch `claude/quirky-feynman-8h80ck` is merged and can be deleted. Seven other `claude/*`
    branches on GitHub weren't checked.
