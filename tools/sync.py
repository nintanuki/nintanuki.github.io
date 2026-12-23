"""Keeps this repo in step with GitHub. A scheduled task runs it every 2 minutes on each machine.

It commits new work (unless a file that must stay private is in the way), pulls, then pushes.
It never resolves a conflict: if one happens it undoes the pull, writes CONFLICT, and stops.
Results go in _sync-status.txt (one glance) and _sync.log (history); git ignores both.

Install, once per machine:  python tools\\install-autosync.py  (or double-click
tools\\install-autosync.cmd where .cmd files are allowed). It sets up every repo in the
workspace that has this file. Remove:  schtasks /Delete /TN "Workspace auto-sync" /F

It is a Python program rather than a PowerShell script because the work machines block script
files by group policy and allow programs. Run under pythonw.exe it shows no window.
"""
import datetime
import os
import re
import shutil
import socket
import subprocess
import sys

# ---- The one thing that differs per repo: files that must never be committed ----------------
# A regex over the path of anything new or changed. If one matches, nothing is committed until
# Claude moves the file or adds it to .gitignore. Edit it here and nowhere else.
GUARD = r"(^|/)\.env|\.(key|pem)$"
GUARD_WHY = "This repo is public: no keys or secrets ever reach GitHub."
# Classroom only: a checker that exits 1 when a student name is in a file that would sync, and
# 2 when it cannot check. Empty for the other repos.
NAME_CHECK = ""
# ---------------------------------------------------------------------------------------------

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATUS_FILE = os.path.join(REPO, "_sync-status.txt")
LOG_FILE = os.path.join(REPO, "_sync.log")
# Windows sets COMPUTERNAME. Linux does not, so there it is the host name plus -LINUX: falkor has both.
MACHINE = os.environ.get("COMPUTERNAME") or socket.gethostname().split(".")[0].upper() + "-LINUX"
NOW = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)


def log(msg):
    with open(LOG_FILE, "a", encoding="utf8") as f:
        f.write("%s %s  %s\n" % (NOW, MACHINE, msg))


def status(state, why):
    with open(STATUS_FILE, "w", encoding="utf8") as f:
        f.write("%s\n%s on %s\n%s\n" % (state, NOW, MACHINE, why))
    log("%s  %s" % (state, why))


def first_line(text):
    for line in (text or "").splitlines():
        line = line.strip()
        if line and not line.startswith("warning:") and not line.startswith("The file will have"):
            return line
    return ""


def run(args, cwd=REPO):
    """Run a program with no console window. Returns (exit code, combined output)."""
    try:
        p = subprocess.run(args, cwd=cwd, capture_output=True, text=True, creationflags=NO_WINDOW,
                           encoding="utf8", errors="replace")
    except OSError as e:
        return 127, str(e)
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def main():
    # Keep the log short.
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, encoding="utf8", errors="replace") as f:
            lines = f.readlines()
        if len(lines) > 300:
            with open(LOG_FILE, "w", encoding="utf8") as f:
                f.writelines(lines[-150:])

    # Find git.
    git = shutil.which("git")
    if not git:
        for p in (os.path.join(os.environ.get("ProgramFiles", r"C:\Program Files"), "Git", "cmd", "git.exe"),
                  os.path.join(os.environ.get("LOCALAPPDATA", ""), "Programs", "Git", "cmd", "git.exe")):
            if os.path.exists(p):
                git = p
                break
    if not git:
        status("ERROR", "git is not installed or not on the PATH")
        return 1

    def g(*args):
        return run([git, "-C", REPO] + list(args))

    # Another git (Claude, VS Code) may be mid-command. Wait for it, unless the lock is stale.
    lock = os.path.join(REPO, ".git", "index.lock")
    if os.path.exists(lock):
        age_minutes = (datetime.datetime.now().timestamp() - os.path.getmtime(lock)) / 60
        if age_minutes > 10:
            os.remove(lock)
            log("removed a stale index.lock")
        else:
            log("git is busy, skipped this run")
            return 0

    # A half-finished rebase or merge is Claude's to fix. Do not touch it.
    for d in ("rebase-merge", "rebase-apply", "MERGE_HEAD"):
        if os.path.exists(os.path.join(REPO, ".git", d)):
            status("CONFLICT", "a rebase or merge is half done. Claude fixes it at the next clock in.")
            return 1

    # 1. Fetch. If this clone and GitHub share no history (the history was rewritten on another
    #    machine), move this clone onto GitHub's line. Uncommitted work is stashed and put back.
    #    The old line is kept as a local branch for Claude to check and delete; never pushed.
    code, out = g("fetch", "-q", "origin")
    if code != 0:
        status("OFFLINE", "could not reach GitHub. " + first_line(out))
        return 1
    code, out = g("merge-base", "HEAD", "origin/main")
    if code != 0:
        stamp = datetime.datetime.now().strftime("%Y-%m-%d-%H%M")
        dirty = bool(g("status", "--porcelain")[1].strip())
        if dirty:
            g("stash", "push", "-u", "-q", "-m", "auto-sync, before moving onto the rewritten history " + stamp)
        g("branch", "old-history-" + stamp)
        g("reset", "-q", "--hard", "origin/main")
        log("this clone was on a rewritten history. Moved main onto GitHub's line; the old line is the "
            "local branch old-history-%s, for Claude to check and delete." % stamp)
        if dirty:
            code, out = g("stash", "pop", "-q")
            if code != 0:
                status("CONFLICT", "moved onto the rewritten history, but the uncommitted work here clashed "
                                   "with it. It is safe in git stash. Claude fixes it at the next clock in.")
                return 1

    # 2. Commit new work, unless a file that must stay private is in the way.
    skip_why = ""
    code, porcelain = g("status", "--porcelain")
    if porcelain.strip():
        if NAME_CHECK:
            python = sys.executable
            sibling = os.path.join(os.path.dirname(python), "python.exe")
            if os.path.exists(sibling):
                python = sibling
            code, out = run([python, os.path.join(REPO, NAME_CHECK)])
            if code == 1:
                skip_why = ("the name check found a student name in a file that would sync. Nothing new is "
                            "committed until Claude fixes it.")
            elif code == 2:
                skip_why = "no SIS exports on this machine, so names could not be checked"
            elif code != 0:
                skip_why = "the name check failed: " + first_line(out)
        elif GUARD:
            paths = []
            for line in porcelain.splitlines():
                path = line[3:].strip().strip('"')
                if " -> " in path:
                    path = path.split(" -> ", 1)[1].strip('"')
                paths.append(path)
            bad = [p for p in paths if re.search(GUARD, p, re.I)]
            if bad:
                skip_why = ("%s looks like %s. Nothing new is committed until Claude moves it or adds it to "
                            ".gitignore." % (bad[0], GUARD_WHY))
        if skip_why:
            log("did not commit: " + skip_why)
        else:
            g("add", "-A")
            g("commit", "-q", "-m", "auto-sync from %s %s" % (MACHINE, NOW))
            log("committed new work")

    # 3. Pull. Rebase keeps history simple; autostash covers anything we chose not to commit.
    code, out = g("pull", "--rebase", "--autostash", "-q")
    if code != 0:
        line = first_line(out)
        if os.path.exists(os.path.join(REPO, ".git", "rebase-merge")):
            g("rebase", "--abort")
        if re.search(r"could not read Username|Authentication failed|403|Could not resolve host|unable to access|Connection", line):
            status("OFFLINE", "could not reach GitHub. " + line)
            return 1
        status("CONFLICT", "two machines changed the same file. The pull was undone and nothing is lost. "
                           "Claude fixes it at the next clock in. " + line)
        return 1
    code, porcelain = g("status", "--porcelain")
    if any(re.match(r"^(UU|AA|DD|AU|UA|DU|UD) ", l) for l in porcelain.splitlines()):
        status("CONFLICT", "uncommitted edits here clash with changes from another machine. Claude fixes it "
                           "at the next clock in.")
        return 1

    # 4. Push.
    code, out = g("push", "-q")
    if code != 0:
        status("NOT PUSHED", "pulled fine but the push failed. " + first_line(out))
        return 1

    if skip_why:
        status("NOT COMMITTED", skip_why)
        return 1
    code, ahead = g("rev-list", "--count", "@{u}..HEAD")
    if ahead.strip() not in ("", "0"):
        status("NOT PUSHED", "%s commits are still only on this machine" % ahead.strip())
        return 1
    status("SYNCED", g("log", "-1", "--format=%h %s")[1].strip())
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:  # never leave the task half-reported
        status("ERROR", "sync.py crashed: %r" % (e,))
        sys.exit(1)
