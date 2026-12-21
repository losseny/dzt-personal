# VND-10 Herinner me en Later

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar laat een zaak (mail, todo of ketenstap) rusten tot een dag. Tot die dag staat hij niet op Open; op die dag komt hij terug bij Nu met "je vroeg dit terug". Ongedaan haalt de rust weg. In Gmail en Notion verandert niets.
- **Stand in v1:** aan (`vandaag/open.mjs:711-737`).
- **Wie:** de eigenaar.
- **Schermen:** Later op Open (`app.js:7735-7738`); Herinner me op het startscherm (`app.js:7423-7427`) en in het gesprek (`app.js:6597-6599`); de Home van het portaal (`portaal/portaal.js:1115`).
- **Routes, functie of taak:** `POST /api/open` met `{ rust, tot? }` of `{ rustUit }` (`vandaag/open.mjs:713-737`); de werking in `teDoen` (`vandaag/open.mjs:120-130`).
- **Regels:**
  - De id moet `vraag:`, `keten:` of `todo:` zijn (`vandaag/open.mjs:21`, `vandaag/open.mjs:716`, `vandaag/open.mjs:723`).
  - Alleen een zaak die nu op de eigen lijst staat en niet privé is, anders 404 (`vandaag/open.mjs:725-726`).
  - `tot`: na vandaag, hooguit 366 dagen verder; zonder `tot` de eerstvolgende maandag (`vandaag/open.mjs:30`, `vandaag/open.mjs:727-728`).
  - De rust staat op alle ids van de zaak, met de versie van het gesprek; een nieuw bericht (hogere versie) eindigt de rust (`vandaag/open.mjs:124-125`, `vandaag/open.mjs:729-734`).
  - Na de dag: gewone rang met "je vroeg dit terug" in de stand (`vandaag/open.mjs:126-128`, `vandaag/open.mjs:145`).
  - Opruimen: rust die meer dan 30 dagen voorbij is (`vandaag/open.mjs:732`).
  - Ongedaan haalt ook de andere ids van dezelfde zaak weg (`vandaag/open.mjs:717-718`).
  - Audit `open.rust` en `open.rust_uit`, alleen ids (`vandaag/open.mjs:719`, `vandaag/open.mjs:735`).
  - Een leesfout van de rust = geen rust, alles staat er (`vandaag/open.mjs:534-535`).
- **Gegevens:** `open_rust` (`migraties/208-open-rust.sql:5-9`).
- **Toets:** `vandaag/toets.mjs:1079`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Rust in `POST /api/open`, `maandagNa`, `leesOpenRust` | `vandaag/open.mjs:713-737`, `vandaag/open.mjs:30`, `vandaag/open.mjs:499` |
