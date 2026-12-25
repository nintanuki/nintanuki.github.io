# CLAUDE.md, nintanuki.github.io

The workspace root `CLAUDE.md` (Frankie's rulebook) is read first. This file wins on anything
specific to this repo. `PHILOSOPHY.md` outranks both of the rule files below.

## Files

| File | What it is |
|---|---|
| `PHILOSOPHY.md` | Why the repo exists and how to weigh the rules. |
| `STATUS.md` | What the site is right now. Public, so facts about the site only. |
| `HANDOFF.md` | The last session and what is next. Rewritten at clock out. |
| `TODO.md` | Things Frankie asked to keep on the list. |
| `index.html` | The front page. |
| `music/` | The Music page and the songs and scores it plays. |
| `automation/` | The Automation section. `thinking-out-loud/` is built from the private draft by `tools/build_ai_pages.py`. |
| `icons/` | The six 32x32 card icons. |
| `sky.js` | The night sky and cloud button behind every page. |
| `logo/` | The logo: `ears.py` builds the live one from `build.py`'s cart and tail, the `.png` files are drafts and finals. |
| `_config.yml` | Keeps the notes files off the live site (Pages builds with Jekyll). |
| `.mcp.json` | Connects PixelLab. The key comes from the `PIXELLAB_API_KEY` user variable, never a file. |
| `.claude/skills/` | The `clock-in` and `clock-out` skills. |
| `rules/sessions.md` | Pointers to the clock in and clock out skills. |
| `rules/machines.md` | Machines and auto-sync. |
| `tools/sync.py` | Auto-sync. Same as every other repo; its guard blocks keys and secrets. |
| `tools/build_ai_pages.py` | Builds the Thinking Out Loud About AI page from `claude-workspace`'s draft. Styles in `tools/ai_pages.css`. |
| `tools/build_ai_audio.py` | Reads each written section into `read-aloud.mp3` (needs `edge-tts`, `lameenc`). Run it before the page builder whenever the writing changes; `tools/ai_audio.json` records what each file says. |
| `docs/thinking-out-loud/voice.md` in `claude-workspace` | Frankie's essay voice. Read all of it before writing or editing a word of his text. Reference files for the essays are in the same folder. |
| `inbox/` | What Frankie drops in. Never syncs (public repo). Filed and emptied at clock in or out. |
| `outbox/` | Finished things that have to leave the repo. Empty is normal. |
| `docs/website/` in the private workspace repo | Frankie's calls about the site and the essays, and the old handoffs. |

## Rules for every session

1. Read `HANDOFF.md`, `STATUS.md`, then `docs/website/STATUS.md` in the private workspace repo, at clock in.
2. A push here is live on the web. Check the page in the browser pane before
   any change to it is committed.
3. Nothing private in any file, ever (`PHILOSOPHY.md`). Before a commit, look at what is going in.
4. A project card links only to a page that exists and that Frankie means to share. A Pages site is
   public even from a private repo.
5. Frankie's calls go in the private workspace repo's `docs/website/STATUS.md` with the date, and so do quotes
   and anything about him or people he knows. Claude's choices are labeled as Claude's. If that repo
   can't be reached, tell him instead of writing it here.

## How rules get added

- A workflow Frankie repeats can become a skill in `.claude/skills/<name>/SKILL.md`.
  `python ../tools/spellsheet.py` rebuilds `Skills.html`.
