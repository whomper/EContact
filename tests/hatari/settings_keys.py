#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
# Copyright (C) 2026 AERA | Erez Yaary
"""Settings in the family's layout and the keyboard's reach (the guidelines 6.1, 5.10; D24, D25, D30):

    tests/hatari/settings_keys.py WORK [MACHINE]      (ST:mono by default)

ECONTACT.PRG with the sample book; ^, opens Settings on General, its page list in the focus (no text field there):
- Down, Down, Down: Refresh, Gateway, Advanced, each shown (a screenshot of every page, for comparing with common's
  settings.c); Settings said "SETTINGS crowded=0" (dlg_crowded: nothing in the row of air over Cancel and OK);
- Up, Up: Gateway; Up: Refresh; Tab: Refresh all's radio group, its ring; Right: 15 min; Tab: the tick; Space: it
  turns; Esc: nothing kept, ECONTACT.INF as it was;
- again: Down to Refresh, Tab, Right, Return (OK): REFRESH=15 in ECONTACT.INF;
- Gateway's port 0 and OK: refused with an alert, the dialog open (D30); Return, Esc: nothing kept;
- a page switch leaves nothing behind (6.1, decided 2 Dec 2026): each page clicked in the list from General, the
  fullest, is the same screen as that page clicked from Advanced, the emptiest (Advanced: from General and from
  Refresh).
Screenshots in WORK/shots.
"""
import os
import re
import shutil
import subprocess
import sys
import time
sys.path.insert(0, os.path.dirname(__file__))
from rig import Rig, machine_arg, K, ci_path  # noqa: E402
from PIL import Image, ImageChops  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CLI = os.path.join(ROOT, "build", "card-cli")
fails = 0


def check(what, ok):
    global fails
    print("  %s %s" % ("ok  " if ok else "FAIL", what))
    fails += not ok


def differ(a, b):
    """pixels that differ between two screenshots"""
    d = ImageChops.difference(Image.open(a).convert("L"), Image.open(b).convert("L"))
    return sum(1 for v in d.getdata() if v)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    work, machine = os.path.abspath(sys.argv[1]), machine_arg(sys.argv, 2, "ST:mono")
    shutil.rmtree(work, ignore_errors=True)
    hd = os.path.join(work, "hd")
    folder = os.path.join(hd, "ECONTACT")
    os.makedirs(folder)
    subprocess.run([CLI, folder, "local", "Contacts"], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([CLI, folder, "import", "Contacts", os.path.join(ROOT, "tests", "hatari", "sample.vcf")],
                   check=True, stdout=subprocess.DEVNULL)
    inf_path = os.path.join(folder, "econtact.inf")
    inf = open(inf_path, "rb").read().replace(b"\nSYNC_OPEN=1", b"\nSYNC_OPEN=0")
    inf = re.sub(rb"\nFOLDER=[^\r\n]*", rb"\nFOLDER=C:\\ECONTACT", inf)
    inf = re.sub(rb"\nREFRESH=[^\r\n]*", rb"\nREFRESH=0", inf)
    open(inf_path, "wb").write(inf)
    shutil.copy(os.path.join(ROOT, "binary", "econtact.prg"), folder)

    def inf_now():
        """the INF the program uses: the root's, where it moves the folder's at its start"""
        root = ci_path(hd, "econtact.inf")
        return open(root if os.path.exists(root) else inf_path, "rb").read()

    r = Rig(work, machine, auto="C:\\ECONTACT\\econtact.prg")
    try:
        time.sleep(25)
        r.shot("0-start")
        start = inf_now()

        print("1. the pages by the list's keys")
        r.ctrl(",")
        time.sleep(3)
        pages = [r.shot("1-general")]
        for name in ("refresh", "gateway", "advanced"):
            r.key(K["DOWN"])
            time.sleep(2)
            pages.append(r.shot("1-" + name))
        check("Down shows each page in turn (each screen another)",
              all(differ(pages[i], pages[i + 1]) > 200 for i in range(3)))
        crowd = re.findall(r"SETTINGS crowded=(\d+)", open(os.path.join(work, "hatari.log"), errors="replace").read())
        check("nothing in the row of air over Cancel and OK (SETTINGS crowded=%s)" % crowd[:1], crowd[:1] == ["0"])
        names = page_list(pages[0], pages[1])

        print("2. a radio group and a tick by the keys, then Esc")
        for _ in range(3):
            r.key(K["UP"])
            time.sleep(1.5)
        refresh = r.shot("2-refresh-again")
        check("Up, Up, Up: back on General", differ(refresh, pages[0]) < 50)
        r.key(K["DOWN"])
        time.sleep(1.5)
        r.key(K["TAB"])
        time.sleep(1.5)
        ring = r.shot("2-tab-ring")
        check("Tab: the radio group's ring (the screen changed a little)", 0 < differ(ring, pages[1]) < 4000)
        r.key(K["RIGHT"])
        time.sleep(1.5)
        chosen = r.shot("2-right-15min")
        check("Right: another choice drawn", differ(chosen, ring) > 100)
        r.key(K["TAB"])
        time.sleep(1)
        r.key(0x39)		# Space
        time.sleep(1.5)
        ticked = r.shot("2-space-tick")
        check("Tab, Space: the tick turned", differ(ticked, chosen) > 20)
        r.key(K["ESC"])
        time.sleep(3)
        check("Esc: closed, ECONTACT.INF as it was", inf_now() == start)

        print("3. OK by Return")
        r.ctrl(",")
        time.sleep(3)
        r.key(K["DOWN"])
        time.sleep(1.5)
        r.key(K["TAB"])
        time.sleep(1)
        r.key(K["RIGHT"])
        time.sleep(1)
        r.key(K["RETURN"])
        time.sleep(4)
        check("Return: REFRESH=15 in ECONTACT.INF", b"\nREFRESH=15" in inf_now())

        print("4. a port out of range refused (D30)")
        r.ctrl(",")
        time.sleep(3)
        r.key(K["DOWN"])
        time.sleep(1)
        r.key(K["DOWN"])
        time.sleep(1.5)
        r.shot("4-gateway")
        for _ in range(4):	# the port: the two ticks, the address, the port
            r.key(K["TAB"])
            time.sleep(0.6)
        r.shot("4-port-focus")
        r.key(K["ESC"])	# Esc empties the field the cursor is in
        time.sleep(1)
        r.type("0")
        time.sleep(1)
        before = inf_now()
        r.key(K["RETURN"])
        time.sleep(3)
        alert = r.shot("4-port-alert")
        r.key(K["RETURN"])	# the alert's OK
        time.sleep(2)
        still = r.shot("4-dialog-still-open")
        check("the alert came (the screen changed)", differ(alert, still) > 200)
        r.key(K["UNDO"])
        time.sleep(3)
        check("Undo: nothing kept, the port as it was", inf_now() == before and b"\nGATEPORT=0" not in inf_now())

        print("5. a page switch leaves nothing behind")
        if not names:
            check("the page list found on the screen", False)
        else:
            def via(frm, to, tag):
                r.ctrl(",")
                time.sleep(3)
                r.click(names[0], names[1] + frm * names[2])
                time.sleep(2)
                r.click(names[0], names[1] + to * names[2])
                time.sleep(2)
                shot = r.shot("5-%s" % tag)
                r.key(K["UNDO"])
                time.sleep(2)
                return shot
            for to, name in ((1, "refresh"), (2, "gateway"), (3, "advanced")):
                a = via(0, to, name + "-from-general")
                b = via(3 if to != 3 else 1, to, name + "-from-" + ("advanced" if to != 3 else "refresh"))
                n = differ(a, b)
                check("%s from General as from %s (%d pixels differ)" % (name.capitalize(),
                      "Advanced" if to != 3 else "Refresh", n), n == 0)
    finally:
        r.stop()
    print("all passed" if not fails else "%d failed" % fails)
    sys.exit(1 if fails else 0)


def page_list(general, refresh):
    """where the page list's names are: (x, the first name's y, the step), from the two pages' screens: the
    chosen name's black bar moves from General's row to Refresh's; or None"""
    im = ImageChops.difference(Image.open(general).convert("L"), Image.open(refresh).convert("L"))
    w, h = im.size
    px = im.load()
    pts = [(x, y) for y in range(h) for x in range(w) if px[x, y]]
    if not pts:
        return None
    left = min(x for x, _ in pts)
    ys = sorted({y for x, y in pts if x < left + 24})
    groups = [[ys[0]]]
    for y in ys[1:]:
        if y - groups[-1][-1] > 2:
            groups.append([])
        groups[-1].append(y)
    if len(groups) < 2:
        return None
    c0 = (groups[0][0] + groups[0][-1]) // 2
    c1 = (groups[1][0] + groups[1][-1]) // 2
    return left + 24, c0, c1 - c0


main()
