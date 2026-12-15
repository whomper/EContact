#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
# Copyright (C) 2026 AERA | Erez Yaary
"""A pop-up, Settings and About on plain TOS, each closed back to the same
screen (the short test set of 14 Dec 2026 for common's form_dial fix,
AERA-Atari 3736eb67: under TOS's AES the screen under a pop-up and the
About box is saved and put back, and FMD_START now goes with FMD_FINISH):

    tests/hatari/dialogs_boot.py WORK [MACHINE]      (ST:mono by default)

ECONTACT.PRG with the sample book, a contact chosen:
1. its context menu (common's pop-up) opened by a right click: the screen
   changes; Esc: the screen as it was;
2. Settings (^,): the screen changes; Esc: as it was;
3. About EContact... from the first menu: the screen changes; Return: as
   it was.
Screenshots in WORK/shots.
"""
import os
import re
import shutil
import subprocess
import sys
import time
sys.path.insert(0, os.path.dirname(__file__))
from rig import Rig, machine_arg, K  # noqa: E402
from PIL import Image, ImageChops  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CLI = os.path.join(ROOT, "build", "card-cli")
CONTACT = (200, 112)        # a contact in the list, as the window opens
PARK = (4, 390)             # the pointer on the desktop's edge, left of the window
fails = 0


def check(what, ok):
    global fails
    print("  %s %s" % ("ok  " if ok else "FAIL", what), flush=True)
    fails += not ok


def differ(a, b):
    d = ImageChops.difference(Image.open(a).convert("L"), Image.open(b).convert("L"))
    return sum(1 for v in (d.get_flattened_data() if hasattr(d, "get_flattened_data") else d.getdata()) if v)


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
    open(inf_path, "wb").write(inf)
    shutil.copy(os.path.join(ROOT, "binary", "econtact.prg"), folder)

    r = Rig(work, machine, auto="C:\\ECONTACT\\econtact.prg")
    try:
        time.sleep(25)
        r.click(*CONTACT)
        time.sleep(3)
        r.move(*PARK)
        time.sleep(1)
        base = r.shot("0-chosen")

        print("1. a row's context menu")
        r.rclick(*CONTACT)
        time.sleep(3)
        menu = r.shot("1-menu")
        r.key(K["ESC"])
        time.sleep(3)
        r.move(*PARK)
        time.sleep(1)
        after = r.shot("1-closed")
        check("the menu opens (%d pixels changed)" % differ(base, menu), differ(base, menu) > 300)
        check("Esc closes it: the screen as it was (%d pixels differ)" % differ(base, after), differ(base, after) == 0)

        print("2. Settings")
        r.ctrl(",")
        time.sleep(4)
        sett = r.shot("2-settings")
        r.key(K["ESC"])
        time.sleep(4)
        r.move(*PARK)
        time.sleep(1)
        after = r.shot("2-closed")
        check("Settings opens (%d pixels changed)" % differ(base, sett), differ(base, sett) > 3000)
        check("Esc closes it: the screen as it was (%d pixels differ)" % differ(base, after), differ(base, after) == 0)

        print("3. About")
        r.move(24, 8)
        time.sleep(2)
        r.click(60, 27)
        time.sleep(4)
        about = r.shot("3-about")
        r.key(K["RETURN"])
        time.sleep(4)
        r.move(*PARK)
        time.sleep(1)
        after = r.shot("3-closed")
        check("About opens (%d pixels changed)" % differ(base, about), differ(base, about) > 3000)
        check("Return closes it: the screen as it was (%d pixels differ)" % differ(base, after), differ(base, after) == 0)
        log = open(os.path.join(work, "hatari.log"), errors="replace").read()
        check("no bus or address error", not re.search(r"BUS ERROR|ADDRESS ERROR|Exception number", log))
    finally:
        r.stop()


main()
print("%s: %s" % (os.path.basename(__file__), "all passed" if not fails else "%d failed" % fails))
sys.exit(1 if fails else 0)
