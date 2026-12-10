---
name: clock-out
description: "End of a work session in nintanuki.github.io, Frankie's public website. Use when Frankie says 'clock out' or types /clock-out. Files the inbox, checks the live page, rewrites the handoff and status, commits, and reports synced or not."
---

# Clock out (nintanuki.github.io)

1. File anything left in `inbox/` (see the clock-in skill). Anything finished that has to leave
   the repo goes in `outbox/`.
2. If the page changed, open `nintanuki.github.io` after the push and check it in the browser pane.
3. Look at every file going into the commit: nothing private (`PHILOSOPHY.md`).
4. Rewrite `HANDOFF.md` with the date and time in its heading, and update `STATUS.md` if a call
   was made. Move the old handoff to `archive/` if it holds anything the new one drops.
   Before writing it, ask: was a rule added or broken this session that a script could check or
   do instead? If so, that's the clock-out suggestion, and it goes in the handoff (Frankie, 12/10).
   A script never forgets; a paragraph can.
5. If a skill in `.claude/skills/` was added or changed this session, run
   `python ../tools/spellsheet.py` to rebuild `Skills.html`.
6. Commit with a real message. Wait for `_sync-status.txt` to say SYNCED, then tell Frankie one
   line: synced, or not synced and why.

Any session that edits files ends with steps 3 and 6, even without the words "clock out".
