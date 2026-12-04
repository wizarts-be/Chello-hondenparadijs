# Chello's Hondenparadijs: scrape & brand base

Everything from https://chellos-hondenparadijs.be (scraped 2026-12-04), ready for the new site.

```
brand/
  index.html            ← brand page: logo, colours, type, motifs, photography, tone (open in a browser)
  tokens.css            ← colour + font variables
  tokens.json           ← same, as data
  fonts/                ← Changa One + Work Sans, self-hosted woff2 + fonts.css
content/
  site-info.md          ← business facts, contact, socials, prices, forms, booking, SEO, tech notes
  pages/01-06 *.md      ← text of every page, in order, with front matter (url, title, meta description)
assets/
  logo/                 ← logo (140px PNG only, see note)
  images/hero/          ← hero photos (desktop / mobile / speelweide)
  images/hotel/         ← hotel, day care & story photos (incl. Chello)
  images/team/          ← team + own dogs (cut-outs)
  images/speelweide/    ← 14 photos of the private play field
  images/press/         ← Het Nieuwsblad article (2023)
  icons/                ← envelope.svg
  _legacy-template-stock/ ← Astra starter-template stock (icons, "pet with girl", footer dog). NOT brand; probably drop
_source/
  html/                 ← raw HTML of all 6 pages
  css/site-styles.css   ← Elementor/Astra CSS of the old site
  wp-uploads/           ← untouched original WordPress uploads tree
  wp-media-library.txt  ← media library export (path | size | alt)
  asset-map.tsv         ← original upload path → new asset path
```

## Open points for the client
1. **Logo**: only a 140×140 PNG exists online. We need the vector or a high-res file.
2. **Prices don't match**: Tarieven says €35/day (€55 for 2 dogs); the homepage FAQ says €30/night (€50). Which is right?
3. **Photos**: mostly 600–1200 px. Ask for the originals plus new shots.
4. **Speelweide prices**: only inside SimplyBook. Do we show them on the site?
5. **SSL**: the current certificate is for `*.web-hosting.com`, not for this domain.
