#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
# Copyright (C) 2026 AERA | Erez Yaary
"""EContact's window with another program's window over it, under FreeMiNT
and MyAES 0.99 (common's tests/xaaes/run.py --aes myaes, a CT60 with
EmuTOS 1.4): the overlap rig of common's form_dial fix (AERA-Atari
3736eb67, 14 Dec 2026). MyAES reserves the area given to form_dial's
FMD_START and keeps it the caller's until FMD_FINISH; common's pop-up had
no FINISH, so after a row's context menu EContact's later drawing showed
through another program's window lying over the menu's place.

    tests/hatari/overlap_test.py WORK [--nvdi]     (ECONTACT_PRG= another build)

ECONTACT.PRG with the sample book (docs_shots.seed). A contact is chosen,
its context menu opened with a right click and closed with Esc, Settings
opened and closed with Esc.
Then WINBOX.PRG (common/tests/xaaes, make there: a window of pen 3's
green, drawn only through its own rectangle list) opens over the list
where the menu was and moves 40 pixels left four times, 4 s apart, so
EContact draws again what it leaves. In every screenshot WINBOX's work
area must be whole (at least 190 x 190) and wholly green: 2.22 drew over
all but its left 31 columns.

Needs make base in common/tests/xaaes, and MyAES's 68020 folder from its
release zip (myaes.lutece.net) in AERA_MYAES (run.py's default
~/.aera/myaes/config/68020/myaes): a test stand-in, never committed.
"""
import os
import shutil
import subprocess
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
XA = os.path.join(ROOT, "common", "tests", "xaaes")
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "common", "tools"))
import docs_shots  # noqa: E402
import machines  # noqa: E402

GREEN = (0, 255, 0)
PARK = "move 4 470;wait 1"
fails = 0


def check(what, ok):
    global fails
    print("  %s %s" % ("ok  " if ok else "FAIL", what), flush=True)
    fails += not ok
    return ok


def green_box(im):
    """WINBOX's work area (the rows and columns with more than 30 green
    pixels) and how many pixels in it are another colour; None when it
    isn't there"""
    w, h = im.size
    px = im.load()
    g = [[px[x, y] == GREEN for x in range(w)] for y in range(h)]
    cols = [x for x in range(w) if sum(g[y][x] for y in range(h)) > 30]
    rows = [y for y in range(h) if sum(g[y]) > 30]
    if not cols or not rows:
        return None
    box = (min(cols), min(rows), max(cols) + 1, max(rows) + 1)
    if (box[2] - box[0]) * (box[3] - box[1]) < 1000:
        return None
    return box, sum(1 for y in range(box[1], box[3]) for x in range(box[0], box[2]) if not g[y][x])


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    if not args:
        sys.exit(__doc__)
    work = os.path.abspath(args[0])
    if not os.path.isdir(os.path.join(XA, "build", "base")):
        sys.exit("no %s: make -C common/tests/xaaes base" % os.path.join(XA, "build", "base"))
    subprocess.run(["make", "-s", "-C", XA], check=True)
    shutil.rmtree(work, ignore_errors=True)
    files = os.path.join(work, "files")
    os.makedirs(files)
    docs_shots.seed(files)
    inf = os.path.join(files, "econtact.inf")
    with open(inf, newline="") as f:
        t = f.read()
    with open(inf, "w", newline="") as f:
        f.write("\r\n".join("FOLDER=C:\\" if ln.startswith("FOLDER=") else ln for ln in t.split("\r\n")))
    prg = os.environ.get("ECONTACT_PRG", os.path.join(ROOT, "binary", "econtact.prg"))
    shutil.copy(prg, os.path.join(files, "econtact.prg"))
    shutil.copy(os.path.join(XA, "build", "WINBOX.PRG"), os.path.join(files, "WINBOX.PRG"))
    # 110 s after it starts (EContact up, its menus closed), at 200,150,
    # 200 x 220 over the list's rows where the menu was, then 40 left 4 times
    with open(os.path.join(files, "WINBOX.TXT"), "w", newline="") as f:
        f.write("110 200 150 200 220 40 4 4 0\r\n")
    steps = [
        "click 200 200", "wait 3", PARK, "shot",				# 1 a contact chosen
        "rclick 200 200", "wait 3", "shot", "key 0x01", "wait 3",		# 2 its menu, Esc
        "ctrl ,", "wait 6", PARK, "shot",					# 3 Settings
        "key 0x01", "wait 4", PARK, "shot",					# 4 closed
        "until WINBOX opened 200", "wait 3", PARK, "shot",			# 5 WINBOX over the list
    ] + ["wait 4", PARK, "shot"] * 4 + ["wait 4"]
    run = os.path.join(work, "run")
    cmd = [sys.executable, os.path.join(XA, "run.py"), run, machines.emutos(), "econtact.prg",
           "--aes", "myaes", "--machine", "ct60", "--maesauto", "WINBOX.PRG",
           "--copy"] + [os.path.join(files, n) for n in ("econtact.inf", "econtact.key", "cache",
                                                          "contacts.txt", "WINBOX.TXT")] + \
          ["--wait", "70", "--steps", ";".join(steps)] + [a for a in sys.argv[2:] if a == "--nvdi"]
    old = os.getcwd()
    os.chdir(files)
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=1800)
    os.chdir(old)
    print(r.stdout[-600:], r.stderr[-800:], flush=True)
    check("the run's steps", r.returncode == 0)
    hl = os.path.join(run, "hatari.log")
    log = open(hl, errors="replace").read() if os.path.exists(hl) else ""
    check("no bus or address error, no panic",
          not any(s in log for s in ("Panic", "Exception number", "BUS ERROR", "ADDRESS ERROR")))
    check("WINBOX opened and moved four times", log.count("WINBOX moved") == 4)
    shots = os.path.join(run, "shots")
    names = sorted(n for n in os.listdir(shots) if n.endswith(".png")) if os.path.isdir(shots) else []
    seen = 0
    for n in names:
        b = green_box(Image.open(os.path.join(shots, n)).convert("RGB"))
        if b is None:
            continue
        seen += 1
        w, h = b[0][2] - b[0][0], b[0][3] - b[0][1]
        # (the work area of its 200 x 220 window is some 198 x 197 under MyAES: a part
        # covered by EContact's drawing makes the green box smaller, 31 wide with 2.22)
        check("%s: WINBOX at %s whole (%d x %d) and wholly green (%d other pixels)" % (n, b[0], w, h, b[1]),
              b[1] == 0 and w >= 190 and h >= 190)
    check("WINBOX seen in its five screenshots", seen == 5)


main()
print("%s: %s" % (os.path.basename(__file__), "all passed" if not fails else "%d failed" % fails))
sys.exit(1 if fails else 0)
