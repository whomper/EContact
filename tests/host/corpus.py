#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
# Copyright (C) 2026 AERA | Erez Yaary
"""EContact's corpus (the guidelines 1.7, decided 10 Dec 2026): address
books made to match real ones, for the rigs and the speed pairs:

    tests/host/corpus.py OUT.vcf typical|heavy

typical  600 people as a phone's book holds them: a third with a photo
         (300 x 300 JPEGs, 8 to 20 KB), one to three phones and emails
         with Apple's labels, addresses, companies, birthdays, notes,
         nicknames, a tenth in Hebrew, categories, and 6 group cards
         (Apple's X-ADDRESSBOOKSERVER-KIND:group) of 5 to 40 members
heavy    1,200 people: seven in ten with a photo (up to 640 x 640, some
         80 KB), up to five phones, four emails, three addresses, notes
         of several lines, 20 group cards up to 150 members

Everything in them is made up: the names drawn from lists, example.com's
addresses and 555 numbers, the portraits drawn here (a head, hair and
shoulders on a coloured ground, as tests/hatari/add_sample_photos.py
draws the sample people's). The same files every time (fixed seeds), so
a base and a candidate are timed on the same book. docs/DEVELOPMENT.md
lists the cases.
"""
import base64
import io
import random
import sys

from PIL import Image, ImageDraw

FIRST = ("Anna Ben Clara David Emma Frank Grace Henry Iris Jack Kate Liam Mia Noah Olivia Paul Quinn Rosa Sam "
         "Tara Uma Victor Wendy Xavier Yara Zoe Aiko Bruno Chloe Diego Elif Farid Greta Hugo Ines Jonas Kenji "
         "Lena Marco Nadia Oscar Pia Rafael Sofia Tomas Ugo Vera Wim Yusuf Zara").split()
LAST = ("Anderson|Baker|Carter|Davis|Evans|Foster|Garcia|Hughes|Ito|Johnson|Kowalski|Lopez|Miller|Nakamura|"
        "Okafor|Patel|Quintero|Rossi|Schmidt|Tanaka|Ueda|Varga|Weber|Xu|Yilmaz|Zimmermann|Dubois|Fischer|"
        "Novak|Petrov|Lindqvist|Moreau|O'Brien|MacLeod|van Dijk|de Souza|Haddad|Svensson|Kaur|Mensah").split("|")
HEB_FIRST = "אבי דנה עזרא שירה " \
            "נועה יעל עומר טל".split()
HEB_LAST = "כהן לוי מזרחי פרץ " \
           "ביטון פרידמן כץ גולד".split()
COMPANIES = ("Pixel Press", "Northwind Traders", "Globex", "Initech", "Blue Harbour Studio", "Acme Robotics",
             "Riverside Clinic", "The Corner Bakery", "Atari Users Club", "Helix Labs", "Sunrise Travel",
             "Oakwood School", "Metro Taxi", "City Library", "Green Leaf Gardens")
TITLES = ("Editor", "Engineer", "Manager", "Teacher", "Designer", "Doctor", "Sales", "Director", "Developer",
          "Nurse", "Accountant", "Photographer", "Owner", "Student", "")
STREETS = ("Herzl St", "High Street", "Rue de la Paix", "Hauptstrasse", "Hudson Street", "Via Roma",
           "Calle Mayor", "Kungsgatan", "Station Road", "Dizengoff St", "Elm Avenue", "Church Lane")
CITIES = (("Tel Aviv", "", "6100000", "Israel"), ("London", "", "SW1A 1AA", "United Kingdom"),
          ("Paris", "", "75002", "France"), ("Berlin", "", "10115", "Germany"),
          ("New York", "NY", "10013", "United States"), ("Rome", "", "00184", "Italy"),
          ("Madrid", "", "28013", "Spain"), ("Stockholm", "", "111 52", "Sweden"),
          ("Tokyo", "", "100-0001", "Japan"), ("Toronto", "ON", "M5H 2N2", "Canada"))
PHONES = ("type=CELL;type=VOICE", "type=HOME;type=VOICE", "type=WORK;type=VOICE", "type=IPHONE;type=CELL",
          "type=MAIN", "type=HOME;type=FAX", "type=WORK;type=FAX", "type=PAGER", "type=OTHER;type=VOICE")
EMAILS = ("type=INTERNET;type=HOME", "type=INTERNET;type=WORK", "type=INTERNET", "type=INTERNET;type=OTHER")
NOTES = ("Met at the Atari fair, wants the Falcon manual back.", "Call after six.",
         "Allergic to nuts\\, remember for the party.", "Old friend from school.",
         "Ask about the CT60 board.", "Prefers email to phone calls.",
         "Dentist on the second floor\\, ring twice.", "Owes me a book.")
GROUP_NAMES = ("Family", "Work", "Atari Club", "Neighbours", "School", "Football", "Book Club", "Doctors",
               "Travel", "Music", "Suppliers", "Customers", "Choir", "Running", "Old Friends", "Garden",
               "Volunteers", "Chess", "Photography", "Cycling")

CASES = {
    "typical": dict(n=600, photo=0.33, sizes=(300,), q=(70, 90), phones=3, emails=3, adrs=1, note_lines=1,
                    groups=6, members=(5, 40), seed=11),
    "heavy": dict(n=1200, photo=0.7, sizes=(300, 480, 640), q=(80, 95), phones=5, emails=4, adrs=3, note_lines=6,
                  groups=20, members=(20, 150), seed=12),
}


def portrait(r, size, quality):
    """a made-up person, drawn: hair, a face and shoulders on a coloured ground"""
    def col(lo=60, hi=240):
        return tuple(r.randint(lo, hi) for _ in range(3))
    skin = r.choice(((236, 196, 160), (230, 185, 150), (205, 150, 110), (180, 120, 85), (140, 95, 60),
                     (250, 215, 190)))
    hair = r.choice(((60, 35, 20), (150, 90, 40), (230, 190, 90), (30, 25, 20), (170, 80, 40), (200, 200, 200)))
    im = Image.new("RGB", (300, 300), col())
    d = ImageDraw.Draw(im)
    for _ in range(r.randint(0, 4)):            # something behind them
        x, y = r.randint(0, 260), r.randint(0, 120)
        d.ellipse((x, y, x + r.randint(20, 90), y + r.randint(20, 90)), fill=col())
    if r.random() < 0.4:
        d.rounded_rectangle((85, 70, 215, 230), 50, fill=hair)
    d.ellipse((40, 205, 260, 420), fill=col(30, 220))
    d.rectangle((128, 170, 172, 225), fill=skin)
    d.ellipse((95, 70, 205, 195), fill=skin)
    d.pieslice((90, 55, 210, 165), 180, 360, fill=hair)
    for ex in (127, 165):
        d.ellipse((ex - 6, 120, ex + 6, 132), fill=(40, 30, 30))
    d.arc((125, 135, 175, 170), 20, 160, fill=(150, 60, 60), width=4)
    if r.random() < 0.2:                        # glasses
        for ex in (127, 165):
            d.ellipse((ex - 14, 112, ex + 14, 140), outline=(20, 20, 20), width=3)
    if size != 300:
        im = im.resize((size, size), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, "JPEG", quality=quality)
    return b.getvalue()


def fold(line):
    """a vCard line folded at 75 octets, as the Mac writes them"""
    out, cur = [], b""
    for ch in line:
        c = ch.encode()
        if len(cur) + len(c) > (75 if not out else 74):
            out.append(cur)
            cur = b""
        cur += c
    out.append(cur)
    return b"\r\n ".join(out).decode() + "\r\n"


def esc(s):
    return s.replace("\\", "\\\\").replace(",", "\\,").replace(";", "\\;")


def person(r, i, c):
    heb = r.random() < 0.1
    g = r.choice(HEB_FIRST if heb else FIRST)
    fam = r.choice(HEB_LAST if heb else LAST)
    uid = "CORPUS-%05d" % i
    mail = "%s.%s%d" % (r.choice(FIRST).lower(), r.choice(LAST).lower().replace(" ", "").replace("'", ""), i)
    p = ["BEGIN:VCARD", "VERSION:3.0", "PRODID:-//Apple Inc.//iPhone OS 18.1//EN",
         "N:%s;%s;;;" % (esc(fam), esc(g)), "FN:%s %s" % (g, fam)]
    if r.random() < 0.05:
        p.append("NICKNAME:%s" % r.choice(FIRST))
    if r.random() < 0.6:
        p.append("ORG:%s;" % r.choice(COMPANIES))
        t = r.choice(TITLES)
        if t:
            p.append("TITLE:%s" % t)
    for k in range(r.randint(1, c["phones"])):
        lab = r.choice(PHONES) + (";type=pref" if k == 0 else "")
        p.append("TEL;%s:+%d %d 555 %04d" % (lab, r.choice((1, 44, 33, 49, 972, 81)), r.randint(20, 99),
                                             r.randint(0, 9999)))
    for k in range(r.randint(0 if r.random() < 0.15 else 1, c["emails"])):
        p.append("EMAIL;%s%s:%s%s@example.%s" % (r.choice(EMAILS), ";type=pref" if k == 0 else "",
                                                 mail, "" if k == 0 else str(k), r.choice(("com", "org", "net"))))
    for k in range(r.randint(0, c["adrs"])):
        city, region, code, country = r.choice(CITIES)
        p.append("item%d.ADR;type=%s:;;%d %s;%s;%s;%s;%s" % (k + 1, r.choice(("HOME", "WORK")),
                                                             r.randint(1, 240), r.choice(STREETS), city,
                                                             region, code, country))
        p.append("item%d.X-ABADR:%s" % (k + 1, "us" if country == "United States" else "il"))
    if r.random() < 0.3:
        p.append("BDAY:%d-%02d-%02d" % (r.randint(1940, 2015), r.randint(1, 12), r.randint(1, 28)))
    if r.random() < 0.15:
        p.append("URL;type=HOME:https://www.example.com/%s" % mail)
    if r.random() < 0.2:
        p.append("NOTE:" + "\\n".join(r.choice(NOTES) for _ in range(r.randint(1, c["note_lines"]))))
    if r.random() < 0.25:
        p.append("CATEGORIES:" + ",".join(sorted(set(r.choice(GROUP_NAMES[:6]) for _ in range(r.randint(1, 2))))))
    if r.random() < c["photo"] or fam == LAST[0]:  # the first in the list has one (speed.py's Clr/Home)
        jpg = portrait(r, r.choice(c["sizes"]), r.randint(*c["q"]))
        p.append("PHOTO;ENCODING=b;TYPE=JPEG:" + base64.b64encode(jpg).decode())
    p += ["UID:%s" % uid, "END:VCARD"]
    return uid, "".join(fold(x) for x in p)


def make(out, case):
    c = CASES[case]
    r = random.Random(c["seed"])
    uids = []
    with open(out, "w", newline="", encoding="utf-8") as f:
        for i in range(c["n"]):
            uid, text = person(r, i, c)
            uids.append(uid)
            f.write(text)
        for k in range(c["groups"]):
            members = r.sample(uids, r.randint(*c["members"]))
            lines = ["BEGIN:VCARD", "VERSION:3.0", "PRODID:-//Apple Inc.//iPhone OS 18.1//EN",
                     "N:%s" % GROUP_NAMES[k], "FN:%s" % GROUP_NAMES[k], "X-ADDRESSBOOKSERVER-KIND:group"]
            lines += ["X-ADDRESSBOOKSERVER-MEMBER:urn:uuid:%s" % m for m in members]
            lines += ["UID:CORPUS-GROUP-%02d" % k, "END:VCARD"]
            f.write("".join(fold(x) for x in lines))


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[2] not in CASES:
        sys.exit(__doc__)
    make(sys.argv[1], sys.argv[2])
