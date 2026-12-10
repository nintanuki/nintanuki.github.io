# Machines and auto-sync

The machines are listed in the root `CLAUDE.md`.

`tools/sync.py` commits, pulls and pushes every two minutes once installed. The installer lives in
the other repos (`tools/install-autosync.py`) and sets up every repo in the workspace that has a
`tools/sync.py`, so on each machine: clone this repo into the workspace folder, then run the
installer from any other repo once more.

`_sync-status.txt` holds the last result. SYNCED means current. No file means auto-sync is not
installed for this repo on this machine: do git by hand and install it.

Cloud sessions with no machine attached do their own git and push to a branch; the next PC session
merges it into `main`.
