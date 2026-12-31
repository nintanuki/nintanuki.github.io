# Status: the site as it stands

Live at `nintanuki.github.io`. **This file is public**, so it holds facts about the site and nothing
about Frankie or his conversations. His calls, with their reasons, are in the private workspace
repo, `docs/website/STATUS.md`. Read that one before changing a page's words, look or order.

## Pages

| Page | What it is |
|---|---|
| `/` | "What's new", newest first, one box per day. For new things only, not text changes. |
| `/automation/` | How I Use AI, Guides and Tutorials, and Thinking Out Loud About AI |
| `/education/` | For teachers |
| `/music/` | Songs and scores from Nuitai |
| `/playtests/` | Mark's Playtests. Data is `playtests/data.js`, screenshots in `playtests/shots/`. |
| `/app-scoreboard/` | Which apps are worth keeping. Always dark. |
| `/build-apps-safely/` | A security checklist for anyone building an app with AI |
| `/ask-data/` | Stands alone on purpose; it doesn't load the site shell. |
| `/buddhism-for-skeptics/` | Books and talks on Buddhism without the supernatural. Unlisted (`noindex`, not in the menu or What's new). |
| `/credits/` | Credits and legal |

Playtests, the scoreboard and the checklist aren't in the sidebar menu. Ants, Games and Worldbuilding in
the sidebar link to other repos' sites.

## How it's built

- `shell.js` and `shell.css` draw the sidebar on every page: the logo, the projects named by kind, an AI
  art switch, an animation switch, and the credits link. `sky.js` draws the night sky. The site is
  always dark, and the clouds follow the computer's reduce-motion setting.
- The guides share `guide.css` and `guide.js`. Each has a "Last checked" date at the top.
- `tools/build_ai_pages.py` builds Thinking Out Loud from a private draft. The topic groups and their
  colors are in `GROUPS` there. Sections with no text yet are published as "Not written yet".
- Icons are pixel art, 32x32 or larger. The logo is 64x64 with no mixels, and `logo/ears.py` builds it.
- Logo colors: outline black #1F1D1C, charcoal #3A3A38, cartridge grey #6F6F6C, label cream #C8C6C2,
  Famicom gold #C9A24A, Famicom red #9E2A2B, tanuki brown #8A5A32.

## Limits to remember

- A Pages site is public even from a private repo.
- Pages limits: 100 MB a file, 1 GB a site. Big audio belongs on Bandcamp, SoundCloud or YouTube,
  embedded.
