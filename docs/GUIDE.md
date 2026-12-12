# EContact - user guide

Contacts for the ST, TT and Falcon, like the Mac's Contacts:
iCloud and other CardDAV address books, or contacts kept on the Atari
alone, with EMail and ECal finding the people in it.

## Installing

EContact is a desk accessory: TOS loads it at boot from the root of the
boot drive, and it waits in the Desk menu as **E-Contacts** until you
choose it. It needs TOS 1.04 or later (EmuTOS, MagiC and MiNT too), 2 MB
of memory or more, and STinG or MiNTnet for the network. On a 1 MB ST use
`ECONTACT.PRG`, which runs there: the accessory takes nothing on a 1 MB
machine, and choosing it in the Desk menu says "EContact needs an Atari
with 2 MB or more. Remove ECONTACT.ACC from the boot drive."

**With STinG, set the Delay in STING.CPX to suit the machine:** 10 on a
Falcon or TT, 25 to 50 on an ST, as STinG's manual says. STinG looks at
the network card that often, so it sets the speed of every STinG
program, EContact's refreshes and photos included: on a Falcon with a
NetUSBee, Delay 10 took downloads from 40 to 75 KB/s. On a NetUSBee,
keep STinG's TCP receive window at 5840 (MSS 1460): the card holds
about four full packets.

**A quiet start.** At boot the accessory only takes its memory. A minute
later it reads your address books, a little at a time between the other
programs' turns (never more than 50 ms in one go on a Falcon, 100 ms on
an ST), and waits while you move the mouse or type, or while
`ECONTACT.PRG` runs. So the first opening is at once. `START=` in
`ECONTACT.INF` says when it begins: a number of seconds after the Atari
starts (60), `now`, or `opened` (not until you first open it). Opened
before it is done, it reads the rest at once.

| Your Atari        | Copy to the root | Connects                        |
|-------------------|------------------|---------------------------------|
| Falcon, TT        | `ECONTACT.ACC`   | by itself (a Direct connection, with `TLS.OVL` in the folder) or through the Gateway |
| CT60, CT63 (68060)| `ECONTACT.ACC`   | by itself (with `TLS060.OVL`, made for the 68060, in the folder) or through the Gateway |
| ST, STE, Mega ST  | `ECONTACT.ACC`   | through the Gateway |
| FireBee           | `ECONTACT.ACC` from the FireBee package | by itself (its own `TLS.OVL`) or through the Gateway |

A release has two packages with the same names inside:
`ECONTACT-x.y.ZIP` for every ST, STE, TT and Falcon, and
`ECONTACT-x.y-FIREBEE.ZIP` for a FireBee, made for its ColdFire. Each
says so, and stops, on the other's machine. (Until 1.63 an ST had
`ECONTST.ACC`: delete it.)

The settings are in `ECONTACT.INF` in the root of the boot drive, where
the accessory can always find them at boot. Everything else is in
EContact's folder. It can be any folder on any drive, with any name, and
you don't have to make it first: `FOLDER=` in `ECONTACT.INF` says where
it is (see below for how EContact learns it). Here it is `C:\ECONTACT`:

```
C:\ECONTACT.ACC
C:\ECONTACT.INF           settings, accounts, address books; FOLDER= names the folder
C:\ECONTACT\              EContact's folder (any folder will do):
    ECONTACT.PRG          the program, if you use it
    ECONTACT.KEY          the key the passwords in ECONTACT.INF are encrypted with
    CACHE\                a copy of every address book: BOOKnnnn.DAT the cards,
                          .PHO their photos, .IDX the contacts ready to read
    CACHE\PHOTOS.PAK      the photos, made small for the screen, in one file
    CACHE\NEAR.DAT        each colour's nearest pen, kept for the next start
    ECONTACT.FNT          which GDOS fonts are fixed-width (made by Font...)
    TLS.OVL               a Direct connection: the TLS, loaded when it is used (copy it here;
                          the FireBee package has its own, built for the ColdFire)
    TLS060.OVL            the same for a 68060 (a CT60 or CT63), loaded there in place of
                          TLS.OVL (copy it here; not in the FireBee package)
    PIC.OVL               the photos made faster, on a Falcon's DSP too; loaded on a TT,
                          Falcon or 68060 (copy it here; not in the FireBee package)
    CACERT.PEM            a Direct connection: root certificates (copy them here)
    ROOTS.DAT             a Direct connection: the same, decoded ahead of time
    SEED.DAT              a Direct connection: randomness kept for the next start
    SIGS.DAT              a Direct connection: certificate signatures already checked
    ECONTACT.LOG          with Write a log on
    CRASH.LOG             what happened, if ECONTACT.PRG ever crashes
    ECONTACT.HYP          this guide, for EHypView or ST-Guide: the Help key opens it
    ECONTACT.REF          its pages' names, for ST-Guide's index
```

`ECONTACT.HYP` can also go in your help viewer's own folder of guides
(e.g. `C:\GUIDES`) instead: the Help key looks in EContact's folder
first, then asks the viewer to find it. Under MiNT and MagiC, the viewer
named by `STGUIDE=` in the system's environment (`setenv STGUIDE
C:\HYPVIEW\HYPVIEW.APP` in XAAES.CNF, `#_ENV STGUIDE=...` in MAGX.INF)
is asked first, and started when it isn't running.

- **`ECONTACT.PRG`** is the same program, to start from the desktop or a
  shell; it ends when its window closes. It has a menu bar (**File**,
  **View**, **Contact**, **Options**, **Help**) with the commands of the
  accessory's menu. It uses the folder it was started from as EContact's
  folder and writes that into `FOLDER=`, so starting it once from your
  folder is all it takes for the accessory to find it too.
- **Both installed:** they share the settings and the folder, and never
  work on them at once. While `ECONTACT.PRG` runs, EContact in the Desk
  menu brings the program's window to the front instead of opening the
  accessory's; when the program has changed the files, the accessory
  reads them all again as it next opens. Under MagiC or MiNT, where the
  accessory runs beside the programs, starting `ECONTACT.PRG` opens the
  accessory instead.
- **The accessory** reads `FOLDER=` when it starts. If it's empty, or
  the folder isn't there any more, the first time you open EContact it
  asks where the folder is: **Locate...** opens the file selector (pick
  any file in the folder), **Use C:** (the boot drive) makes and uses
  `C:\ECONTACT`, **Cancel** leaves the window closed. The answer is kept
  in `FOLDER=`.
- Settings kept in the folder instead (`C:\ECONTACT\ECONTACT.INF`, or
  `ECONTACT.INF` next to the program) are copied to the root the first
  time, when there are none there.

**Memory.** The accessory takes its memory once, at boot, and only what
it needs: it measures what its contacts take at their busiest, with room
for a photo shown and a sync, and writes that to ECONTACT.INF (`MEMKB=`)
for the next start. 200 contacts take about 200 KB. The first start,
before it has measured, takes 1.5 MB on a Falcon or TT (4 MB from TT/Fast
RAM where there is some; 150 KB more with a Direct connection on, for
`TLS.OVL`) and 2 MB on an ST, at most a quarter of what's free: about
375 KB on 2 MB (750 contacts), 850 KB on 4 MB (1,700), and up to half of
what's free at the next start when the contacts need it (1.8 MB on 4 MB:
3,700). `HEAPKB=` in ECONTACT.INF sets an amount of your own, in
kilobytes (`ECONTACT.PRG` takes what it needs from all that is free). If
contacts don't fit, the window says how many aren't shown, and EContact
takes more the next time the Atari starts.

**On a 1 MB ST** the accessory doesn't run (see Installing): use
`ECONTACT.PRG`, beside EMail or ECal as you like.

![Contacts that don't fit](memory-full.png)

**TT RAM.** On a TT, or a Falcon with an accelerator's Fast RAM, TOS
loads EContact into TT RAM, and its memory comes from there too, leaving
ST RAM to the programs that need it. The accessory's memory comes from TT
RAM then (4 MB the first time, what it measured after). The About box says "TT RAM" when EContact
runs there, and with **Write a log** on, the log's first line says where
the program and its memory are.

## Updating

Copy the new release's files over the old ones, `ECONTACT.ACC` to the
root of the boot drive and the rest into
EContact's folder, and reboot. The settings, the accounts and the
copies of your address books are kept. Now and then a new version reads
every card once more at its first start (when the way cards are read
has changed): 600 contacts take about 13 seconds on a Falcon. The
About box says which version is running.

## Accounts

Options > **Add account...** (in the accessory, the menu: the button at the
top right):

- **iCloud**: your Apple ID and an **app-specific password**, not your
  Apple ID's own password (see
  [App passwords (iCloud, Fastmail)](#app-passwords-icloud-fastmail)).
  EContact finds your address book at contacts.icloud.com.
- **Other CardDAV account**: the server's address (for instance
  `https://carddav.fastmail.com/`, `https://cloud.example.org/remote.php/dav`,
  or the address of one address book), user name and password. Fastmail
  wants an app password too (the same page). Google wants OAuth, which
  EContact can't do: export your contacts as a .vcf file at
  contacts.google.com and import it into an On My Atari book.
- **On My Atari**: an address book kept only on this computer.

Servers want a secure connection: in **Settings > Gateway** either
type the address of the Gateway or, on a Falcon or TT (a
68020 or better), turn on **Direct connection**. That is TLS on the
Atari itself, in `TLS.OVL` in EContact's folder: EContact loads it into
its memory (about 140 KB) when you turn it on, and says at once if
something is wrong (the file missing, an Atari without a 68020). An ST
never loads it.

The Gateway is the `dav` service of the AERA Gateway. Set it up as
AERA-Gateway's own page says (github.com/whomper/AERA-Gateway, its
latest release), with the `dav` service, answering your Atari's address
(ATARI_IP, 192.168.1.x) alone. One Gateway serves ECal and EContact
alike: if ECal already works through it, there is nothing more to set
up.

- In EContact: **Settings > Gateway**, **Address:** the Gateway's
  address, **Port:** 8180.

AERA-Gateway's README (github.com/whomper/AERA-Gateway) tells the rest.

Right-click an account's name on the left to refresh it, change its
settings or delete it from this Atari (nothing is deleted on the server).
An On My Atari account's menu makes more address books (**New Address
Book...**). Right-click an address book to make a group in it, import
into it, export it, make it the one new contacts go into, and refresh
it (a server's) or delete it (one on this Atari).

## App passwords (iCloud, Fastmail)

Cloud services don't take your normal password from a program like
EContact: they refuse it, and EContact says the server refused the user
name or password. Instead you make an **app password** on the service's
website, a password for EContact alone, and type it into EContact's
**Password** field in place of your normal one. You can revoke it on
the same page at any time: EContact is then refused until you give it a
new one, and your normal password and other programs aren't touched.

**iCloud** (Apple calls it an app-specific password):

- Your Apple Account needs two-factor authentication. Most have it
   already; if yours doesn't, turn it on in your iPhone's, iPad's or
   Mac's settings first.
- On a computer or phone, sign in at account.apple.com.
- In **Sign-In and Security**, choose **App-Specific Passwords**, then
   make a new one (give it a name such as EContact).
- In EContact (Options > **Add account...** > **iCloud**): your Apple
   Account's email address in **Apple ID**, the app-specific password in
   **Password**.

Apple's own page: https://support.apple.com/en-us/102654. You can have
up to 25 of them. Changing your Apple Account's password revokes them
all: make a new one then and type it in again (right-click the account
on the left, **Account settings...**).

**Fastmail** (it calls them app passwords; Standard and Professional
plans, not Basic, which has no CardDAV):

- On fastmail.com: **Settings > Privacy & Security**, **Connected apps &
   API tokens**, **Manage app passwords and access**.
- **New app password**: a name such as EContact, and access that
   includes contacts (the default, mail, contacts and calendars, does).
- In EContact (Options > **Add account...** > **Other CardDAV account**):
   `https://carddav.fastmail.com/` in **Server**, your whole Fastmail
   address in **User name**, the app password in **Password**.

Fastmail's own page:
https://www.fastmail.help/hc/en-us/articles/360058752854-App-passwords

**Google Contacts**: an app password doesn't help. Google's CardDAV
takes only an OAuth sign-in (Google's own page says it supports no other
way), and EContact can't sign in that way. Export your contacts as a
.vcf file at contacts.google.com and import them into an On My Atari
address book (File > **Import vCards...**).

## The window

![The window](window.png)

- **On the left**: All Contacts, then each account with its address books
  ("All iCloud") and their groups. Click one to see those people. The
  button at the top left (or Shift+^S) hides the list.
- **In the middle**: the people, sorted by last name under letter
  headings. Click one to see their card; the arrow keys move up and down
  (Shift: a page), Clr/Home goes to the first (Shift: the last). The scroll bar at the
  right of the list moves it: its arrows a row (held, on and on), a click
  above or below the slider a page (held, page after page until the
  slider reaches the pointer), and the slider dragged.
- **Search**: click in the field at the top of the list, or just type:
  the field takes the focus (a black frame and the cursor) until you
  click elsewhere. The list keeps those whose name, company, email,
  phone number, address or note has what you typed ("0170 123" finds
  "0170 1234567"); Backspace takes a letter back, and Esc, ^X or the
  clear button in the field takes it all.
- **On the right**: the card. Click a phone, address, birthday or note
  to copy it to the clipboard; click an email to copy it or write to it
  in EMail (a double-click writes at once). **mail** under the name writes
  to the person (asking which address when there are several). A card
  longer than the window scrolls with the window's own slider and
  arrows, at its right edge: a click on an arrow is one line, a click
  above or below the slider one page.
- **Clicks**: a row of the list or on the left is chosen as you press,
  and the window's buttons (the toolbar's, **+**, **Edit**, **mail**)
  are drawn pressed and act when you let go over them; let go elsewhere
  and nothing is done.
- **At the bottom of the card**: **+** for a new contact and **Edit**.
- The info line says how many contacts are shown and when they were last
  updated.

Where the AES can iconify windows (MultiTOS, MagiC, XaAES, N.AES), the
window has the iconify button: EContact shrinks to its icon, with the
number of contacts under it.

Under MagiC, and MiNT with XaAES, N.AES or MyAES, where other programs
run alongside EContact, its dialogs open in windows of their own, with
their names in the title bar: move one by its title bar, and its close
button is Undo (Cancel). Other programs go on while a dialog is open.
Alerts are the system's own there, as every program's are.

![A group](group.png) ![Searching](search.png)

## Photos

A contact's photo shows in the circle at the top of the card, as on the
Mac, cropped the way it was cropped on the iPhone. Photos are in the cards
themselves, or a link to iCloud's photo server, which EContact fetches
with your account.

Syncing doesn't download them: they are most of an address book (500
contacts with photos are about 12 MB), and an ST's memory and a Gateway's
link are small. The first time a card with a photo is shown, the photo is
fetched and decoded (the busy bee and "Getting the photo..."; a second or
two on a Falcon, about four seconds on an 8 MHz ST, and the time to
download it) and kept in `CACHE\PHOTOS.PAK`; after that it shows at once,
offline too. A click or a key meanwhile stops it, as Esc does, and is
done at once; the photo is fetched again when the card is next shown.

To have them all, choose **Sync contact photos...** in the menu (the
button at the right of the toolbar). A box shows who is being done, how
many are left and about how long it will take. **Stop** (or Esc) stops
at once, even in the middle of a photo; what is done is kept, and choosing
it again goes on from there. Offline, it makes the pictures of the photos already
downloaded. Some servers send the photos while syncing anyway: those are
kept as they come, and Sync contact photos only has to decode them.
With little memory free when the Atari starts (under 1.5 MB: a 1 MB ST,
or a 4 MB Falcon with NVDI and other accessories) the accessory keeps its
memory for the contacts and doesn't sync photos; `ECONTACT.PRG` can, and
each photo still comes when its contact is opened.

When it ends with EContact's window behind another program's (under MiNT
with BGEM.NG), it says so in a notification, whose **Show** brings the
window to the front; elsewhere an alert says it.

![Sync contact photos](photo-sync.png)

When someone's photo changes on another device, EContact sees it after the
next refresh and decodes the new one; a photo taken off a card goes, and
so do the pictures of deleted contacts.

On a Falcon or TT in 16 colours the photo is dithered to the screen's
colours; on an ST it is black and white. In 256 colours, while
EContact's window is in front, the photo shown takes 63 colours of its
own (the screen's pens 192 to 254), so it looks as it should; they go
back to the other programs when the window goes behind another, closes
or EContact quits. Settings > General >
**Show contacts' photos** turns them off (the initials show instead).
EContact shows JPEG photos of every kind (baseline and progressive,
CMYK too), which is what iPhones, Macs and most other places write, and
PNG photos. A photo it can't show (an iPhone's HEIC, a kind of PNG it
can't read, a damaged one) keeps the initials, and the status line says
why when the card is opened. At the
end of Sync contact photos an alert says how many weren't made and the
main reasons; with **Write a log** on, ECONTACT.LOG has a line for each
one (its name and why) and a summary.

## Changing a card

**Edit** (or a double-click, Return, ^E) opens the card's sections:

- **Name**: first, last, middle, nickname, prefix ("Dr."), suffix,
  company, department, job title; **Show as company** makes the company
  the card's name, as on the Mac.
- **Phone**, **Email**: six of each, each with its label: mobile, iPhone,
  home, work, main, home fax, work fax, pager, other, or **Custom...** for
  your own word.
- **Address**: two addresses (a third one from the Mac is kept as it is).
- **More**: the birthday as day.month.year ("17.05.1975", or "17.05"
  without the year), web pages, and the note.

**Done** saves to the server at once; **Delete** deletes the card (on the
server too). What EContact doesn't edit (the photo, related names,
social profiles, instant messaging, the iPhone's own fields) stays on the
card as it was. If the card was changed on another device in the
meantime, the server refuses the save: refresh (^R) and edit again.

Text fields take Hebrew: F10 switches to the Israeli keyboard, and a
Hebrew name or note is shown right to left. While the keyboard is on,
its badge (the letters ayin and bet) shows at the right end of the
window's toolbar and of a dialog's title. A field holds more than it
shows (a long address, a server's address): it scrolls with the cursor.
← and → move the cursor, Shift+← and Shift+→ (or Clr/Home and
Shift+Clr/Home) go to the start and the end.

## Several at once

As in EFTP's and EMail's lists, a click chooses one contact,
**Shift+click** adds another (or takes one out again), **Control+click**
chooses everyone from the one chosen to the one clicked, and **^A**
everyone the list shows (in `ECONTACT.PRG` also Contact > **Select
all**). The card says how many
are chosen. Then:

- **Delete** (the key, or the menu): all of them, after one question;
  cards in an address book you can't change stay.
- Right-click one of them for **Add to group...**, **Remove from (group)**
  while a group is shown, **Send email** (one message to them all, in
  EMail's To: line), **Copy Names and Emails** (^C does the same) and
  **Export vCards...**. A group holds the cards of its own address book:
  the others are left out, and EContact says so.

A click (or ↑, ↓) chooses one again.

## Groups

![The contact menu](context-menu.png)

- **New group**: the menu > New group (^G), or right-click an address book.
- **Add to group...**: right-click a contact; the list ticks the groups it
  is in, and choosing a ticked one takes it out. A new contact made while
  a group is shown goes into that group.
- **Remove from (group)**: right-click a contact while the group is shown.
- Right-click a group to **Send email to group** (everyone in it, in
  EMail's To: line), export it, rename it (or double-click it) or delete
  it (the people stay).

iCloud keeps a group as a card of its own listing its members; Nextcloud
and some others put the group's name in each member's categories. Both
show and work the same way here; new groups are made as group cards.

## Import and export

- **Import vCards...** (the menu, or right-click an address book): a .vcf
  file with one or many cards, from a phone, Outlook, Google or another
  Mac. Old 2.1 cards are written as 3.0, which iCloud wants.
- **Export vCards...**: the chosen card, or all the list shows (an
  address book, a group, or what a search found). Cards whose photos
  weren't downloaded yet are fetched whole for it; offline they are
  exported as they are kept, without their photos.
- **From other programs**: .vcf files handed to EContact by a desktop
  such as Thing, jinnee or Gemini (or any program, with the AV
  protocol's VA_START) are imported into the address book new contacts
  go into. `ECONTACT.PRG` takes them the same way when the desktop starts
  it with one (installed as the application for `.VCF`).

## My card

Right-click your own card > **Make this my card**. The list marks it
"me", and the window opens on it.

## Settings

- **General**: sort by last or first name, show names as "First Last" or
  "Last, First", which address book new contacts go into, and showing
  photos. The Hebrew keyboard has
  no setting: it starts off, and F10 switches it. Dialogs take the 3D look wherever the Atari draws one (TOS 4,
  MagiC, XaAES), as other programs' do.
- **Refresh**: refresh all every 15 minutes, hour or day, or only by
  hand (^R, the Refresh button); when the window opens, unless that is
  turned off; and, for the accessory, **Once at start**: 2, 5 or 15
  minutes after the Atari started. The accessory refreshes with its window closed too, in
  the background: one exchange with the server at a time, only the
  contacts that changed fetched and added to the copy on disk, and
  nothing at all while you move the mouse or type. An address book whose
  copy has to be written anew, and a new account's books, wait for a
  refresh with the window open. Opening the window stops a refresh in
  the background; what it had fetched is kept.
- **Gateway**: Direct connection and the DSP, then the Gateway's address and
  port. Direct connection needs a 68020 or better (a TT, Falcon or FireBee) and
  `TLS.OVL`, `CACERT.PEM` and `ROOTS.DAT` in EContact's folder. With the DSP on,
  a Falcon checks the servers' certificates and makes the secure connection's
  keys there, many times faster than its 68030. The Gateway serves EContact once
  `aera-gateway install dav` has run on it (see below).

The log (`ECONTACT.LOG`) is turned on and off in the Options menu:
**Write a log**.

Settings opens with Options > **Settings...** (^,), or from the menu in
the accessory. The Options menu also has **Add account...**, **Font...**,
**Work offline** (no connections at all: everything shown comes from the
copy on disk; a server's address book can't be changed until you're
online again), **Direct connection** (the same as in Settings > Gateway)
and **Write a log**, each ticked while it is on; Help has **EContact
help** (the Help key) and **Keys...**, and the EContact menu **About
EContact...**. The accessory's menu (the button at the top right) has
the same commands.

**Font...** is the family's font dialog: the font families on the left,
the chosen one's styles and sizes beside them, what kind of font it is,
and a sample. Only fonts EContact can use
are listed: the system font and the fixed-width GDOS fonts with letters,
as EContact sets text in character cells. Hebrew is drawn with the
letters where the Atari's own fonts have them.

**Fonts in the accessory.** The accessory loads GDOS fonts only as the
Atari starts: later, their memory would belong to whichever program is
in front, and be freed when it ends. With NVDI it always loads them, so
its **Font...** lists the same fixed-width fonts as `ECONTACT.PRG`'s,
and a font chosen there is used at once. With SpeedoGDOS or FontGDOS,
whose fonts would take an ST's memory for good, it loads them only when
a GDOS font is chosen: then a font chosen in the accessory's **Font...**
is used from the next start (it says so), and the list shows the
fixed-width fonts EContact has seen before (when `ECONTACT.PRG` or an
earlier start loaded them). `ECONTACT.PRG` loads fonts whenever it needs
them, as before.

## With EMail and ECal

**mail** in EContact opens a new message in EMail, to the person or the
group, when EMail is running; when it isn't, the address goes to the
clipboard, and ^V puts it on EMail's To: line. ^C copies the contact
you chose the same way, "Maya Carter <maya@example.com>", ready for a
To: line.

Under MultiTOS, MagiC or XaAES you can drag .vcf files onto EContact's
window to import them. Running as an accessory, EContact tells the
desktop about its window, so Thing and the like can drop .vcf files on
it there too.

EMail and ECal ask EContact for people (the PEOPLE message): the names
behind the addresses they show, and people chosen in EContact's window.
EContact answers from the contacts it holds, so the accessory must be
installed (or ECONTACT.PRG running); without it they show the addresses,
unless you turned on "When EContact isn't loaded, read its contacts file"
in their Settings: then they take the names, and the people you choose,
from CONTACTS.TXT, which EContact writes in its folder whenever the
contacts change (handy on a 1 MB ST, with ECONTACT.PRG run now and then).
When EMail or ECal asks you to choose, EContact's window opens with
**Cancel** and **Choose** in place of Refresh and the menu: click people
to tick them (a double click chooses at once), or choose a group on the
left, then **Choose** (Return); **Cancel** (or Undo; Esc only empties the
search field), closing the window or quitting chooses no one. In EMail 1.35 and ECal 2.8 or later:

- **EMail**: the addresses it shows carry EContact's names; ^B on a To:
  line, and its **Address book...** (^B, in the Message menu), pick people
  or a group in EContact's window, searching for the name begun on the
  line.
- **ECal**: **Add...** by an event's **People** asks for a name or an
  address, and EContact's window opens searching for it: choose people
  or a group there.
  The invitations are written as the event's attendees, with you (the
  account's Apple ID or email user name) as organizer, and iCloud sends
  them. An invitation you received shows who it is from.
- **Contacts...** in ECal's menu opens EContact's window.

See [INTEGRATION.md](INTEGRATION.md) for how the programs talk.

## ECONTACT.INF

The settings file explains itself, like ECal's and EMail's: a note
before each setting and an empty line after it, `1` for on and `0` for off. It can be edited with
any text editor while EContact isn't running (keys in any case, a note
after a value with ` ;`). A password typed in there in plain text is
encrypted with ECONTACT.KEY the next time EContact starts. EContact
writes the file anew as `ECONTACT.IN$` and only then puts it in the old
one's place, so a reset or a full disk while it writes leaves the old
settings as they were.
When ECONTACT.KEY can't be written (a locked disk, a full one, a folder in its
place), the passwords go into ECONTACT.INF as they are, and EContact says so once
each time it starts; once ECONTACT.KEY can be written, they are encrypted the
next time EContact saves its settings.

## Keys

^ means Control: ^N is Control and N together.

| Key | Does |
|-----|------|
| ↑ ↓ | the contact above, below |
| Shift+↑, Shift+↓ | a page up, down |
| Insert | the menu of the contact (or contacts) chosen, as a right-click |
| Clr/Home, Shift+Clr/Home | the first, the last |
| Return, ^E | edit the card |
| Delete | delete the card, or the cards chosen (not while the search field has the focus: a click in the list, or an arrow key, gives it back to the list) |
| Shift+click, Control+click | one more chosen, a range chosen |
| ^A | choose everyone the list shows |
| ^N | a new contact |
| ^G | a new group |
| typing | search |
| ^F | a new search |
| ^C | copy the contacts chosen: "Name <email>, ..." |
| ^V, ^X | paste into the search, cut it |
| ^C ^X ^V | in a dialog: copy, cut, paste a field |
| Shift+← → | in a text field: its start, its end |
| ^R, Shift+^R | refresh, everything again |
| Shift+^S | the groups on the left |
| ^, | Settings |
| F10 | Hebrew keyboard |
| ^U, ^Q | close the window (^U and ^Q also quit the program) |
| Esc | in a text field: empty it (the search too); in a dialog without one, or an alert: Cancel |
| Undo | in a dialog: Cancel (nothing is changed) |
| Help | this guide in the viewer `STGUIDE=` names, EHypView, ST-Guide or HypView (without one: how to get one, or the keys) |
| Double-click | edit; on an email: write to it |
| Right-click | more choices |

While the busy bee shows (a refresh, saving a card to the server), Esc or
Undo stops what EContact is waiting for from the server, at once rather
than after the minute it would wait: the alert then says "stopped".
Anything else you type meanwhile is kept for afterwards.

## When something goes wrong

- **"The server refused the user name or password"**: iCloud and
  Fastmail want an app password, not your normal one (see
  [App passwords (iCloud, Fastmail)](#app-passwords-icloud-fastmail)), and
  an app password stops working when it is revoked or, at Apple, when
  the account's password is changed. Right-click the account on the left,
  **Account settings...**, to type a new one.
- `ECONTACT.LOG` (Options > Write a log) has the conversation
  with the servers.
- **A crash**: if EContact itself goes wrong (what would be 2 to 8 bombs),
  it says so, writes what happened to `CRASH.LOG` next to `ECONTACT.PRG` and
  quits, leaving the Atari running. A crash in the system or a driver
  still gives the bombs; TOS keeps a record of them, and EContact adds it to
  `CRASH.LOG` the next time it starts (and says so if the crash was in
  EContact). Send `CRASH.LOG`, with `ECONTACT.LOG` if the log was on, to the author. Under MiNT or MagiC, which
  handle crashes themselves, there is no `CRASH.LOG`, nor in the accessory.
