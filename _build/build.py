#!/usr/bin/env python3
"""Builds the static Chello's site: shared nav + footer around each page body.
Run: python3 site/_build/build.py   (writes site/*.html)"""
import html, pathlib, re

SITE = pathlib.Path(__file__).resolve().parent.parent
ROOT = SITE.parent
SRC = SITE / "_build" / "pages"

NAV = [("index.html", "Hondenhotel"), ("speelweide.html", "Speelweide"), ("over-ons.html", "Over ons"),
       ("tarieven.html", "Tarieven"), ("contact.html", "Contact")]
TEL, TEL_HREF = "0491 43 40 44", "tel:+32491434044"
MAIL = "contact@chellos-hondenparadijs.be"

# page file, <title>, meta description, giant word, fit (word width in em, measured)
PAGES = [
    ("index.html", "Chello’s Hondenparadijs, familiaal hondenhotel in Lochristi",
     "Familiaal hondenhotel in Lochristi zonder kennels. Je hond logeert bij ons in huis, met maximaal 10 honden tegelijk.", "Chello’s", 3.46),
    ("speelweide.html", "Privé speelweide in Lochristi, Chello’s Hondenparadijs",
     "Huur onze omheinde losloopweide in Lochristi per uur, met zwemvijver en hindernissen, alleen voor jou en je hond.", "Speelweide", 5.18),
    ("over-ons.html", "Over ons, Chello’s Hondenparadijs",
     "Nathalie en Dominique runnen Chello’s Hondenparadijs in Lochristi, samen met hun Newfoundlanders Marie, Ozzy en Odette.", "Over ons", 3.76),
    ("tarieven.html", "Tarieven en vragen, Chello’s Hondenparadijs",
     "Wat een vakantieverblijf, dagopvang of wasbeurt kost bij Chello’s Hondenparadijs in Lochristi, en de vragen die we vaak krijgen.", "Tarieven", 3.79),
    ("contact.html", "Verblijf aanvragen, Chello’s Hondenparadijs",
     "Vraag een verblijf aan voor je hond bij Chello’s Hondenparadijs, Rechtstraat 39, Lochristi. Of bel Nathalie op 0491 43 40 44.", "Contact", 3.27),
    ("privacybeleid.html", "Privacybeleid, Chello’s Hondenparadijs",
     "Hoe Chello’s Hondenparadijs omgaat met je persoonsgegevens.", None, 0),
    ("algemene-voorwaarden.html", "Algemene voorwaarden, Chello’s Hondenparadijs",
     "De algemene voorwaarden van Chello’s Hondenparadijs.", None, 0),
]


def nav(current):
    cur = lambda f: ' aria-current="page"' if f == current else ""
    links = "".join(
        f'<li><a href="{f}"{cur(f)}>{t}</a></li>' for f, t in NAV)
    big = "".join(
        f'<a class="sheet__big" href="{f}"{cur(f)}>{t}</a>' for f, t in NAV)
    return f'''<a class="skip" href="#inhoud">Naar de inhoud</a>
<header class="nav">
  <div class="container nav__in">
    <a class="nav__logo" href="index.html" aria-label="Chello’s Hondenparadijs, naar de startpagina"><img src="img/chellos-logo.png" width="140" height="140" alt=""></a>
    <nav aria-label="Hoofdmenu"><ul class="nav__links">{links}</ul></nav>
    <div class="nav__end">
      <a class="nav__tel" href="{TEL_HREF}">{TEL}</a>
      <a class="btn btn--small" href="contact.html#aanvraag">Verblijf aanvragen</a>
    </div>
    <button class="nav__menu" type="button" aria-expanded="false" aria-controls="sheet">Menu</button>
  </div>
</header>
<div class="sheet" id="sheet" hidden>
  {big}
  <div class="sheet__foot"><a class="btn" href="contact.html#aanvraag">Verblijf aanvragen</a><a class="tel" href="{TEL_HREF}">{TEL}</a></div>
</div>'''


FOOT = f'''<footer class="foot field">
  <div class="container foot__cols">
    <div class="foot__col">
      <h2 class="visually-hidden">Contact</h2>
      <p class="foot__big">Rechtstraat 39<br>9080 Lochristi</p>
      <p><a href="https://goo.gl/maps/Pr9a8MrzeYPq3t336" rel="noopener">Route plannen</a></p>
    </div>
    <div class="foot__col">
      <h2>Contact</h2>
      <ul><li><a href="{TEL_HREF}">{TEL}</a></li><li><a class="mail" href="mailto:{MAIL}">{MAIL}</a></li><li><a href="contact.html#aanvraag">Verblijf aanvragen</a></li></ul>
    </div>
    <div class="foot__col">
      <h2>Volg de roedel</h2>
      <ul><li><a href="https://www.instagram.com/chellos_hondenparadijs/" rel="noopener">Instagram</a></li><li><a href="https://www.facebook.com/chelloshondenparadijs/" rel="noopener">Facebook</a></li><li><a href="speelweide.html">Privé speelweide</a></li></ul>
    </div>
  </div>
  <div class="word-wrap" aria-hidden="true"><div class="word" style="--fit: 3.46">Chello’s</div></div>
  <div class="legal"><div class="container"><span>© 2026 Chello’s Hondenparadijs, btw BE 0809.051.660</span><ul><li><a href="privacybeleid.html">Privacybeleid</a></li><li><a href="algemene-voorwaarden.html">Algemene voorwaarden</a></li><li><a href="https://unsplash.com/photos/CLhFS67ni1c" rel="noopener">Foto: Faber Leonardo</a></li></ul></div></div>
</footer>'''


def page(file, title, desc, word, fit, body):
    return f'''<!DOCTYPE html>
<html lang="nl-BE">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#261A36">
<link rel="icon" href="img/chellos-logo-cropped-favicon.png">
<link rel="preload" href="fonts/ChangaOne-normal-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/site.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body{' class="home"' if file == 'index.html' else ''}>
{nav(file)}
<main id="inhoud">
{body}
</main>
{FOOT}
<script src="js/site.js" defer></script>
</body>
</html>
'''


def hero_word(word, fit):
    return f'<div class="word-wrap" aria-hidden="true"><div class="word" style="--fit: {fit}">{word}</div></div>'


def md_legal(path):
    txt = path.read_text(encoding="utf-8")
    txt = re.sub(r"^---.*?---\s*", "", txt, flags=re.S)
    out = []
    for block in re.split(r"\n\s*\n", txt.strip()):
        block = block.strip()
        if not block:
            continue
        if block.startswith("## "):
            out.append(f"<h2>{html.escape(block[3:])}</h2>")
            continue
        if all(l.startswith("- ") for l in block.splitlines()):
            out.append("<ul>" + "".join(f"<li>{html.escape(l[2:])}</li>" for l in block.splitlines()) + "</ul>")
            continue
        for part in [p.strip() for p in block.split(" / ")]:
            if not part:
                continue
            if re.fullmatch(r"\d{1,2}\. [A-Z ,&\-]+", part):
                out.append(f"<h2>{html.escape(part.title())}</h2>")
            else:
                out.append(f"<p>{html.escape(part)}</p>")
    return "\n".join(out)


for file, title, desc, word, fit in PAGES:
    src = SRC / file
    if word and not src.exists():
        continue
    if word:
        body = src.read_text(encoding="utf-8").replace("{{WORD}}", hero_word(word, fit)).replace("{{TEL}}", TEL).replace("{{TEL_HREF}}", TEL_HREF).replace("{{MAIL}}", MAIL)
    else:
        md = ROOT / "content" / "pages" / ("05-privacybeleid.md" if "privacy" in file else "06-algemene-voorwaarden.md")
        h1 = "Privacybeleid" if "privacy" in file else "Algemene voorwaarden"
        body = f'''<section class="night page-hero">
  <div class="container page-hero__row"><h1>{h1}</h1><p class="muted">Rechtstraat 39, 9080 Lochristi</p></div>
</section>
<section class="gap"><div class="container"><article class="prose">{md_legal(md)}</article></div></section>'''
    (SITE / file).write_text(page(file, title, desc, word, fit, body), encoding="utf-8")
    print("wrote", file)
