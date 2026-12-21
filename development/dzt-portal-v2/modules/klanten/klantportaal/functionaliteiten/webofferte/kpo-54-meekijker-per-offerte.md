# KPO-54 Een meekijker per offerte aanwijzen

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar wijst bij een offerte een collega aan of haalt hem weg. Die collega leest de webpagina, ook als concept, met interne opmerkingen.
- **Stand in v1:** aan; geen flag in de route.
- **Wie:** alleen de eigenaar (`webofferte/webofferte.mjs:305`).
- **Schermen:** Sales, kaart Webpagina (`sales/schermen.js:180-182`).
- **Routes, functie of taak:** `POST /api/offertes/:id/meekijker` (`webofferte/webofferte.mjs:304-315`).
- **Regels:** `gebruiker_id` en `aan` (true of false) verplicht (`webofferte/webofferte.mjs:307`). Alleen een actief teamlid, niet de rollen agent, klant, partner, stagiair, marketing of kantoorscherm (`webofferte/webofferte.mjs:146`, `webofferte/webofferte.mjs:310`). Een besluit kan de meekijker nooit (`webofferte/webofferte.mjs:329`, `webofferte/webofferte.mjs:416`). Audit `offerte.meekijker.aan` of `offerte.meekijker.uit` (`webofferte/webofferte.mjs:313`).
- **Gegevens:** schrijft `offerte_meekijker`, `audit_event`.
- **Toets:** `webofferte/toets.mjs:109`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/offertes/:id/meekijker'` | `webofferte/webofferte.mjs:304` |
