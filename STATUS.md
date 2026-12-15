# Status: the site as it stands

Live at `nintanuki.github.io`. Built 12/10 on the work laptop; logo started the same day on the
work PC.

## The front page

`index.html` is a "What's new" list, newest first, one box per day (Frankie, 12/11); add a line
whenever something ships. The projects are in the sidebar (`shell.js`), named by kind (Ants,
Automation, Education, Games, Music, Worldbuilding), each with its color and a 32x32 icon
(`icons/`). A retro night sky (`sky.js`) behind every page. Five link out, one is "soon":

| Card | Links to | Repo |
|---|---|---|
| AmpS (ants) | `/ant-sim/` | `nintanuki/ant-sim`, private, Pages on |
| Automating with AI | `/automation/` | this repo; drafts in `claude-workspace` (private) |
| For Teachers | `/education/` | this repo for now (made 12/11); own repo later if it grows |
| Game Corner | `/arcade-cabinet/` | `nintanuki/arcade-cabinet` |
| Music | `/music/` | this repo; songs copied from `nuitai/music/` |
| Nuitai | `/nuitai/` | `nintanuki/nuitai`, private, Pages on |

The AmpS and Automation blurbs are Frankie's words (12/10); the rest are Claude's.

## Frankie's calls

- Stay on GitHub, use GitHub Pages. One site that links every project. (12/10)
- `nintanuki/nintanuki` stays his GitHub profile README. (12/10)
- Front page always dark. Cards in alphabetical order. Logo in the header and as the tab icon.
  (12/10)
- **Logo:** 64x64 pixel art, real pixels, no mixels. An NES-style cartridge, music note on the
  label, a cartoon tanuki tail wrapped around it, ending in a point. Shape guide: the Firefox
  fox's tail (wide base, thin tip), guide only. (12/10)
- Logo palette, seven colors: outline black #1F1D1C, charcoal #3A3A38, cartridge grey #6F6F6C,
  label cream #C8C6C2, Famicom gold #C9A24A, Famicom red #9E2A2B, tanuki brown #8A5A32. (12/10)
- The first tail looked like a snake tail with no visible base; it has to be fat and fluffy with
  a wide base. (12/10)
- **Logo before the ears:** the NES cart (grip left, label right, arrow, narrower bottom) with
  tail A, outlined. Not round: trimming the tail to a circle made it stop reading as a tail.
  (12/10)
- **Logo has tanuki ears** (12/14), picked over raccoon and bunny. `logo/ears.py` builds it. To make
  room, Claude shortened the cart by 6 rows and lowered it 2; the tail's tip now tucks behind the
  right ear (he was told, and picked it). The old one is `logo/logo-no-ears-64.png`.
- Icons are pixel art, 32x32 minimum. The ant is AmpS's own sprite. Apple is red. (12/10)
- Games card is called **Game Corner**. (12/10)
- Music page with four of his Nuitai songs and their scores. (12/10)
- Sky: banded night (version A), dark, near black at the bottom, half the clouds, with a
  button to start and stop them; default follows the computer's reduce-motion setting. (12/10)
- **Automation section** (12/11): three parts, How I Use AI, Guides and Tutorials, and
  **Thinking Out Loud About AI**, his developing view on the AI debate with as much nuance and
  fairness as he can. He writes it himself; Claude scaffolds, gives sources and edits on request.
- Topic order (Frankie, 12/14, replacing 12/11's): from one person and the familiar out to larger
  and longer consequences, each page leading into the next, The Environment last. Introduction,
  The Kid Who Loved Robots, Productivity, Creativity and Art, Accessibility, AI Companionship,
  Privacy, Education, Misinformation and Deepfakes, Bias, Jobs and Livelihoods, Power in a Few
  Companies, Long-Term Safety, The Environment. Empty sections are published as "Not written
  yet", with their sources. (12/11)
- The contents box is split into four groups, with no dates or "Not written yet" in it: that is on
  each page. Unwritten pages stay listed, greyed out, so it's clear they're coming (Frankie,
  12/14). The names, Up Close, Around Us, Society and The Long Run, were Claude's
  suggestion and Frankie said yes. The colors are Claude's choice. Both are in `GROUPS` in
  `tools/build_ai_pages.py`.
- Drafts live in one file at the root of the private `claude-workspace` repo, so he can write from
  any machine. (12/11)
- The essays follow his voice guide, `docs/thinking-out-loud/voice.md` in `claude-workspace`.
  His calls about how the writing gets done are recorded there, not here. (12/11)
- Sections get written by interview: Claude asks, he answers, Claude builds the section from his
  own sentences, he edits it. Productivity was the first, published 12/11. (12/11)
- Name the groups wary of AI by what they care about, not left or right: "teachers,
  environmentalists, people who distrust big tech companies, and fellow nerds who play tabletop
  RPGs." The ADHD mention stays public. (12/11)
- Deliberate, keep as written: the whole Deacon quote from Fallout 4. (12/11) The "hard R"
  comparison for "clanker" that was on this list is not on the page, and he said to leave it out
  (12/14).
- Claude's one-line source summaries go public with the sources. (Claude's choice, 12/11)
- **Sidebar like Nuitai's** (12/11): a left column on every page that stays put, the logo top left,
  the projects as a menu, and at its foot an AI art switch, an animation switch (the clouds), and
  "Credits and legal" with the date. Drawn by `shell.js` and `shell.css`. The credits page is
  `credits/`.
- **Front page is "What's new"** (12/11), not cards: the sidebar already lists the projects, and a
  big logo wouldn't look good. Entries before 12/11 were rebuilt from the git history.
- **What's new is for things that are actually new** (12/11), "like a new game or page", or a
  new feature. Not text changes, and not new sections of a page that already exists.
- **Sidebar names are the kinds** (12/11): Ants, Automation, Education, Games, Music,
  Worldbuilding, not the project names.
- Claude's choices with the sidebar (12/11): the AI art switch hides the five PixelLab icons and
  the logo (its tail is PixelLab's); the ant stays. The date is when Pages last published, read
  from the browser. The back links and the front page's big logo header went, since the sidebar
  does both jobs. The credits page says "All rights reserved" for his words and music, like Nuitai's.
- No promise to give both sides on every topic. The Introduction keeps only humility (not an
  expert, a developing opinion) and promises he will eventually address every argument and
  aspect of the AI conversation. (12/11)
- **Thinking Out Loud is split up** (12/11, replacing "one page"): the main page has the
  Introduction and a list of topics, and each topic is its own page. Long sections get a few
  subheadings. Every source has a date, sources go at the end of each page, and a claim that
  needs one gets a Wikipedia-style numbered citation.
- Claude's choices with the split: sources a section lists but never cites show as "Further
  reading" under the numbered ones; old #section links on the main page jump to the new page; each
  topic page ends with Previous and Next links (Frankie, 12/11), and the main page with Next.
- Contents at the top of every Thinking Out Loud page (12/11). On a topic page the open topic
  is in white with its subheadings listed under it (Claude's choice).

- **Guides** (12/11): two versions of one guide, "AI for Not-Computer People" (Automation's Guides
  box) and "AI for Not-Computer Teachers" (Education). General enough for anyone to adapt: nothing
  about how Frankie himself uses AI, no project names. Both stress that AI output must be checked:
  if AI helps grade, the teacher checks every grade; it speeds things up but doesn't take the
  responsibility. The Lesson Planning Punch List stays off the site.
- The page per topic split of Thinking Out Loud does not go on What's new (Frankie, 12/14).
- Structure moves in Thinking Out Loud (12/14, Frankie approved each one): the sandwich part went
  from Productivity to the art debate, "Online I see" went last in the lazy section, and "Is it
  stealing?" now comes before "The new cultural taboo". Claude kept the Oblivion story in
  Productivity. Frankie wants a later pass to make the essays "more robust and professional, but
  still easy to read and not devoid of jokes".
- Deliberate, keep as written (12/14): "a kind of one drop rule" in the vibe coding paragraph. He
  knows it's provocative; that's the point.
- Link named tools and things in the essays, like PixelLab (Frankie, 12/14). Claude's choices:
  first mention only, the tool's own site, Wikipedia for games and films, and well known films
  (Alien, Apocalypse Now) left plain. In the draft a link is `[text](url)`.
- Claude's choices with the guides (12/11): both share `guide.css` and `guide.js`; site dark theme
  instead of the original artifact's light one; model names dropped (they go stale) in favor of
  "start with the default, ask Claude"; a "Check it" line on every example; the Git bonus kept for
  People only (teachers often can't install it on district machines); a "Last checked" date at the top.

- **Op-ed standard for the essays** (Frankie, 12/14), replacing "sound like him": calm,
  professional, neutral, honest and fair, clear adult English that sounds like a teacher wrote it,
  nothing Claudish. His ideas, Claude's wording. Details in `voice.md`.
- No wife or coworker on the Thinking Out Loud pages; keep the personal parts general (Frankie,
  12/14).
- **Full rewrite of the four written pages** (Frankie, 12/14): his ideas, jokes and examples,
  Claude's sentences and order, for pacing and less repetition. He approved it from a before and
  after and said "put it on the site". Productivity's order is now secretary, lazy, vibe coding,
  "Pick one", the robot does what it's told, getting hooked. New on the pages: the AI slop
  paragraphs, burnout and AI playtesting, Slotbound, and the Ebert paragraph. He also approved:
  glue on pizza and eating rocks as the Google example, the "Pick one" subheading, and "the idea
  behind" Asimov's laws. The standard is written up in `voice.md`.
- Productivity says the AI never sees students' real names: they stay on his computer and the AI
  works with codenames (Frankie, 12/14, from his own account; Claude didn't check the setup).
- Deliberate, keep as written: the Big Lebowski quote that ends Creativity, swear word and all.
  He was told the risk and said "Leave it in". (12/14)
- Copying a living artist's style by name doesn't feel wrong to him by itself. "It's only wrong when
  they pass it off or sell it." The older line on the page came from Claude's interview question.
  He also declined the Greg Rutkowski example: "I'm not convinced by that example". (12/14)
- Numbers he approved for the pages (12/14): the Ipsos survey behind "mostly Western" (The Kid
  Who Loved Robots) and the study on models reproducing training images (Creativity).
- "It's a smug attitude" (Creativity) is his own line from 12/13 and stays. (12/14)

- **Read aloud** (Frankie, 12/14): audio under the text of each section of Thinking Out Loud that
  speaks it, "the same voice that was used by Mark for Nuitai" (`en-US-BrianNeural`, -2%).
- Claude's choices with it (12/14): one player per page, not per subheading; it reads the title,
  subheadings and paragraphs, skipping citation marks, link addresses and pictures with their
  captions; `STUDENT_NAME` is said as two words; a line on What's new and one in Credits.

- **Accessibility published** (Frankie, 12/15: "put this on the site"), written from an interview.
  His calls that day about what the essays may and may not say are in `voice.md` and in the draft's
  Notes for that page, not here: this repo is public. The 12/11 line above about naming groups is
  one of the things they change. Claude held one paragraph back; why is in the same Notes.
- Claude's choices on Accessibility (12/15): the three subheadings (his phrases), and no line on
  What's new, since it's a new section of a page that exists.

## Limits to remember

- A Pages site is public even from a private repo.
- Pages limits: 100 MB a file, 1 GB a site. Big audio belongs on Bandcamp, SoundCloud or YouTube,
  embedded.
