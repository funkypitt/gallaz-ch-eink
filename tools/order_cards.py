#!/usr/bin/env python3
"""Order the cards inside each section: on Google Play with a desktop version,
then on Google Play, then the rest. The earlier order is kept within each group.
Exception: the cards named in FIRST always open their section.
The order is decided on index.html and applied to the six pages."""
import re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ["index.html", "fr.html", "de.html", "es.html", "pt.html", "ru.html"]
SECTION = re.compile(r'(<section class="platform" id="([\w-]+)">)(.*?)(?=\n<!-- =|\Z)', re.S)
FIRST = {"readers-launcher"}
CARD = re.compile(r'  <article class="app" id="([\w-]+)">.*?</article>', re.S)


def rank(card):
    if re.match(r'  <article class="app" id="([\w-]+)"', card).group(1) in FIRST:
        return -1
    play = "play.google.com/store" in card
    desktop = "Desktop v" in card
    return 0 if play and desktop else 1 if play else 2


def orders():
    text = (ROOT / "index.html").read_text()
    out = {}
    for m in SECTION.finditer(text):
        cards = [(c.group(1), c.group(0)) for c in CARD.finditer(m.group(3))]
        if cards:
            out[m.group(2)] = [i for i, _ in sorted(cards, key=lambda c: rank(c[1]))]
    return out


def apply(page, order):
    path = ROOT / page
    text = path.read_text()

    def section(m):
        ids = order.get(m.group(2))
        if not ids:
            return m.group(0)
        cards = {c.group(1): c.group(0) for c in CARD.finditer(m.group(3))}
        assert sorted(cards) == sorted(ids), (page, m.group(2))
        it = iter(ids)
        return m.group(1) + CARD.sub(lambda c: cards[next(it)], m.group(3))

    new = SECTION.sub(section, text)
    if new != text:
        path.write_text(new)
        print(page, "reordered")


if __name__ == "__main__":
    o = orders()
    for p in PAGES:
        apply(p, o)
