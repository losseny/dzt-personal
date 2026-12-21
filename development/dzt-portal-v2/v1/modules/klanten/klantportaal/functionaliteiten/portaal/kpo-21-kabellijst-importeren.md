# KPO-21 De kabellijst van een project importeren

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een teamlid plakt de kabellijst van een project als CSV (uit Artura of een spreadsheet). Per kabelnummer wordt een rij gemaakt of bijgewerkt; van en naar worden op tag gezocht in de documentatie van dat project. Met Proef komt alleen de uitslag terug.
- **Stand in v1:** achter de flag `werk` (`klantportaal/routes.mjs:634`; beginwaarde false, `migraties/1020-werk.sql:135`); niet achter `klantportaal`. Het enige scherm staat in het blok Mijn DZT op de klantkaart, dat alleen de eigenaar ziet (`app.js:9156`, `app.js:9221-9235`).
- **Wie:** `werk.gebruiken`, niet de agent (`klantportaal/routes.mjs:634`).
- **Schermen:** Command, klantkaart, blok Mijn DZT, Kabellijst importeren (`app.js:9221-9228`, `app.js:9234-9235`).
- **Routes, functie of taak:** `POST /api/projectkabels/:id` (`klantportaal/routes.mjs:633-659`); `leesKabels` (`klantportaal/routes.mjs:128-153`).
- **Regels:** CSV van 5 tekens tot 500 kB; revisie 1 tot 4 letters of cijfers, standaard A (`klantportaal/routes.mjs:636-638`). Scheidingsteken puntkomma, tab of komma uit de kopregel; koppen in Engels of Nederlands; zonder kolom voor het kabelnummer een fout (`klantportaal/routes.mjs:131-137`). Een kabelnummer 1 tot 30 tekens uit een vaste set, niet dubbel (`klantportaal/routes.mjs:142-144`). Lengte met "~", "est", "raming" of "ca" telt als raming; status met plan, gepland, new of nieuw als gepland (`klantportaal/routes.mjs:149`). Hooguit 5000 kabels per keer (`klantportaal/routes.mjs:641`). Een bestaand nummer wordt bijgewerkt, nooit weggehaald; de tekst van van en naar uit het bestand blijft bewaard, ook zonder tag (`klantportaal/routes.mjs:648-654`). Elk project bestaat volgens de route, zonder check op klant of projectrol (`klantportaal/routes.mjs:635`). Audit `projectkabels.import` met aantallen (`klantportaal/routes.mjs:657`).
- **Gegevens:** schrijft `projectdoc_kabel` (bron `artura`), `audit_event`; leest `project`, `projectdoc`.
- **Toets:** `klantportaal/toets.mjs:68`, `klantportaal/toets.mjs:76`, `klantportaal/toets.mjs:343`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/projectkabels/:id'`, `leesKabels` | `klantportaal/routes.mjs:633`, `klantportaal/routes.mjs:128` |
| `importeer` | `app.js:9225` |
