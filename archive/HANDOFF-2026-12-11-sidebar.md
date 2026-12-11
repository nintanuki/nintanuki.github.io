# Handoff, Fri 2026-12-11, cloud session, clocked out 3:00 PM

The session that gave the site Nuitai's sidebar and a What's new front page, and put two more
games in Game Corner. The handoff before this one is `archive/HANDOFF-2026-12-11-voice.md`; its
"Next" list for Thinking Out Loud still stands (copied below).

## What exists now (all live and checked)

- **Sidebar on every page:** `shell.js` draws it and `shell.css` styles it; each page loads
  `/shell.js` first thing in `<body>`. Logo and name at the top, the projects by kind (Ants,
  Automation, Education, Games, Music, Worldbuilding), hover boxes with each project's name and
  description, and at the foot the AI art and Animation switches, Credits and legal, and the
  date (from `document.lastModified`, which is when Pages last published). Phones get a Menu bar.
  The project list is the `PROJECTS` array at the top of `shell.js`.
- **`sky.js`** no longer makes its own button; it uses the sidebar's `#motion-btn`.
- **Front page** is "What's new", one box per day, newest first. Entries before today were
  rebuilt from git history. Add a line whenever something ships.
- **`credits/`**: Frankie's own work, how AI was used, tools. Modeled on Nuitai's credits page.
- **Automation page:** Guides, How I Use AI, Thinking Out Loud (that order, Frankie).
- **`tools/build_ai_pages.py`** writes the sidebar into the essay page too. Not re-run this
  session (the draft is in `claude-workspace`); the generated page was edited to match by hand,
  and `tools/ai_pages.css` still matches the page's inline CSS.
- **Game Corner** (`nintanuki/arcade-cabinet`, merged to main): renamed from Coding Club Arcade on
  the website only, Ms. Fishy and Game of the Amazons playable in the browser, and a card linking
  to `/nuitai/game.html` ("A game in the style of a classic 16-bit SNES-era JRPG"). Both games
  tested in Chromium. Amazons' restart no longer nests one game loop inside another. Changelogs
  in that repo updated.

- **Merged in another session's work:** Creativity and Art (with the "Flower or Braid" fix) was
  published to Thinking Out Loud by a parallel session. It kept the sidebar. It is not on
  What's new: Frankie's rule is new games, pages and features only (see `STATUS.md`).
- **`TODO.md`** started (Frankie): first item is `tools/check_site.py`.

## Things learned

- Browsers keep Pages files up to 10 minutes. Frankie saw old pages and a blank Animation
  button until a hard refresh (Ctrl+F5). Expect it after every publish.
- Arcade deploys: never "re-run failed jobs" on its Pages workflow. The re-run uploads a second
  `github-pages` artifact and the deploy refuses. Start a fresh run instead (workflow_dispatch).
  The first failure was GitHub's own ("try again later").
- The cloud sandbox's curl and Playwright could reach the live site this time.

## Not raised with Frankie

- The AI art switch hides the logo too (its tail is PixelLab's). Said once, he didn't object.
- The credits page says "All rights reserved" for his words and music. Asked once, no answer.
- The cabinet launcher at school still says "Coding Club Arcade". Asked twice, no answer; leave it.
- Offered: putting the sidebar on the Game Corner page (same domain, so `/shell.js` would load);
  it would need a dark menu template. Not answered.

## Clock-out suggestion (a rule a script could check)

Rule 4 says a menu entry links only to a page that exists, and this session added a second rule:
every page loads `/shell.js` and `/shell.css`. A `tools/check_site.py` could read the `PROJECTS`
links in `shell.js`, confirm each local one has an `index.html`, and confirm every `.html` page
in the repo loads both files. It could also warn when the newest What's new date is older than
the last commit that touched a page. It is on `TODO.md` now (Frankie, 12/11). `check_voice.py` from last session is still only a suggestion.

## Next

1. Ask about the sidebar on Game Corner, if he brings Game Corner up.
2. More Game Corner games: Breakout, Pong, Snake, Runner are the easy ones (each needs the async
   loop fix). The tribute copies of commercial games (Tetris, Flappy Bird, Space Invaders, Jezz
   Ball) carry takedown risk on a public page; he was told.
3. From the last handoff, still open: Productivity's extra sources; coders who love coding
   versus people who want to build things; interview him for the next section (Creativity and
   Art is done now, so Education, Jobs or The Environment); file the
   r/antiai PDF; The Kid Who Loved Robots' missing part; the unpublished book list; "These pages".
