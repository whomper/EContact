#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
# Copyright (C) 2026 AERA | Erez Yaary
"""The screenshots in docs/ and the README, taken in Hatari with the
sample contacts (tests/hatari/sample.vcf, made-up people):

    tests/hatari/docs_shots.py WORK [--memory] [--falcon M] [--st M] [--update]

On the family's machines (common/tools/machines.py): the showcase pictures
(the guidelines 1.5, decided 10 Dec 2026) on the reference configuration,
Falcon-4:256 under NVDI at 640x480, the window, a card with its round photo
beside the list, with no pointer (the screen taken twice, the pointer in
two places, each taking the other's pixels where it was), every picture
kept as a palette PNG of the screen's own colours (--falcon names another
machine); and the ST in mono (--st: st-mono.png, there to show it).

--memory takes memory-full: ECONTACT.ACC on a 1 MB ST (ST-1 in mono)
with 1,000 contacts, more than fit, and the alert that says so.

EContact working with EMail and ECal (docs/email-complete.png,
docs/ecal-invitees.png) is not taken here: no other AERA program runs in
EContact's tests (the guidelines 1.2, decided 8 Nov 2026). Those pictures
are the hub's, taken in its family run with the real programs.
They land in WORK/*/shots; --update copies them into docs/.
"""
import argparse
import os
import shutil
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(__file__))
from rig import Rig, K, SCAN  # noqa: E402
import machines  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
BIN = os.path.join(ROOT, "binary")
CLI = os.path.join(ROOT, "build", "card-cli")


def seed(folder):
    """an On My Atari address book with the sample people and two groups"""
    def cli(*a):
        subprocess.run([CLI, folder] + list(a), check=True, stdout=subprocess.DEVNULL)
    cli("local", "Contacts")
    cli("import", "Contacts", os.path.join(ROOT, "tests", "hatari", "sample.vcf"))
    cli("group-new", "Contacts", "Atari Club")
    for n in ("Grace Baker", "Daniel Hughes", "Priya Patel"):
        cli("group-add", "Atari Club", n)
    cli("group-new", "Contacts", "Family")
    cli("group-add", "Family", "Emma Johnson")


def as_accessory(hd):
    """EContact's folder at C:\\ECONTACT, its settings in the root"""
    folder = os.path.join(hd, "ECONTACT")
    seed(folder)
    with open(os.path.join(folder, "econtact.inf"), newline="") as f:
        t = f.read()
    os.remove(os.path.join(folder, "econtact.inf"))
    lines = [("FOLDER=C:\\ECONTACT" if ln.startswith("FOLDER=") else ln) for ln in t.split("\r\n")]
    with open(os.path.join(hd, "econtact.inf"), "w", newline="") as f:
        f.write("\r\n".join(lines))
    shutil.copy(os.path.join(BIN, "econtact.acc"), os.path.join(hd, "econtact.acc"))


def program(work, machine, shots):
    """ECONTACT.PRG on its own"""
    hd = os.path.join(work, "hd")
    shutil.rmtree(work, ignore_errors=True)
    os.makedirs(hd)
    seed(hd)
    shutil.copy(os.path.join(BIN, "econtact.prg"), os.path.join(hd, "econtact.prg"))
    r = Rig(work, machine)
    try:
        time.sleep(16)
        shots(r)
    finally:
        r.stop()
    return os.path.join(work, "shots")


def memory_full(work, machine):
    """the accessory on a 1 MB ST with more contacts than fit"""
    hd = os.path.join(work, "hd")
    shutil.rmtree(work, ignore_errors=True)
    folder = os.path.join(hd, "ECONTACT")
    os.makedirs(folder)
    first = "Anna Ben Clara David Emma Frank Grace Henry Iris Jack Kate Liam Mia Noah Olivia Paul".split()
    last = "Anderson Baker Carter Davis Evans Foster Green Hughes Irwin Jones Klein Lewis Moore".split()
    vcf = os.path.join(work, "many.vcf")
    with open(vcf, "w", newline="") as f:
        for i in range(1000):
            g, fam = first[i % len(first)], last[(i // len(first)) % len(last)]
            f.write("BEGIN:VCARD\r\nVERSION:3.0\r\nN:%s;%s;;;\r\nFN:%s %s\r\nORG:Globex;\r\n"
                    "EMAIL;type=INTERNET;type=HOME:%s.%s%d@example.com\r\n"
                    "TEL;type=CELL:+1 555 01%02d\r\nUID:DOCS-%04d\r\nEND:VCARD\r\n"
                    % (fam, g, g, fam, g.lower(), fam.lower(), i, i % 100, i))
    subprocess.run([CLI, folder, "local", "Contacts"], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([CLI, folder, "import", "Contacts", vcf], check=True, stdout=subprocess.DEVNULL)
    with open(os.path.join(folder, "econtact.inf"), newline="") as f:
        t = f.read()
    os.remove(os.path.join(folder, "econtact.inf"))
    lines = [("FOLDER=C:\\ECONTACT" if ln.startswith("FOLDER=") else "START=5" if ln.startswith("START=")
              else ln) for ln in t.split("\r\n")]
    with open(os.path.join(hd, "econtact.inf"), "w", newline="") as f:
        f.write("\r\n".join(lines))
    shutil.copy(os.path.join(BIN, "econtact.acc"), os.path.join(hd, "econtact.acc"))
    r = Rig(work, machine, auto="")
    try:
        time.sleep(120)                 # read in the background, as far as memory goes
        r.click(30, 8)                  # Desk
        time.sleep(1.5)
        r.click(60, 59)                 # EContact: the window, and the alert
        time.sleep(12)
        r.move(600, 30)                 # the pointer off the alert
        time.sleep(1)
        r.shot("memory-full")
        r.key(K["RETURN"])
    finally:
        r.stop()
    return os.path.join(work, "shots")


def palette(path):
    """the picture as a palette PNG of the screen's own colours (1.5)"""
    from PIL import Image
    im = Image.open(path).convert("RGB")
    cols = im.getcolors(256)
    if cols is None:
        raise RuntimeError("%s: more than 256 colours" % path)
    im.quantize(colors=len(cols), method=Image.Quantize.MAXCOVERAGE, dither=Image.Dither.NONE).save(path, optimize=True)
    q = Image.open(path).convert("RGB")
    if list(q.getdata()) != list(im.getdata()):
        raise RuntimeError("%s: the palette changed a colour" % path)


def clean_shot(r, name, a=(630, 470), b=(10, 470)):
    """NAME with no pointer: taken with the pointer at A and at B, each
    taking the other's pixels around where its pointer was"""
    from PIL import Image
    r.move(*a)
    time.sleep(1)
    pa = r.shot(name + "-a")
    r.move(*b)
    time.sleep(1)
    pb = r.shot(name + "-b")
    ia, ib = Image.open(pa).convert("RGB"), Image.open(pb).convert("RGB")
    box = (max(a[0] - 20, 0), max(a[1] - 24, 0), a[0] + 24, a[1] + 28)
    ia.paste(ib.crop(box), box[:2])
    out = os.path.join(os.path.dirname(pa), name + ".png")
    ia.save(out)
    os.remove(pa)
    os.remove(pb)
    return out


def falcon_shots(r):
    time.sleep(4)                        # the first card's photo
    r.click(200, 204)                    # Maya Carter
    time.sleep(5)                        # her photo, decoded the first time
    clean_shot(r, "window")
    r.ctrl("e")
    time.sleep(2)
    r.shot("edit")
    r.click(120, 191)                    # Phone
    time.sleep(1)
    r.shot("edit-phone")
    r.key(K["UNDO"])                     # Cancel (Esc would empty a field: 3.5)
    time.sleep(1)
    r.click(80, 166)                     # the Atari Club group
    time.sleep(5)
    r.shot("group")
    r.click(80, 101)                     # All Contacts
    time.sleep(1)
    r.type("pi", pace=0.15)
    time.sleep(1.5)
    r.shot("search")
    r.click(200, 114)                    # Piotr Kowalski, the second found
    time.sleep(1)
    r.xdo("click", "3")                  # right-click: the contact's menu
    time.sleep(1.5)
    r.shot("context-menu")
    r.key(K["ESC"])
    time.sleep(1)
    r.click(579, 73)                     # the menu
    time.sleep(1.5)
    r.click(500, 93 + 7 * 18)             # Sync contact photos... (About first: 2.0)
    time.sleep(3.5)
    r.shot("photo-sync")
    time.sleep(20)
    r.key(K["RETURN"])                   # "6 photos made."


def st_shots(r):
    time.sleep(8)                        # an 8 MHz ST decodes the photo
    r.shot("st-mono")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("work")
    ap.add_argument("--falcon", default=machines.ERZ_MACHINE)
    ap.add_argument("--st", default="ST:mono")
    ap.add_argument("--memory", action="store_true", help="memory-full, on ST-1")
    ap.add_argument("--update", action="store_true", help="copy them into docs/")
    a = ap.parse_args()
    if a.falcon == machines.ERZ_MACHINE:
        os.environ.update(machines.erz_env())     # under NVDI, the reference configuration
    dirs = [program(os.path.join(a.work, "falcon"), a.falcon, falcon_shots),
            program(os.path.join(a.work, "st"), a.st, st_shots)]
    if a.memory:
        dirs.append(memory_full(os.path.join(a.work, "memory"), "ST-1:mono"))
    for d in dirs:
        for f in sorted(os.listdir(d)):
            if not f.endswith(".png") or f.startswith("grab"):
                continue
            palette(os.path.join(d, f))
            print(os.path.join(d, f))
            if a.update:
                shutil.copy(os.path.join(d, f), os.path.join(ROOT, "docs", f))


if __name__ == "__main__":
    main()
