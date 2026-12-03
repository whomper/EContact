#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
# Copyright (C) 2026 AERA | Erez Yaary
"""EContact's dialogs under FreeMiNT and XaAES (the guidelines 3.5: where
the AES runs several programs, the alerts are the AES's and a dialog is a
window of the AES's):

    tests/hatari/xaaes_dialogs.py WORK [--machine ct60] [--nvdi]
(run.py's options after WORK: the regression gate's rows, a 68060 and
the real NVDI; TEST-MATRIX.md, 17 Nov 2026)

ECONTACT.PRG (binary/) with the sample book, in common/tests/xaaes (make
base there first), and build/alertacc.acc beside it (`make build/alertacc.acc`:
another program's accessory, played by a stand-in of EContact's own; the
guidelines 1.2, decided 8 Nov 2026: no other AERA program in its tests):

- Settings opens in a window: the screen changes where it is;
- moved by its title bar, the window behind is drawn whole where the
  dialog was (no ghost), and its pop-ups and sections answer where it is
  now;
- its closer (Undo, the guidelines 3.5) and Esc (no text field on its
  first page) close it, and the window is as it was;
- Delete's alert is the AES's, and Return (Cancel) leaves all as it was;
- New Group's box opens in a window and takes keys; Esc empties its
  field and leaves it open, Undo closes it; Add to Group's list opens in
  a window, takes keys and closes with Esc; the window as it was;
- the stand-in's alert put over Settings and answered: the dialog is whole
  (last: XaAES splits the window's redraw at the dialog's edge, and a
  bold letter cut there loses its widened column, which no later check
  should trip on).
Screenshots in WORK/run/shots.
"""
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
XA = os.path.join(ROOT, "common", "tests", "xaaes")
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "common", "tools"))
import docs_shots  # noqa: E402
import machines  # noqa: E402

fails = 0
PARK = "move 4 470;wait 1"	# the pointer on the desktop, left of the window


def check(what, ok):
    global fails
    print("  %s %s" % ("ok  " if ok else "FAIL", what))
    fails += not ok
    return ok


def main():
    if len(sys.argv) < 2 or sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    work = os.path.abspath(sys.argv[1])
    if not os.path.isdir(os.path.join(XA, "build", "base")):
        sys.exit("no %s: make -C common/tests/xaaes base" % os.path.join(XA, "build", "base"))
    shutil.rmtree(work, ignore_errors=True)
    files = os.path.join(work, "files")
    os.makedirs(files)
    docs_shots.seed(files)
    inf = os.path.join(files, "econtact.inf")
    with open(inf, newline="") as f:
        t = f.read()
    with open(inf, "w", newline="") as f:
        f.write("\r\n".join("FOLDER=C:\\" if ln.startswith("FOLDER=") else ln for ln in t.split("\r\n")))
    shutil.copy(os.path.join(ROOT, "binary", "econtact.prg"), os.path.join(files, "econtact.prg"))
    acc = os.path.join(ROOT, "build", "alertacc.acc")
    if not os.path.exists(acc):
        sys.exit("no %s: make build/alertacc.acc" % acc)
    shutil.copy(acc, os.path.join(files, "ALERTACC.ACC"))
    # Settings is in the screen's middle: its points are for 640x480, moved by half of what a bigger screen has
    # more (the TT's 1280x960: 320, 240); the window's and the menus' points stay
    dx, dy = (320, 240) if "tt" in sys.argv[2:] else (0, 0)

    def at(x, y):
        return "%d %d" % (x + dx, y + dy)

    def box(x0, y0, x1, y1):
        return (x0 + dx, y0 + dy, x1 + dx, y1 + dy)

    steps = [
        "click 200 200", "wait 2", PARK, "shot",			# 1 the window
        "ctrl 0x33", "wait 5", PARK, "shot",				# 2 Settings
        "drag %s %s" % (at(300, 107), at(300, 171)), "wait 4", PARK, "shot",	# 3 moved (its title at 107: the 75-wide box of 3 Dec 2026)
        "click " + at(320, 330), "wait 3", PARK, "shot", "key 0x01", "wait 2",	# 4 New contacts in's pop-up (Sort by is radios: D24)
        "click " + at(74, 246), "wait 3", PARK, "shot",			# 5 Refresh's section
        "click " + at(41, 171), "wait 4", PARK, "shot",				# 6 the closer
        "ctrl 0x33", "wait 5", "key 0x01", "wait 4", PARK, "shot",	# 7 Esc
        "key 0x53", "wait 4", PARK, "shot",				# 8 Delete's alert
        "key 0x1c", "wait 3", PARK, "shot",				# 9 Return: Cancel
        "ctrl g", "wait 4", "key a", "key b", "wait 1", PARK, "shot",	# 10 New Group
        "key 0x01", "wait 3", PARK, "shot",				# 11 Esc: the field empty
        "key 0x61", "wait 3", PARK, "shot",				# 12 Undo
        "rclick 200 200", "wait 2", "click 290 264", "wait 4", PARK, "shot",	# 13 Add to Group
        "key 0x50", "wait 1", PARK, "shot",				# 14 the next one
        "key 0x01", "wait 3", PARK, "shot",				# 15 Esc
        "ctrl 0x33", "wait 5", "drag %s %s" % (at(300, 107), at(300, 171)), "wait 4", PARK, "shot",	# 16 Settings, moved
        "move 50 8", "wait 3", "move 60 59", "wait 3", "click 50 91",	# the desk menu's Clients: the stand-in
        "wait 8", PARK, "shot",						# 17 its alert over it
        "key 0x1c", "wait 6", PARK, "shot",				# 18 Return, its Cancel: the alert gone
        "click " + at(300, 171), "wait 2", "key 0x01", "wait 3",		# Settings to the front, closed
    ]
    run = os.path.join(work, "run")
    cmd = [sys.executable, os.path.join(XA, "run.py"), run, machines.emutos(), "econtact.prg",
           "--copy"] + [os.path.join(files, n) for n in ("econtact.inf", "econtact.key", "cache",
                                                          "contacts.txt", "ALERTACC.ACC")] + \
          ["--wait", "70", "--steps", ";".join(steps)] + sys.argv[2:]
    old = os.getcwd()
    os.chdir(files)
    r = subprocess.run(cmd)
    os.chdir(old)
    check("the run's steps", r.returncode == 0)
    shots = os.path.join(run, "shots")
    names = sorted(n for n in os.listdir(shots) if n.endswith(".png")) if os.path.isdir(shots) else []
    if not check("18 screenshots", len(names) == 18):
        return
    from PIL import Image, ImageChops
    im = [None] + [Image.open(os.path.join(shots, n)).convert("RGB") for n in names]

    def same(a, b, box=None):
        """the same, but for a column here and there: a bold letter cut by
        the edge of a piece the AES asked for loses its widened column (at
        a pop-up's or a dialog's old edge); a ghost of a dialog is an area"""
        x, y = im[a], im[b]
        if box:
            x, y = x.crop(box), y.crop(box)
        d = ImageChops.difference(x, y).convert("L").point(lambda v: 255 if v else 0)
        if d.getbbox() is None:
            return True
        cols = [c for c in range(d.width) if d.crop((c, 0, c + 1, d.height)).getbbox()]
        return len(cols) <= 4 and all(c + 1 not in cols for c in cols)

    dlg = box(30, 164, 624, 446)		# Settings, moved down 64
    check("Settings opens over the window", not same(1, 2))
    # (the work area: right of it the window's scroller, which XaAES draws otherwise once the window is behind)
    check("Settings moved: the window drawn again where it was", same(1, 3, box(40, 100, 600, 158)))
    check("Settings moved: New contacts in's pop-up at its place", not same(3, 4, box(150, 300, 620, 445)))
    check("Settings moved: the Refresh section chosen", not same(3, 5, dlg))
    check("its closer closes it, the window as it was", same(1, 6))
    check("Esc closes it", same(1, 7))
    check("Delete's alert (the AES's)", not same(1, 8))
    check("Return: Cancel, all as it was", same(1, 9))
    check("New Group in a window, typed into", not same(1, 10))
    check("Esc empties New Group's field, the box still open", not same(1, 11) and not same(10, 11))
    check("Undo closes New Group", same(1, 12))
    check("Add to Group's list", not same(1, 13))
    check("Down moves in it", not same(13, 14))
    check("Esc closes it", same(1, 15))
    check("another program's alert over Settings", not same(16, 17))
    check("the alert gone: Settings whole again", same(16, 18, box(30, 186, 624, 446)))	# (below its title bar, XaAES's look of the window in front)

main()
print("%s: %s" % (os.path.basename(__file__), "all passed" if not fails else "%d failed" % fails))
sys.exit(1 if fails else 0)
