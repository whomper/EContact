# EContact

<img src="docs/icon.png" width="96" align="right" alt="EContact icon: an address card with a tab at the top, a blue portrait of a person on the left and lines of text on the right">

Every contact you keep, on your Atari. EContact keeps your address book in step with iCloud, Fastmail, Nextcloud
or any CardDAV server, faces and all, on every Atari from a 1 MB ST to a Falcon, a TT and the FireBee.

**Highlights**

- **Your contacts, both ways:** add someone on the ST and they are on your phone and computer at their next sync,
  with iCloud, Fastmail, Nextcloud, Radicale or any CardDAV server; Google's as a vCard import.
- **Faces on the cards:** their photos, JPEG or PNG, in full colour on a Falcon, still recognisable in black and
  white on an ST.
- **The address book of [EMail](https://github.com/whomper/EMail) and [ECal](https://github.com/whomper/ECal):**
  type a few letters of a name to address a message or invite someone, even when EContact isn't loaded.
- **Secure on the Atari itself:** a TT, Falcon or FireBee talks HTTPS to the server on its own, the Falcon's DSP
  doing the heavy maths; an ST goes through the AERA Gateway.
- **Always at hand:** a desk accessory in every program's Desk menu, or a program of its own.
- **Laid out like the Mac's Contacts:** groups, people, the chosen card; choose several and send them one email.
- **Fast on a stock 8 MHz ST:** 600 contacts, a search that answers as you type, never a pause you notice.
- **Hebrew too:** names and notes right to left, the Israeli keyboard on F10.

![EContact on a Falcon: the groups on the left, the people sorted by last name, and Maya Carter's card with her colour photo, phones, emails and address](docs/window.png)

## Getting started

Download the latest **[release](https://github.com/whomper/EContact/releases/latest)**: `econtact-x.y.zip` for an
ST, STE, TT or Falcon, or `econtact-x.y-firebee.zip` for a FireBee. Both hold the same names:

| File | What it is |
|---|---|
| `econtact.acc`, `econtact.prg` | the accessory, and the same as a program with a menu bar |
| `tls.ovl`, `cacert.pem`, `roots.dat` | a Direct connection on a TT, Falcon or FireBee |
| `pic.ovl` | a Falcon's photos drawn with its DSP (not in the FireBee's) |
| `econtact.hyp`, `econtact.ref` | the guide, for the Help key |
| `icons/` | the desktop icon |

1. Copy `econtact.acc` to the root of your boot drive (2 MB or more; on a 1 MB ST start `econtact.prg`
   from the desktop instead).
2. Put the other files in a folder; the first time it opens, EContact asks where.
3. On an ST or STE, set up the AERA Gateway (below).
4. Reboot, choose **E-Contacts** in the Desk menu and add your account, with an
   [app password](docs/GUIDE.md#app-passwords-icloud-fastmail) for iCloud or Fastmail.

**Needs:** TOS 1.04 to 4.x, EmuTOS, MagiC, MiNT or FireTOS; ST high or medium, TT or Falcon resolution;
1 MB of RAM for the program, 2 MB for the accessory; STinG or MiNTnet.

More: [docs/SETUP.md](docs/SETUP.md), the [user guide](docs/GUIDE.md), [docs/DETAILS.md](docs/DETAILS.md).

## How it reaches the servers

Contacts servers want HTTPS. A TT, Falcon or FireBee does it itself (a Direct connection, `tls.ovl`); an
ST or STE goes through the [AERA Gateway](https://github.com/whomper/AERA-Gateway#readme), a small service at
home shared with ECal and EMail. An On My Atari address book needs no server.

## Building

```sh
sudo apt install gcc-m68k-linux-gnu python3 zip
make          # binary/: the programs and their files (econtact.hyp too, with hcp)
make firebee  # binary/firebee/: the FireBee's programs
make dist     # dist/: the two zips
```

Releases, the help file and the icons: [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md).

## Source

```
src/      the contacts core: vCard, CardDAV, accounts, caches, photos
ui/       the GEM program: window, list, card, editor, dialogs
common/   code shared with the other AERA programs
docs/     the user guide and the longer docs
```

The full list: [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md#source).

## Tests

EContact is tested on a real Falcon and in daily use there, and on the family's emulated machines: the ST, TT,
FireBee and 68060, and MiNT on a graphics card. `make test` runs the core's tests; the rest (CardDAV, fuzzing, the
emulated machines' rigs, the address books they open) is in [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md#tests).

## Licence

GPL, version 2 or later: see [COPYING](COPYING). Copyright (C) 2026 AERA | Erez Yaary. It includes
[BearSSL](common/third_party/bearssl) (MIT), ChaN's [TJpgDec](third_party/tjpgd) and Mozilla's root
certificates (MPL 2.0), under their own licences.

---

Part of **AERA** for Atari: [ECal](https://github.com/whomper/ECal) · [EContact](https://github.com/whomper/EContact) · [EMail](https://github.com/whomper/EMail) · [EFTP](https://github.com/whomper/EFTP) · [EHypView](https://github.com/whomper/EHypView) · [ClaudeST](https://github.com/whomper/ClaudeST) · [EWeb](https://github.com/whomper/EWeb) · [EUpdate](https://github.com/whomper/EUpdate) · [EPDF](https://github.com/whomper/EPDF) · [EBackup](https://github.com/whomper/EBackup) · [EPlay](https://github.com/whomper/EPlay) · [EVideo](https://github.com/whomper/EVideo) · 8-bit: [EDOS](https://github.com/whomper/EDOS) · [EFTP_XL](https://github.com/whomper/EFTP_XL) · Gateway: [AERA-Gateway](https://github.com/whomper/AERA-Gateway)
