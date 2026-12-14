# Handoff, Fri 2026-12-11, cloud session, clocked out 20:56 UTC

The session that wrote Creativity and Art by interview and split Thinking Out Loud into a page
per topic. A parallel session did the sidebar, What's new and Game Corner; its handoff is
`archive/HANDOFF-2026-12-11-sidebar.md` and its "Next" items 1 and 2 still stand. A third
session, merged in here, did the two guides ("The guides session" below).

## What exists now (all live and checked on the live site)

- **Creativity and Art** is written and published: about 1,500 words, built from his r/aiwars
  post and four interview answers. The interview, Draft 1 and a list of what was cut and kept
  for later are in `claude-workspace/docs/thinking-out-loud/interview-creativity.md`. Check that
  cut list before writing any other section (Frankie: "Everything you take out keep in mind").
- **The Introduction** no longer promises both sides on every topic. It says he will eventually
  address every argument and aspect of the AI conversation.
- **A page per topic** (`automation/thinking-out-loud/<topic>/`). The main page has a Contents
  box, the Introduction and its sources. Every page: Contents at the top (the open topic in white
  with its subheadings), Sources at the bottom, Previous and Next links. Old `#topic` links
  redirect.
- **Subheadings** (his titles) in Productivity and Creativity. In the draft a subheading is a line
  starting `#### `.
- **Citations** like Wikipedia: `[^key]` in the text, and the source line in that section's
  Sources list starts with `[^key]`. Uncited sources show as "Further reading". Two so far:
  Ebert (Creativity) and the Oblivion story (Productivity, The Escapist, 2021). The builder
  stops with an error if a key is cited but missing.
- **Every source has a date**, most with a month.
- Voice guide and `STATUS.md` updated with his calls.

## The guides session (also live and checked)

- **AI for Not-Computer People** (`automation/guides/ai-for-not-computer-people/`) and **AI for
  Not-Computer Teachers** (`education/ai-for-not-computer-teachers/`): two versions of one guide,
  sharing `guide.css` and `guide.js`. Teachers adds district policy and FERPA, student codes
  instead of names, "You're still the teacher" (check every grade), classroom examples, and
  students and AI (tutor, not ghostwriter). Both have a "Last checked December 2026" line.
- **For Teachers page** (`education/`); the sidebar's Education entry links there now.
- Frankie's calls are in `STATUS.md` under **Guides** (12/11): adaptable by anyone, nothing about
  how he uses AI himself; everything AI makes gets checked; the Lesson Planning Punch List stays off.
- Not raised: two private artifacts, "How Frank Uses Claude" and "How My Claude Code Setup Works",
  could feed "How I Use AI" or a third guide. Both are dated, and the first has personal details
  that can't go public as is.
- Clock-out suggestion: `check_site.py` (on `TODO.md`, added there) could warn when a page's
  "Last checked" date is more than three months old. Recheck the guides around March 2027.

## Saved, not written in yet

- Productivity notes: he looks at the code anyway, and it keeps following his rules and his
  style. Goes in Vibe coding.
- Draft, "Later pages": a Hugging Face incident he found cool, with the Simpsons "I for one
  welcome our new robot overlords" joke. He didn't say which incident; ask.

## Things learned

- He stops a rewrite that "got acerbic" and asks to neutralize it without diluting it. What
  worked: cut the guesses about people's motives, keep his feeling as his, and turn it on himself.
- Check facts in his memories gently and offer the fix: Journey came after Ebert's 2010 post, so
  "Flower or Braid".
- Another session pushed to `main` twice while this one worked. Fetch and merge right before
  every push.
- The Axios "AI addiction" article and some IEA pages refuse automated readers (403).

## Clock-out suggestion (a rule a script could check)

New rule this session: every source has a date. `build_ai_pages.py` could warn about any Sources
line with no year, the same way it already stops on a missing citation key. `check_voice.py` and
`check_site.py` (in `TODO.md`) are still waiting too.

## Next

1. The addiction line in Productivity has no citation. Someone has to actually read the Axios
   piece (April 2026) before it is cited; the Vellum post that cites it is a company blog.
2. Not on What's new: the page per topic and Creativity. His rule is new games, pages and
   features only. Ask if the split counts.
3. Still open from before: coders who love coding vs people who just want to build things; the
   next interview (Education, Jobs, or The Environment); file the r/antiai PDF; The Kid Who Loved
   Robots' missing part; the unpublished book list; the Introduction's "These pages" (it is
   several pages again now, so it reads right).
4. Burnout and AI playtesting (cut from Creativity) may fit Productivity.
