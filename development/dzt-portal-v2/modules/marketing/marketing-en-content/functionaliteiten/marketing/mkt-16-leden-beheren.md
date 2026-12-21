# MKT-16 Leden beheren

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar wijst teamleden aan die in Marketing werken, of haalt ze eruit.
- **Stand in v1:** aan, achter de flag `marketing` (MKT-01). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`marketing/routes.mjs:183`, `marketing/routes.mjs:189`).
- **Schermen:** `/marketing#beheer`, blok Wie werkt in Marketing, een schakelaar per persoon (`marketing/scherm.js:259-262`). Een account met de rol `marketing` staat er altijd aan en is niet te wijzigen (`marketing/scherm.js:260-261`). De hint verwijst voor een extern account naar Accounts in Command en naar Cloudflare Access (`marketing/scherm.js:259`).
- **Routes, functie of taak:** `GET /api/marketingleden` (`marketing/routes.mjs:182-186`), `POST /api/marketingleden` met `{ gebruiker_id, lid }` (`marketing/routes.mjs:188-197`).
- **Regels:** de lijst toont actieve accounts behalve agent, partner, kantoorscherm en de eigenaar, met de rol `marketing` bovenaan (`marketing/routes.mjs:184-185`). Lid maken kan alleen bij een actief teamaccount, niet agent, partner, `marketing`, kantoorscherm of de eigenaar; anders 400 (`marketing/routes.mjs:191-192`). Aanzetten voegt een rij toe zonder fout als hij er al is; uitzetten verwijdert de rij (`marketing/routes.mjs:193-194`). Een lid dat eruit gaat, ziet Marketing niet meer (toets `marketing/toets.mjs:178`). Audit `marketing.lid` op de gebruiker (`marketing/routes.mjs:195`).
- **Gegevens:** schrijft `marketing_lid`; leest `gebruiker`.
- **Toets:** `marketing/toets.mjs:82-89`, `marketing/toets.mjs:178`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/marketingleden'`, `'POST /api/marketingleden'` | `marketing/routes.mjs:182`, `marketing/routes.mjs:188` |
