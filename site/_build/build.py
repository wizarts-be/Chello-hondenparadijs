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
    <nav aria-label="Hoofdmenu"><ul class="nav__links">{links}<li class="nav__glide" aria-hidden="true"></li></ul></nav>
    <div class="nav__end">
      <a class="nav__tel" href="{TEL_HREF}">{TEL}</a>
      <a class="btn btn--small" href="contact.html#aanvraag">Verblijf aanvragen</a>
    </div>
    <button class="nav__menu" type="button" aria-expanded="false" aria-controls="sheet"><i aria-hidden="true"></i><span>Menu</span></button>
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


ARROW = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
ARROW_L = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>'
PAW = ('<svg class="ico ico--paw" viewBox="0 0 24 24" aria-hidden="true"><ellipse cx="5" cy="10" rx="2.3" ry="3"/>'
       '<ellipse cx="9.4" cy="5.2" rx="2.3" ry="3.1"/><ellipse cx="14.6" cy="5.2" rx="2.3" ry="3.1"/><ellipse cx="19" cy="10" rx="2.3" ry="3"/>'
       '<path d="M12 11c-3.3 0-6.5 4.2-6.5 7 0 2 1.6 3 3.3 3 1.3 0 2.1-.7 3.2-.7s1.9.7 3.2.7c1.7 0 3.3-1 3.3-3 0-2.8-3.2-7-6.5-7z"/></svg>')
PLUS = '<span class="round round--s" aria-hidden="true"><svg class="ico" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></svg></span>'


def components(h):
    """Shared component markup, added at build time so the page sources stay plain."""
    # button: a paw chip that grows over the whole button on hover and turns into an arrow
    h = re.sub(r'(<(a|button) class="btn[^"]*"[^>]*>)(.*?)(</\2>)',
               lambda m: f'{m[1]}{m[3]}<span class="btn__chip" aria-hidden="true">{PAW}{ARROW}</span>{m[4]}', h)
    # text link: an arrow, except on phone links
    h = re.sub(r'(<a class="link" href="(?!tel:)[^"]*"[^>]*>)(.*?)(</a>)', lambda m: f'{m[1]}{m[2]} {ARROW}{m[3]}', h)
    # faq: the round toggle
    return h.replace('</summary>', f' {PLUS}</summary>')


# speelweide photos, shared by the home band and the speelweide page
SW = [("sfeer-03", 600, 800, "De loopbruggen naast de vijver"), ("sfeer-07", 600, 800, "Een hond zwemt met een gele bal"),
      ("sfeer-01", 600, 800, "Honden bij de hindernissen"), ("overzicht", 1024, 768, "Vijf honden samen op de weide"),
      ("sfeer-12", 600, 600, "Een hond in de schommel vol ballen"), ("sfeer-06", 600, 800, "Twee honden aan de rand van de vijver"),
      ("sfeer-08", 600, 800, "Een border collie in het speelhuisje"), ("sfeer-05", 600, 450, "Newfoundlanders in de zwemvijver"),
      ("sfeer-04", 600, 1067, "Een bal tussen het hoge gras"), ("sfeer-11", 600, 800, "Een hond ligt op de loopbrug"),
      ("sfeer-02", 600, 450, "Twee Newfoundlanders bij het voetbaldoel"), ("sfeer-09", 600, 800, "Een golden retriever rolt in het gras"),
      ("sfeer-10", 600, 800, "Een zwarte Newfoundlander op het gras"), ("sfeer-13", 600, 800, "De weide met zijn obstakels")]
SW = [(f"img/speelweide/speelweide-{n}.webp", w, h, alt) for n, w, h, alt in SW]
LOGES = [("img/hotel/vakantieverblijf-babs.jpg", 1024, 650, "Babs ligt te rusten tussen de knuffels"),
         ("img/speelweide/speelweide-sfeer-09.webp", 600, 800, "Een golden retriever rolt in het gras"),
         ("img/hotel/dagverblijf-shadow.jpg", 1024, 650, "Shadow in de dagopvang, met Odette naast hem"),
         ("img/speelweide/speelweide-sfeer-12.webp", 600, 600, "Een hond in de schommel vol ballen"),
         ("img/hotel/honden-op-ligbed-tuin.jpg", 1100, 803, "Newfoundlanders op een ligbed in de tuin")]


def rail(imgs, label, eager=0, small=False):
    """Photo carousel: arrows, mouse drag, keyboard, progress line and counter (behaviour in site.js)."""
    lis = "".join(
        f'<li><img src="{src}" width="{w}" height="{h}" alt="{html.escape(alt)}" draggable="false"'
        + (' fetchpriority="high"' if i == 0 and eager else '') + ('' if i < eager else ' loading="lazy"') + '></li>'
        for i, (src, w, h, alt) in enumerate(imgs))
    return (f'<div class="rail{" rail--s" if small else ""}" data-rail>\n'
            f'    <ul class="rail__track" tabindex="0" aria-label="{label}">{lis}</ul>\n'
            f'    <div class="container rail__bar">\n'
            f'      <div class="rail__prog" aria-hidden="true"><i></i></div>\n'
            f'      <span class="rail__count" aria-live="polite">1 / {len(imgs)}</span>\n'
            f'      <div class="rail__btns"><button class="round" type="button" data-dir="-1" aria-label="Vorige foto’s">{ARROW_L}</button>'
            f'<button class="round" type="button" data-dir="1" aria-label="Volgende foto’s">{ARROW}</button></div>\n'
            f'    </div>\n  </div>')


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
<script src="https://wizarts-postits.netlify.app/postits.js" defer data-postit-laag data-project="chello"></script>
</head>
<body{' class="home"' if file == 'index.html' else ''}>
{components(nav(file))}
<main id="inhoud">
{components(body)}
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
        body = (body.replace("{{RAIL_SW_HOME}}", rail(SW, "Foto’s van de speelweide"))
                    .replace("{{RAIL_SW}}", rail(SW, "Foto’s van de speelweide", eager=3))
                    .replace("{{RAIL_LOGES}}", rail(LOGES, "Foto’s van logés", small=True)))
    else:
        md = ROOT / "content" / "pages" / ("05-privacybeleid.md" if "privacy" in file else "06-algemene-voorwaarden.md")
        h1 = "Privacybeleid" if "privacy" in file else "Algemene voorwaarden"
        body = f'''<section class="night page-hero">
  <div class="container page-hero__row"><h1>{h1}</h1><p class="muted">Rechtstraat 39, 9080 Lochristi</p></div>
</section>
<section class="gap"><div class="container"><article class="prose">{md_legal(md)}</article></div></section>'''
    (SITE / file).write_text(page(file, title, desc, word, fit, body), encoding="utf-8")
    print("wrote", file)
