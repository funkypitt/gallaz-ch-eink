# gallaz.ch/apps

The page of the apps written with Claude Code, for Android, the desktop and the browser. Six
languages, the same as the Reader's apps, and no build step: `index.html` (English, the
default), `fr.html`, `de.html`, `es.html`, `pt.html`, `ru.html`, then `en.html` (a redirect kept
for old links), `style.css`, `img/`, `manual/`. The six pages have the same lines in the same
order, so a change to a card is made at the same line of each; the manual exists in English and
French only, and the other four pages link to the English one.

`lang.js` sends a visitor of the home page to the page in their browser's language when there
is one (first match in `navigator.languages`). A click on a language link is remembered and wins
over the browser's language; the other five pages never redirect.

The public address is `gallaz.ch/apps`, a 301 to this repository's GitHub Pages site
(https://funkypitt.github.io/gallaz-ch-eink/). `gallaz.ch/eink`, the address until October 2026,
redirects to the same place and keeps the old links alive (the app READMEs and the F-Droid
metadata still point at it). `redirect-gallaz.ch/` holds the two redirections (`eink/` and
`apps/`), dropped once by FTP on gallaz.ch; nothing else ever goes through FTP.

The look (since 2026-12-17): the official Google Play and App Store badges at the top, leading to
the developer pages of the two stores; then grids of big app icons, each with a name, one sentence,
the store buttons (black), and the APK, desktop and source links in small below. No screenshots on the cards: the
stores have them. Installation instructions are folded (`details.install`). One typeface,
Atkinson Hyperlegible (Google Fonts); light and dark themes. The four screens at the
top (`img/hero/`, 440×880) show four different, colourful apps, each leading to its card; the French page has
its own where the app is translated. On a phone, the icon sits beside the
words. The markup of a card's links is plain (`a.btn` in `div.links`); `style.css` decides from the
address which ones are buttons. `tools/simplify.py` (and `tools/restyle.py` before it) are the one-off
scripts that produced the markup, kept for the record.

A new card needs its icon in `img/icons/<package>.png` (256 px square, no rounded corners) and a
`data-pkg="<package>"` on its `<article class="app">`.

## What's listed, in this order

Everything public and of use beyond the author's circle, in the six languages, each project linked
to its GitHub repository and to wherever else it is distributed (the F-Droid repository, GitHub
releases, the apt repository, PyPI).

1. **Apps on Google Play and the App Store** (`#also`): every app outside the Reader's family that is on
   Google Play (Le dictionnaire Littré, Funky's 2P Games, Devine-moi, Swiss Bikers and Pedestrians
   Map, Timer for 9Barista, Retreat Timer, Retreat Player, 4 Minutes Breathing, Javana) or about
   to be (Clavier Plume). Javana is the one app here whose source is not published: its card says
   so, has no source link, and its version is edited by hand (it is in neither the F-Droid
   repository nor a GitHub release). An app announced for Play carries
   `<span class="btn soon" data-play="package">Soon on Google Play</span>` in place of the Play
   link; `tools/update_versions.py` turns it into the link the day the public Play page answers.
   An app that reaches Play moves here. The old `#meditation` anchor sits before Retreat Timer.
2. **The Reader's family** (`#readers`): only the Reader's apps that are on Google Play or have a
   desktop version (Launcher, Calendar, Tasks, Notes, Books, Podcasts, Scanner, Recorder, Phone, Mindful Tool,
   Video Editor, Night Filter). The other Reader's apps have their cards in section 4. (The cards no longer carry
   Obtainium links since 2026-11-20: `tool/make_catalog.py` of Reader's Installer, which read them
   here, needs another source before it is run again.)
3. **For older people** (`#seniors`): Tchitchi, Tchitchi Phone.
4. **More Android apps** (`#android`): the apps that are not on Google Play: Retreat Walk, the other
   Reader's apps (Bookshop, Audio Player, Food Log, Detox, Files, Attention,
   Motivation), then Giant Reminders, MP4 Remixer, MP4 to MP3, Tank Wars Mobile.
5. **Getting the apps** (`#get`): the two stores (`#play`), the F-Droid repository (`#fdroid`), the APK
   file as a last resort (`#apk`). `tools/update_versions.py` adds a Google Play or App Store button to
   a card once the app's store page exists.
6. **On the desktop** (`#desktop`): Reader's Night Filter for the desktop and the browser, the apt
   repository, the first opening on Windows and macOS.
7. **Tools for the computer** (`#tools`): the traduction toolkit, Quai, epub2md.
8. **Browser extensions** (`#extensions`): PageTurn, Social Media Blocker.
9. **E-ink on the ThinkBook Plus** (`#thinkbook`): Tinta4PlusU, eInk Reader.
10. **More on GitHub** (`#more`): one line each for the smaller public projects.

E-ink is no longer the frame of the page; it is mentioned on the cards where it matters (Books,
PageTurn, the ThinkBook tools). An app added to the installer's list gets its card in
section 1 or 2, in the six languages; any other public project gets a card in the section of its
platform, or a line in section 10.

Reader's Feeds and ePub Magazine Reader are no longer updated: their cards were removed on
2026-12-10. Both were taken out of the F-Droid repository the same day; their last versions stay in the
GitHub releases.

## Versions

`tools/update_versions.py` reads the F-Droid repository (`index-v1.json`) and the GitHub releases
and rewrites the version numbers and APK links of the `<article class="app">` blocks (the package
in `data-pkg` is the key; a `releases/latest` link gives the desktop or release-only version; the desktop version is found by its word, `Desktop`,
`Ordinateur`, `Escritorio`, `Computador` or `Компьютер`, which must stay as it is). The
`update-versions.yml` workflow runs it every day, by hand (`gh workflow run update-versions.yml`)
or on `repository_dispatch` (`app-updated`); it commits on `main`, which redeploys GitHub Pages.
