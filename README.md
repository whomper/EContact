# EContact

<img src="docs/icon.png" width="96" align="right" alt="EContact icon: an address card with a tab at the top, a blue portrait of a person on the left and lines of text on the right">

An address book for the Atari ST, STE, TT, Falcon and FireBee, written in C for GEM, that syncs with iCloud and
other CardDAV servers.

**Highlights**

- **Like the Mac's Contacts:** groups on the left, people under a search field, the chosen card on the right
- **iCloud and CardDAV** (Fastmail, Nextcloud, Radicale...), synced both ways, with their groups
- **Contacts' photos**, JPEG and PNG, on any screen, in their own colours in 256
- **The address book of [EMail](https://github.com/whomper/EMail) and [ECal](https://github.com/whomper/ECal):** pick people to write to and to invite, even while EContact isn't loaded
- **A desk accessory or a program**, with right-click menus, drag and drop and iconify
- **Every Atari:** ST, STE, TT and Falcon, and the FireBee in a package of its own
- **Secure:** TLS 1.2 on a TT, Falcon or FireBee, the curves on the Falcon's DSP; the AERA Gateway for an ST or STE
- **Several contacts at once:** Shift+click, Control+click, Select all
- **Hebrew** names and notes right to left, the Israeli keyboard on F10
- **Works offline** from its own copy; vCard import and export

![EContact on a Falcon: the groups on the left, the people sorted by last name, and Maya Carter's card with her colour photo, phones, emails and address](docs/window.png)

## Getting started

Download the latest **[release](https://github.com/whomper/EContact/releases/latest)**: `econtact-x.y.zip` for an
ST, STE, TT or Falcon, or `econtact-x.y-firebee.zip` for a FireBee. Both hold the same names:

| File | What it is |
|---|---|
| `econtact.acc` | the accessory (the FireBee's made for its ColdFire) |
| `econtact.prg` | the same, to start from the desktop, with a menu bar |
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

The whole setup is in [docs/SETUP.md](docs/SETUP.md), using it in the [user guide](docs/GUIDE.md), how it
works in [docs/DETAILS.md](docs/DETAILS.md).

## How it reaches the servers

Contacts servers want HTTPS. A TT, Falcon or FireBee does it itself (a Direct connection, `tls.ovl`); an
ST or STE goes through the [AERA Gateway](https://github.com/whomper/AERA-Gateway#readme), a small service
on a Raspberry Pi at home shared with ECal and EMail, which talks HTTPS to the server for it. An On My
Atari address book needs no server at all.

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

`make test` runs the core's tests; the rest (CardDAV, fuzzing, the Hatari rigs) is in [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md#tests).

## Licence

GPL, version 2 or later: see [COPYING](COPYING). Copyright (C) 2026 AERA | Erez Yaary. It includes
[BearSSL](common/third_party/bearssl) (MIT), ChaN's [TJpgDec](third_party/tjpgd) and Mozilla's root
certificates (MPL 2.0), under their own licences.

---

Part of **AERA** for Atari: [ECal](https://github.com/whomper/ECal) · [EContact](https://github.com/whomper/EContact) · [EMail](https://github.com/whomper/EMail) · [EFTP](https://github.com/whomper/EFTP) · [EHypView](https://github.com/whomper/EHypView) · [ClaudeST](https://github.com/whomper/ClaudeST) · [EWeb](https://github.com/whomper/EWeb) · [EUpdate](https://github.com/whomper/EUpdate) · [EPDF](https://github.com/whomper/EPDF) · 8-bit: [EDOS](https://github.com/whomper/EDOS) · [EFTP_XL](https://github.com/whomper/EFTP_XL) · Gateway: [AERA-Gateway](https://github.com/whomper/AERA-Gateway)
