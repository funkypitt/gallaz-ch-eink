#!/usr/bin/env python3
"""Met à jour les numéros de version et les liens APK des six pages (index.html = anglais, fr, de, es, pt, ru).

Sources de vérité :
  - le dépôt F-Droid personnel (https://funkypitt.github.io/fdroid-repo/repo/index-v1.json) pour les
    applications Android, identifiées par le data-pkg="paquet" de leur bloc ;
  - la dernière release GitHub pour les applications distribuées par release (Clavier Plume, versions Linux).
  - la boutique Google Play : une application dont la fiche publique existe reçoit un bouton
    « Google Play » en tête de ses liens (ajouté une fois, jamais retiré par ce script).
    Une fiche peut annoncer la boutique avant d'y être : <span class="btn soon" data-play="paquet">Bientôt
    sur Google Play</span>. Le jour où la fiche publique de ce paquet répond, l'annonce devient le bouton.
  - l'App Store : une application de la table APPLE reçoit de même un bouton « App Store » le jour où sa
    fiche publique existe (mettre la table à jour pour une nouvelle application iPhone). Celles qui ne sont
    ni sur F-Droid ni en release GitHub (Javana, Les méditations) prennent aussi leur version de là.
  - RENAME_ON_PLAY : une application qui change de nom en arrivant sur Google Play (Tchitchi → Technophobe's Launcher).
Ne touche qu'aux versions, aux noms de fichiers APK, à ces boutons et à ces noms ; le texte reste tel quel.
"""
import difflib, json, os, re, sys, urllib.request

FDROID_INDEX = "https://funkypitt.github.io/fdroid-repo/repo/index-v1.json"
PAGES = ["index.html", "fr.html", "de.html", "es.html", "pt.html", "ru.html"]
BLOCK = re.compile(r'<article class="app"[^>]*>.*?</article>', re.S)   # [^>]* : les articles portent une ancre id=… depuis le 2026-09-21
META = re.compile(r'<p class="meta">(.*?)</p>', re.S)
PKG = re.compile(r'<article class="app"[^>]* data-pkg="([\w.]+)"')
RELEASE_LINK = re.compile(r'github\.com/funkypitt/([\w-]+)/releases/latest')
APK_HREF = re.compile(r'(fdroid-repo/repo/)[^"]+\.apk')
DESKTOP_VERSION = re.compile(r'\b(Ordinateur|Desktop|Linux|Escritorio|Computador|Компьютер) v[\w.]+')


def fetch(url, headers=None):
    req = urllib.request.Request(url, headers=headers or {})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8")


def latest_release(repo, cache={}):
    if repo not in cache:
        headers = {"Accept": "application/vnd.github+json"}
        if os.environ.get("GITHUB_TOKEN"):
            headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
        try:
            tag = json.loads(fetch(f"https://api.github.com/repos/funkypitt/{repo}/releases/latest", headers))["tag_name"]
            cache[repo] = tag.lstrip("v")
        except Exception as e:  # pas de release : on laisse la page telle quelle
            print(f"  (pas de release GitHub pour {repo} : {e})", file=sys.stderr)
            cache[repo] = None
    return cache[repo]


PLAY = "https://play.google.com/store/apps/details?id="
LINKS = re.compile(r'(<div class="links">\n)(\s*)')
SOON = re.compile(r'<span class="btn soon" data-play="([\w.]+)">[^<]*</span>')


def on_play(pkg, cache={}):
    """La fiche publique de la boutique existe-t-elle ? (200 : oui ; 404 ou panne : non, on réessaiera demain)"""
    if pkg not in cache:
        try:
            req = urllib.request.Request(PLAY + pkg + "&hl=en", headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                cache[pkg] = r.status == 200
        except Exception:
            cache[pkg] = False
    return cache[pkg]


# L'adresse sans pays mène à la boutique américaine quand on l'ouvre sur un ordinateur : une application absente
# des États-Unis (Javana, Devine-moi) y répond 404, d'où l'adresse suisse pour elle.
APP_STORE = "https://apps.apple.com/app/id"
NOT_IN_US = {"ch.gallaz.javana": "https://apps.apple.com/ch/app/id", "com.freedomfighter.devinemoi": "https://apps.apple.com/ch/app/id"}
APPLE = {                                      # data-pkg de la fiche → identifiant App Store
    "enpleineconscience.lesmeditations": "1059249936",
    "ch.littre.littre_app": "6836676723",
    "com.local2p.games": "6832586736",
    "com.freedomfighter.devinemoi": "6836700041",
    "ch.gallaz.javana": "6845996227",
    "com.freedomfighter.baristatimer": "6836684242",
    "com.freedomfighter.boxbreathing": "6832586594",
    "com.freedomfighter.readerspoems": "6851756713",
}
PLAY_BTN = re.compile(r'( *)<a class="btn" href="https://play\.google\.com/[^"]+">Google Play</a>\n')


def apple_version(pkg, cache={}):
    """Version publiée sur l'App Store suisse, ou None (pas publiée, ou panne : on réessaiera demain)."""
    if pkg not in cache:
        try:
            res = json.loads(fetch(f"https://itunes.apple.com/lookup?id={APPLE[pkg]}&country=ch"))["results"]
            cache[pkg] = res[0]["version"] if res else None
        except Exception as e:
            print(f"  (App Store injoignable pour {pkg} : {e})", file=sys.stderr)
            cache[pkg] = None
    return cache[pkg]


# Nom pris sur la page le jour où la fiche Google Play devient publique (demande de Pierre, 2026-12-17) :
# paquet → (nom actuel dans le texte, nouveau nom). L'application « Tchitchi Phone » et les noms de fichiers restent.
RENAME_ON_PLAY = {
    "com.freedomfighter.tchitchi": (re.compile(r"Tchitchi(?![\w-]| Phone)"), "Technophobe's Launcher"),
}


def rename_on_play(text):
    for pkg, (old, new) in RENAME_ON_PLAY.items():
        if old.search(text) and on_play(pkg):
            text = old.sub(new, text)
    return text


def display(version_name):
    return version_name.split("-")[0]          # « 0.2.24-magazine » s'affiche « 0.2.24 »


def update_block(block, fdroid):
    m = META.search(block)
    if not m:
        return block
    meta = m.group(1)
    new_meta, new_block = meta, block
    pkg = PKG.search(block)
    if pkg and pkg.group(1) in fdroid:
        ver, apk = fdroid[pkg.group(1)]
        shown = display(ver)
        if "Android v" in new_meta:
            new_meta = re.sub(r"Android v[\w.]+", f"Android v{shown}", new_meta, count=1)
        else:
            new_meta = re.sub(r"\bv\d[\w.]*", f"v{shown}", new_meta, count=1)
        new_block = APK_HREF.sub(lambda mm: mm.group(1) + apk, new_block)
    soon = SOON.search(new_block)
    if soon and on_play(soon.group(1)):
        new_block = new_block.replace(soon.group(0), f'<a class="btn" href="{PLAY}{soon.group(1)}">Google Play</a>', 1)
    if pkg and PLAY + pkg.group(1) not in new_block and on_play(pkg.group(1)):
        new_block = LINKS.sub(lambda mm: f'{mm.group(1)}{mm.group(2)}<a class="btn" href="{PLAY}{pkg.group(1)}">Google Play</a>\n{mm.group(2)}', new_block, count=1)
    if pkg and pkg.group(1) in APPLE and apple_version(pkg.group(1)):
        url = NOT_IN_US.get(pkg.group(1), APP_STORE) + APPLE[pkg.group(1)]
        if url not in new_block:
            new_block = PLAY_BTN.sub(lambda mm: f'{mm.group(0)}{mm.group(1)}<a class="btn" href="{url}">App Store</a>\n', new_block, count=1)
        if pkg.group(1) not in fdroid and not RELEASE_LINK.search(block):
            new_meta = re.sub(r"\bv\d[\w.]*", f"v{apple_version(pkg.group(1))}", new_meta, count=1)
    for repo in RELEASE_LINK.findall(block):
        tag = latest_release(repo)
        if not tag:
            continue
        desktop = DESKTOP_VERSION.search(new_meta)          # « Ordinateur v1.2.0 » (fr), « Desktop v1.2.0 » (en, de), « Escritorio v… » (es), « Computador v… » (pt), « Компьютер v… » (ru)
        if desktop:
            new_meta = new_meta.replace(desktop.group(0), f"{desktop.group(1)} v{tag}", 1)
        elif not (pkg and pkg.group(1) in fdroid):        # application distribuée par release seule (Clavier Plume)
            new_meta = re.sub(r"\bv\d[\w.]*", f"v{tag}", new_meta, count=1)
    if new_meta != meta:
        new_block = new_block.replace(f'<p class="meta">{meta}</p>', f'<p class="meta">{new_meta}</p>', 1)
    return new_block


def main():
    index = json.loads(fetch(FDROID_INDEX))
    fdroid = {pkg: (v[0]["versionName"], v[0]["apkName"]) for pkg, v in index["packages"].items() if v}
    changed = False
    for page in PAGES:
        text = open(page, encoding="utf-8").read()
        new = rename_on_play(BLOCK.sub(lambda m: update_block(m.group(0), fdroid), text))
        if new != text:
            open(page, "w", encoding="utf-8").write(new)
            changed = True
            for line in difflib.unified_diff(text.splitlines(), new.splitlines(), lineterm="", n=0):
                if line[:1] in "+-" and line[:3] not in ("+++", "---"):
                    print(f"{page}: {line[0]} {line[1:].strip()}")
    print("modifié" if changed else "rien à changer")


if __name__ == "__main__":
    main()
