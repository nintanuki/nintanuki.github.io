# Handoff, Thu 2026-12-10, work PC `13618BD7K44`, clocked out 1:25 PM

The site session that took the logo from draft to finished front page. The setup handoff from
this morning is `archive/HANDOFF-2026-12-10-setup.md`; its facts still hold.

## What exists now (all live and checked in the browser pane)

- **Logo:** `logo/logo-64.png` (built by `logo/build.py`): an NES-shaped cart drawn in code, with
  PixelLab's tail A behind it, loose pixels cleaned and a dark brown outline added for the page.
  Frankie tried a round version (trimmed to a circle, then regrown) and rejected both; the drafts
  stay in `logo/` (`draft-round-e-*`, `tail-*-raw-72.png`). Don't trim the tail again.
- **Icons:** `icons/*.png`, 32x32, shown at 64px. The ant is AmpS's `assets/raw/ant_top.png` with
  its legs and antennae lightened for the dark card (only this copy; AmpS untouched). The other
  five are PixelLab picks: robot, apple, controller and notes from one batch styled on the ant;
  the shell from `create_image_pro` with the Nuitai site's SVG nautilus as the subject.
- **Music page:** `music/index.html` with four of Frankie's Flat pieces from the Nuitai repo's
  `music/`: Main Theme, Spiny Shell (the game's render from his score, `spiny-shell-score.ogg`,
  since there's no Flat mp3), Boss Battle 1, Battle Theme (unfinished), each with its PDF score.
  The PDFs had his Flat uid and score links in their metadata; stripped to title only before
  any commit.
- **Sky:** `sky.js` on both pages. Near-black navy in four bands, stars, two cloud layers, a
  "Move clouds / Stop clouds" button bottom right. Default follows the visitor's reduce-motion
  setting; the choice is saved in localStorage. Frankie's work PC has reduce-motion on, so
  clouds start still for him there.
- Card text changes are Frankie's own words (Automation, AmpS); Games card renamed Game Corner.

## Clock-out suggestion (a rule a script could do)

Files copied in from another repo can carry hidden personal data: the Flat PDFs had his account
uid and score URLs in their metadata, caught only by looking. `tools/sync.py`'s guard could scan
staged PDFs and images for metadata (PDF `/Subject`, `/Producer` with a uid, EXIF) and refuse
the commit until it's stripped. Not built; propose it to Frankie.

## Not raised with Frankie

- STATUS said Music would link to `nintanuki/music` (private, no Pages). The Music card now goes
  to `/music/` in this repo. If that repo ever turns Pages on, it would claim the same
  `/music/` address. Decide which one owns it before then.
- Every PixelLab call this session: about 50 generations; 149 left until the 12/12 reset.
- Curl on the work PC needs `--ssl-no-revoke` to reach PixelLab's upload URL.

## Next

1. Frankie may want the MIDI-only pieces (Kulāiwi, Black Flags, Red Sands...) on the Music page;
   they need exporting from Flat as audio first.
2. Add one line to the profile README (`nintanuki/nintanuki`) pointing to the site.
3. The profile README's "My Github Stats" image is broken (not raised).
4. On the work laptop, `hal` and falkor: pull this repo, then run `tools\install-autosync.py`.
