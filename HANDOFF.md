# Handoff, Mon 2026-12-14, cloud session, clocked out 17:50 UTC

Thinking Out Loud: the structure moves from the 12/13 pacing plan, a cleanup pass on Productivity
and Creativity, links, and a vibe coding paragraph with Karpathy's post. Everything below is live
and was checked on the live site. The last handoff is `archive/HANDOFF-2026-12-11-creativity.md`;
its open items are carried below.

## Done

- **Moves** (each shown to Frankie as a before and after first): the sandwich and Picasso part went
  from Productivity to "The 'art' debate" (before the "picking up a pencil" paragraph), "Online I see"
  went last in "Lazy or working smarter", and "Is it stealing?" now comes before "The new cultural
  taboo", whose lead-in became "If I showed an image I made to someone". Move 4 (Oblivion to
  Long-Term Safety) was skipped: that page is empty, so it waits until it's written. The pacing plan
  in `claude-workspace/docs/thinking-out-loud/` marks each move.
- **Cleanup pass** on Productivity and Creativity: run-ons split, repeats cut, casual spots made
  more mature, jokes and his sayings kept. His definition of "professional" is in the voice guide's
  log (12/14). Cut at his yes: the Eco line "the enemy is at the same time too strong and too weak";
  "too advanced" became "too advanced and dangerous". "some artists" replaced the scare quotes.
- **Links in essay text.** `build_ai_pages.py` turns `[text](url)` in a paragraph into a link (write
  ( and ) in a url as %28 and %29). First mention only; rule in `STATUS.md`.
- **Vibe coding paragraph** in Productivity, drafted by Claude at Frankie's ask and approved:
  Karpathy's post, the disagreement over what counts, the "one drop rule" line (his, deliberate),
  and Big Walk. Sources `[^karpathy]` and `[^bigwalk]`.
- **Figures.** A paragraph that is `![alt](/path.png) caption` becomes a figure. Karpathy's post is
  `automation/thinking-out-loud/images/karpathy-vibe-coding.png`, from his own screenshot.
- Long-Term Safety notes: the Hugging Face incident is the July 2026 breach (he confirmed). Productivity
  notes: Slotbound, for later (check its figures first).
- Frankie: the page per topic split does **not** go on What's new.

## Things learned

- He likes a before and after for every move, then "yes merge it". After a few he said "move
  everything you think makes sense".
- The website's `inbox/` never syncs, so a cloud session can't see what he drops there. For a cloud
  session, files go in `claude-workspace/inbox/` (private, syncs).
- X blocks automated readers. Ask him for a screenshot of a post instead.

## Clock-out suggestion (a rule a script could check)

New this session: images in the essays. `build_ai_pages.py` could stop with an error when a figure's
path doesn't exist in the repo, the way it already stops on a missing citation key. It could also
refuse a link inside a `####` subheading, which would break the Contents link.

## Next

1. **Cleanup pass on the Introduction and The Kid Who Loved Robots.** Frankie said yes; it waits for
   the next sitting. Same rules as Productivity: fix run-ons, make casual spots more mature, keep
   jokes, never stiff ("one must attempt to save one's time" is "obnoxious").
2. The addiction line in Productivity still has no citation (Axios, April 2026, not yet read).
3. Then: the next interview (Education, Jobs, or The Environment), or Slotbound when he wants it.
4. Still open from before: coders who love coding vs people who just want to build; file the
   r/antiai PDF; The Kid Who Loved Robots' missing part; the unpublished book list; burnout and AI
   playtesting (cut from Creativity) may fit Productivity.
