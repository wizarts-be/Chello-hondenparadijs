"""Generates site/hero-lab.html: 20 hero variants for the homepage, to compare and pick."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
H = "Een thuis voor je hond, geen kennel."
S = "Familiaal hondenhotel en privé speelweide in Lochristi."
BTN = '<a class="btn" href="contact.html#aanvraag">Verblijf aanvragen</a>'
LINK = '<a class="lnk" href="tarieven.html">Bekijk de tarieven</a>'
TEL = '<a class="lnk" href="tel:+32491434044">0491 43 40 44</a>'
SW = "img/speelweide/speelweide-sfeer-"
PUP = "img/hero/hero-golden-puppy-desktop.jpg"
LIG = "img/hotel/honden-op-ligbed-tuin.jpg"
GRP = "img/team/team-groepsfoto.jpg"
OVZ = "img/speelweide/speelweide-overzicht.webp"
BABS = "img/hotel/vakantieverblijf-babs.jpg"
SHAD = "img/hotel/dagverblijf-shadow.jpg"
HANG = "img/hotel/hond-in-hangmat-cutout.png"
SWH = "img/hero/hero-speelweide.webp"


def img(src, alt="", cls="", style=""):
    c = f' class="{cls}"' if cls else ""
    st = f' style="{style}"' if style else ""
    return f'<img src="{src}" alt="{alt}"{c}{st}>'


def nav(theme="dark"):
    return f'''<div class="nv nv--{theme}"><img src="img/chellos-logo.png" alt="Chello's" class="nv__logo">
<span class="nv__links"><a>Hondenhotel</a><a>Speelweide</a><a>Over ons</a><a>Tarieven</a><a>Contact</a></span>
<span class="nv__cta">0491 43 40 44 <a class="btn btn--s">Verblijf aanvragen</a></span></div>'''


def copy(extra="", h=H):
    return f'<h1>{h}</h1><p class="sub">{S}</p><div class="act">{BTN}{extra or LINK}</div>'


V = []  # (title, theme, html)

# 01 full-bleed photo, word sits on the bottom edge
V.append(("Volle foto, woord op de onderrand", "dark", f'''
<div class="v01">{img(PUP, "Een golden retriever pup in het gras", "bg")}
<div class="v01__copy">{copy()}</div><div class="w w--honey v01__w">Chello’s</div></div>'''))

# 02 split: honey stack left, full-height photo right
V.append(("Honinggeel blok links, foto tot de rand rechts", "light", f'''
<div class="v02"><div class="v02__l"><div class="w w--ink">Chello’s</div><div>{copy()}</div></div>
<div class="v02__r">{img(LIG, "Newfoundlanders op een ligbed in de tuin")}</div></div>'''))

# 03 photo inside the letters
V.append(("Foto in de letters", "dark", f'''
<div class="v03"><div class="v03__w" style="background-image:url({SWH})">Chello’s</div>
<div class="v03__row"><h1>{H}</h1><div><p class="sub">{S}</p><div class="act">{BTN}{LINK}</div></div></div></div>'''))

# 04 lilac with fanned polaroids
V.append(("Lila, kop in het midden, waaier van foto’s", "lilac", f'''
<div class="v04"><h1>{H}</h1><p class="sub">{S}</p><div class="act">{BTN}{LINK}</div>
<div class="v04__fan">{img(BABS)}{img(SW+"09.webp")}{img(SW+"07.webp")}{img(SW+"10.webp")}{img(SHAD)}</div></div>'''))

# 05 marquee of photos under a big word
V.append(("Woord boven een lopende fotoband", "dark", f'''
<div class="v05"><div class="w w--honey w--fit">Chello’s</div>
<div class="v05__row"><h1>{H}</h1><div><p class="sub">{S}</p><div class="act">{BTN}{LINK}</div></div></div>
<div class="v05__mq"><div class="v05__tr">{"".join(img(SW+f"{n:02d}.webp") for n in [1,7,9,12,3,10,6,8]*2)}</div></div></div>'''))

# 06 mosaic edge to edge with honey tile
V.append(("Fotomozaïek van rand tot rand met één geel vlak", "dark", f'''
<div class="v06"><div class="v06__t">{copy()}</div>{img(PUP)}{img(SW+"07.webp")}{img(LIG)}{img(SW+"09.webp")}{img(SHAD)}</div>'''))

# 07 sentence with photo pills inline
V.append(("Zin met foto’s tussen de woorden", "light", f'''
<div class="v07"><h1 class="v07__h">Een thuis {img(SW+"09.webp")} voor je hond, {img(LIG)} geen kennel. {img(SW+"07.webp")}</h1>
<div class="v07__row"><p class="sub">{S}</p><div class="act">{BTN}{LINK}</div></div></div>'''))

# 08 photo 60%, word rotated on aubergine
V.append(("Foto links, woord kantelt rechts", "dark", f'''
<div class="v08">{img(SW+"07.webp", "", "v08__img")}<div class="v08__r"><div>{copy()}</div><div class="v08__w">Chello’s</div></div></div>'''))

# 09 honey with dog stickers
V.append(("Geel met de roedel als stickers", "honey", f'''
<div class="v09"><div class="w w--ink w--fit">Chello’s</div>
<div class="v09__st">{img("img/team/hond-marie-crop.jpg","","s1")}{img("img/team/hond-ozzy-crop.jpg","","s2")}{img("img/team/hond-odette-crop.jpg","","s3")}{img(SW+"09.webp","","s4")}</div>
<div class="v09__row"><h1>{H}</h1><div><p class="sub">{S}</p><div class="act">{BTN}{LINK}</div></div></div></div>'''))

# 10 full photo with ticket bar
V.append(("Volle foto met een balk onderaan", "dark", f'''
<div class="v10">{img(LIG, "", "bg")}<div class="v10__bar"><h1>{H}</h1><p class="sub">{S}</p><div class="act">{BTN}{TEL}</div></div></div>'''))

# 11 stacked tilted photo cards right
V.append(("Stapel foto’s, tekst links", "lilac", f'''
<div class="v11"><div class="v11__l"><div class="w w--ink">Chello’s</div>{copy()}</div>
<div class="v11__stack">{img(SHAD)}{img(SW+"10.webp")}{img(SW+"07.webp")}</div></div>'''))

# 12 the number leads
V.append(("Het getal leidt: max 10", "dark", f'''
<div class="v12"><div class="v12__n">10</div><div class="v12__c"><p class="v12__k">honden tegelijk, nooit meer.</p>{copy()}</div>{img(SW+"01.webp","","v12__img")}</div>'''))

# 13 three offset photo columns, text left
V.append(("Drie verspringende fotokolommen", "dark", f'''
<div class="v13"><div class="v13__c">{copy()}</div>
<div class="v13__cols"><div>{img(SW+"09.webp")}{img(SW+"12.webp")}{img(SW+"03.webp")}</div><div>{img(SW+"07.webp")}{img(SW+"01.webp")}{img(SW+"11.webp")}</div><div>{img(SW+"10.webp")}{img(SW+"08.webp")}{img(SW+"06.webp")}</div></div></div>'''))

# 14 three verbs, each with a photo
V.append(("Slapen, spelen, zwemmen", "light", f'''
<div class="v14"><ul class="v14__l"><li>Slapen {img(LIG)}</li><li>Spelen {img(SW+"12.webp")}</li><li>Zwemmen {img(SW+"07.webp")}</li></ul>
<div class="v14__c"><h1>{H}</h1><p class="sub">{S}</p><div class="act">{BTN}{LINK}</div></div></div>'''))

# 15 one big photo, word underneath
V.append(("Eén grote foto, woordmerk eronder", "light", f'''
<div class="v15">{img(PUP,"","v15__img")}<div class="v15__row"><div class="w w--ink w--fit">Chello’s</div></div>
<div class="v15__c"><h1>{H}</h1><div><p class="sub">{S}</p><div class="act">{BTN}{LINK}</div></div></div></div>'''))

# 16 outline word behind, photo in front
V.append(("Omlijnd woord achter de foto", "dark", f'''
<div class="v16"><div class="v16__w">Chello’s</div>{img(SW+"09.webp","","v16__img")}
<div class="v16__c">{copy()}</div></div>'''))

# 17 top half photo, bottom half honey
V.append(("Boven foto, onder geel", "honey", f'''
<div class="v17">{img(SWH,"","v17__img")}<div class="v17__b"><div class="w w--ink w--fit">Chello’s</div>
<div class="v17__row"><h1>{H}</h1><div><p class="sub">{S}</p><div class="act">{BTN}{LINK}</div></div></div></div></div>'''))

# 18 group photo full, lilac box bottom left
V.append(("Groepsfoto vol, lila vlak linksonder", "dark", f'''
<div class="v18">{img(GRP,"","bg",style="object-position:40% 75%")}<div class="v18__box">{copy()}</div></div>'''))

# 19 hero with a booking start
V.append(("Hero met een start van de aanvraag", "lilac", f'''
<div class="v19"><div class="v19__l"><div class="w w--ink">Chello’s</div><h1>{H}</h1><p class="sub">{S}</p></div>
<form class="v19__f" action="contact.html#aanvraag"><p class="v19__t">Wanneer ben je weg?</p>
<label>Check-in<input type="date"></label><label>Check-out<input type="date"></label>
<button class="btn" type="submit">Verder naar je aanvraag</button><p class="v19__s">Of bel Nathalie: 0491 43 40 44</p></form>
{img(SW+"09.webp","","v19__img")}</div>'''))

# 20 photo band running through the letters
V.append(("Fotoband dwars door het woord", "dark", f'''
<div class="v20"><div class="v20__band">{"".join(img(SW+f"{n:02d}.webp") for n in [9,7,1,10,12,3])}</div>
<div class="w w--honey w--fit v20__w">Chello’s</div>
<div class="v20__row"><h1>{H}</h1><div><p class="sub">{S}</p><div class="act">{BTN}{LINK}</div></div></div></div>'''))

CSS = r'''
@import url("css/../fonts/fonts.css");
@import url("css/tokens.css");
*,*::before,*::after{box-sizing:border-box}
html,body{margin:0;overflow-x:clip}
body{font-family:var(--font-body);color:var(--color-ink);background:var(--color-paper);-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%}
h1{font-family:var(--font-display);font-weight:400;margin:0;line-height:1;font-size:var(--text-display);max-width:13ch;overflow-wrap:break-word}
p{margin:0}
a{color:inherit}
.btn{display:inline-flex;align-items:center;height:52px;padding:0 26px;border-radius:999px;background:var(--color-field);color:var(--color-ink);font-weight:700;text-decoration:none;white-space:nowrap}
.btn--s{height:44px;padding:0 18px;font-size:.875rem}
.lnk{font-weight:700;text-decoration:underline;text-decoration-color:var(--color-accent);text-underline-offset:.25em;text-decoration-thickness:2px}
.sub{font-size:var(--text-lg);max-width:30ch;line-height:1.45}
.act{display:flex;flex-wrap:wrap;align-items:center;gap:24px;margin-top:28px}
.btn:focus-visible,.lnk:focus-visible,button:focus-visible,input:focus-visible{outline:3px solid var(--color-focus);outline-offset:3px}
.w{font-family:var(--font-display);line-height:.8;white-space:nowrap;letter-spacing:-.01em}
.w--honey{color:var(--color-field)} .w--ink{color:var(--color-ink)}
.w--fit{font-size:28.6vw;margin-left:-.035em}
.lab{position:relative;z-index:50;display:flex;justify-content:space-between;align-items:center;padding:10px 20px;background:var(--color-accent);color:var(--color-ink);font-weight:700}
.lab b{font-family:var(--font-display);font-weight:400;font-size:1.5rem;margin-right:12px}
.hero{position:relative;height:max(760px,100svh);display:flex;flex-direction:column;overflow:clip}
.hero>div:last-child{flex:1;min-height:0}
.t-dark{background:var(--color-night);color:var(--color-night-ink)}
.t-dark .sub{color:var(--color-night-muted)}
.t-light{background:var(--color-paper)} .t-lilac{background:var(--color-paper-2)} .t-honey{background:var(--color-field)}
.t-honey .btn{background:var(--color-ink);color:var(--color-field)}
.nv{height:76px;flex:none;display:flex;align-items:center;justify-content:space-between;padding:0 var(--gutter);position:relative;z-index:20;font-size:.95rem}
.nv__logo{height:48px;width:auto}
.nv__links{display:flex;gap:32px}
.nv__cta{display:flex;align-items:center;gap:20px}
.t-dark .nv{color:var(--color-night-ink)}
@media (max-width:60rem){.nv__links{display:none}}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}

/* 01 */
.v01{position:relative;display:flex;flex-direction:column;justify-content:flex-end}
.v01::before{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(to top,oklch(24.7% .054 302.4/.85),oklch(24.7% .054 302.4/0) 60%)}
.v01__copy{position:relative;z-index:2;padding:0 var(--gutter) 24px}
.v01__copy .sub{color:var(--color-night-ink)}
.v01__w{position:relative;z-index:2;font-size:28.6vw;margin:0 0 -.17em -.035em}
.t-dark:has(.v01) .nv{position:absolute;inset:0 0 auto}
/* 02 */
.v02{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
.v02__l{background:var(--color-field);display:flex;flex-direction:column;justify-content:space-between;padding:var(--gutter);padding-top:40px}
.v02__l .w{font-size:14.2vw;margin-left:-.04em}
.v02__r img{width:100%;height:100%;object-fit:cover}
.t-light:has(.v02) .nv{background:var(--color-field)}
/* 03 */
.v03{display:flex;flex-direction:column;justify-content:center;gap:40px}
.v03__w{font-family:var(--font-display);font-size:28.6vw;line-height:.82;margin-left:-.035em;white-space:nowrap;background-size:cover;background-position:center 60%;-webkit-background-clip:text;background-clip:text;color:transparent}
.v03__row{display:grid;grid-template-columns:7fr 5fr;gap:40px;align-items:end;padding:0 var(--gutter)}
/* 04 */
.v04{display:flex;flex-direction:column;align-items:center;text-align:center;padding-top:56px}
.v04 h1{max-width:16ch;font-size:clamp(3rem,6vw,6.5rem)}
.v04 .sub{margin-top:16px}
.v04__fan{margin-top:auto;display:flex;justify-content:center;width:100%;transform:translateY(18%)}
.v04__fan img{width:clamp(160px,20vw,300px);aspect-ratio:3/4;object-fit:cover;border-radius:16px;border:6px solid var(--color-paper);margin-inline:-2.2vw;box-shadow:0 18px 40px oklch(24.7% .054 302.4/.18)}
.v04__fan img:nth-child(1){transform:rotate(-12deg) translateY(30px)}
.v04__fan img:nth-child(2){transform:rotate(-6deg)}
.v04__fan img:nth-child(3){transform:translateY(-20px);z-index:2}
.v04__fan img:nth-child(4){transform:rotate(6deg)}
.v04__fan img:nth-child(5){transform:rotate(12deg) translateY(30px)}
/* 05 */
.v05{display:flex;flex-direction:column;justify-content:space-between;padding-top:24px}
.v05__row{display:grid;grid-template-columns:7fr 5fr;gap:40px;align-items:end;padding:0 var(--gutter)}
.v05__mq{overflow:hidden;margin-top:32px}
.v05__tr{display:flex;gap:8px;width:max-content;animation:mq 60s linear infinite}
.v05__tr img{height:200px;width:auto;aspect-ratio:3/4;object-fit:cover;border-radius:12px}
@keyframes mq{to{transform:translateX(-50%)}}
@media (prefers-reduced-motion:reduce){.v05__tr{animation:none}}
/* 06 */
.v06{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:repeat(2,minmax(0,1fr));gap:6px}
.v06 img{width:100%;height:100%;object-fit:cover}
.v06__t{background:var(--color-field);color:var(--color-ink);padding:var(--gutter);display:flex;flex-direction:column;justify-content:flex-end}
.v06__t h1{font-size:clamp(2rem,3.4vw,3.6rem)}
.v06__t .sub{color:var(--color-ink)}
.t-dark .v06__t .btn{background:var(--color-ink);color:var(--color-field)}
/* 07 */
.v07{display:flex;flex-direction:column;justify-content:center;padding:0 var(--gutter);gap:48px}
.v07__h{font-size:clamp(3.5rem,8.6vw,10rem);max-width:none;line-height:1.02}
.v07__h img{display:inline-block;height:.78em;width:1.5em;object-fit:cover;border-radius:999px;vertical-align:-.06em}
.v07__row{display:flex;justify-content:space-between;align-items:end;gap:40px;flex-wrap:wrap}
.v07 .act{margin:0}
/* 08 */
.v08{display:grid;grid-template-columns:minmax(0,6fr) minmax(0,5fr);grid-template-rows:minmax(0,1fr)}
.v08__r>div:first-child{min-width:0}
.v08__img{width:100%;height:100%;object-fit:cover}
.v08__r h1{font-size:clamp(2.25rem,3.6vw,4rem)}
.v08__r{display:flex;justify-content:space-between;padding:var(--gutter);gap:24px;align-items:flex-end;overflow:hidden}
.v08__w{font-family:var(--font-display);color:var(--color-field);font-size:min(17vh,12vw);writing-mode:vertical-rl;line-height:.8;align-self:stretch;text-align:right}
/* 09 */
.v09{position:relative;display:flex;flex-direction:column;justify-content:space-between;padding-top:24px}
.v09__st img{position:absolute;width:clamp(120px,13vw,210px);aspect-ratio:1;object-fit:cover;border-radius:50%;border:6px solid var(--color-paper);z-index:3}
.v09__st .s1{top:6%;left:24%;transform:rotate(-8deg)}
.v09__st .s2{top:14%;right:8%;transform:rotate(7deg)}
.v09__st .s3{top:38%;left:46%;transform:rotate(-4deg)}
.v09__st .s4{top:44%;right:30%;transform:rotate(10deg)}
.v09__row{display:grid;grid-template-columns:7fr 5fr;gap:40px;align-items:end;padding:0 var(--gutter) var(--gutter)}
.v09 .sub{color:var(--color-ink)}
/* 10 */
.v10{position:relative}
.v10__bar{position:absolute;left:0;right:0;bottom:0;background:var(--color-night);display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:48px;align-items:center;padding:32px var(--gutter);border-top:6px solid var(--color-field)}
.v10__bar h1{font-size:clamp(2rem,3.4vw,3.5rem);max-width:none}
.v10__bar .act{margin:0}
/* 11 */
.v11{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);align-items:center;padding:0 var(--gutter)}
.v11__l .w{font-size:12vw;margin:0 0 32px -.04em}
.v11__stack{position:relative;height:80%}
.v11__stack img{position:absolute;width:56%;aspect-ratio:3/4;object-fit:cover;border-radius:20px;border:6px solid var(--color-paper);box-shadow:0 18px 40px oklch(24.7% .054 302.4/.18)}
.v11__stack img:nth-child(1){left:2%;top:12%;transform:rotate(-8deg)}
.v11__stack img:nth-child(2){left:40%;top:0;transform:rotate(6deg)}
.v11__stack img:nth-child(3){left:20%;top:22%;transform:rotate(-1deg)}
/* 12 */
.v12{display:grid;grid-template-columns:auto minmax(0,1.1fr) minmax(0,.8fr);align-items:end;gap:40px;padding-left:var(--gutter)}
.v12__n{font-family:var(--font-display);color:var(--color-field);font-size:min(56vh,30vw);line-height:.75;margin-bottom:-.06em}
.v12__c{padding-bottom:var(--gutter)}
.v12__c h1{font-size:clamp(2.25rem,3.6vw,4rem)}
.v12__k{font-family:var(--font-display);color:var(--color-field);font-size:var(--text-2xl);margin-bottom:28px}
.v12__img{width:100%;height:100%;object-fit:cover}
/* 13 */
.v13{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:48px;padding-left:var(--gutter);align-items:center}
.v13__cols{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;height:100%;overflow:hidden}
.v13__cols div{display:flex;flex-direction:column;gap:8px}
.v13__cols div:nth-child(1){transform:translateY(-12%)}
.v13__cols div:nth-child(2){transform:translateY(-22%)}
.v13__cols div:nth-child(3){transform:translateY(-4%)}
.v13__cols img{width:100%;aspect-ratio:3/4.2;object-fit:cover;border-radius:12px}
/* 14 */
.v14{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:48px;align-items:center;padding:0 var(--gutter)}
.v14__l{list-style:none;margin:0;padding:0;font-family:var(--font-display);font-size:clamp(3.5rem,8vw,9rem);line-height:.95}
.v14__l li{display:flex;align-items:center;gap:.2em;border-bottom:3px solid var(--color-ink)}
.v14__l img{height:.7em;width:1.3em;object-fit:cover;border-radius:999px}
.v14__l li:nth-child(2){color:var(--color-accent)}
/* 15 */
.v15{display:grid;grid-template-rows:minmax(0,1fr) auto auto}
.v15__img{width:100%;height:100%;object-fit:cover;object-position:50% 40%}
.v15__row{margin-top:-14vw;position:relative}
.v15__c{display:grid;grid-template-columns:7fr 5fr;gap:40px;align-items:end;padding:24px var(--gutter) 32px}
.v15__c h1{font-size:var(--text-display-s);max-width:none}
/* 16 */
.v16{position:relative;display:flex;align-items:center}
.v16__w{position:absolute;left:-.035em;top:50%;transform:translateY(-55%);font-family:var(--font-display);font-size:28.6vw;line-height:.8;color:transparent;-webkit-text-stroke:3px var(--color-field);white-space:nowrap}
.v16__img{position:absolute;right:8vw;top:6%;height:82%;width:auto;aspect-ratio:3/4;object-fit:cover;border-radius:24px;z-index:2}
.v16__c{position:relative;z-index:3;padding:0 var(--gutter);margin-top:auto;padding-bottom:var(--gutter)}
.v16__c h1{text-shadow:0 2px 24px oklch(24.7% .054 302.4/.8)}
/* 17 */
.v17{display:grid;grid-template-rows:minmax(0,1fr) auto}
.v17__img{width:100%;height:100%;object-fit:cover;object-position:50% 55%}
.v17__b .w{margin-top:-.42em;position:relative}
.v17__row{display:grid;grid-template-columns:7fr 5fr;gap:40px;align-items:end;padding:12px var(--gutter) 28px}
.v17 h1{font-size:var(--text-display-s);max-width:none}
.v17 .sub{color:var(--color-ink)}
/* 18 */
.v18{position:relative}
.v18__box{position:absolute;left:0;bottom:0;background:var(--color-paper-2);color:var(--color-ink);padding:48px var(--gutter);width:min(640px,100%);border-top-right-radius:32px}
.v18__box .sub{color:var(--color-ink)}
.t-dark:has(.v18) .nv{position:absolute;inset:0 0 auto;background:linear-gradient(oklch(24.7% .054 302.4/.7),transparent)}
/* 19 */
.v19{display:grid;grid-template-columns:minmax(0,6fr) minmax(0,4fr) minmax(0,3fr);gap:40px;align-items:end;padding-left:var(--gutter)}
.v19__l{padding-bottom:var(--gutter)}
.v19__l .w{font-size:9vw;margin:0 0 28px -.04em}
.v19__f{background:var(--color-paper);border-radius:24px;padding:28px;display:grid;gap:14px;margin-bottom:var(--gutter);box-shadow:0 18px 40px oklch(24.7% .054 302.4/.12)}
.v19__t{font-family:var(--font-display);font-size:var(--text-2xl)}
.v19__f label{display:grid;gap:6px;font-weight:700;font-size:.9rem}
.v19__f input{height:52px;border:2px solid var(--color-rule);border-radius:14px;padding:0 14px;font:inherit;background:var(--color-paper)}
.v19__f .btn{border:0;font:inherit;font-weight:700;cursor:pointer;background:var(--color-ink);color:var(--color-field);justify-content:center}
.v19__s{color:var(--color-muted);font-size:.9rem}
.v19__img{width:100%;height:100%;object-fit:cover}
/* 20 */
.v20{position:relative;display:flex;flex-direction:column;justify-content:space-between;padding-top:24px}
.v20__band{position:absolute;left:0;right:0;top:20%;height:30%;display:flex;gap:6px}
.v20__band img{flex:1;min-width:0;height:100%;object-fit:cover}
.v20__w{position:relative;mix-blend-mode:normal;-webkit-text-stroke:0;margin-top:2%}
.v20__row{display:grid;grid-template-columns:7fr 5fr;gap:40px;align-items:end;padding:0 var(--gutter) var(--gutter);position:relative}

@media (max-width:60rem){
 .v02,.v08,.v11,.v12,.v13,.v14,.v19{grid-template-columns:minmax(0,1fr)}
 .v03__row,.v05__row,.v09__row,.v15__c,.v17__row,.v20__row{grid-template-columns:minmax(0,1fr);gap:16px}
 .v06{grid-template-columns:repeat(2,minmax(0,1fr))} .v06 img:nth-child(n+4){display:none}
 .v10__bar{grid-template-columns:minmax(0,1fr);gap:12px}
}
'''

def main():
    toc = "".join(f'<a href="#h{i+1:02d}">{i+1:02d}</a>' for i in range(len(V)))
    parts = []
    for i, (title, theme, html) in enumerate(V):
        n = f"{i+1:02d}"
        parts.append(f'<div class="lab" id="h{n}"><span><b>{n}</b>{title}</span><span class="toc">{toc}</span></div>'
                     f'<section class="hero t-{theme}">{nav(theme)}{html}</section>')
    doc = f'''<!DOCTYPE html><html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Hero-lab, Chello's Hondenparadijs</title><style>{CSS}
.toc{{display:flex;gap:6px;font-size:.8rem;flex-wrap:wrap;justify-content:flex-end}}.toc a{{text-decoration:none;padding:2px 5px;border-radius:6px}}.toc a:hover{{background:var(--color-paper)}}
@media (max-width:60rem){{.toc{{display:none}}}}</style></head><body>{"".join(parts)}</body></html>'''
    (ROOT / "hero-lab.html").write_text(doc, encoding="utf-8")
    print("wrote hero-lab.html with", len(V), "heroes")

main()
