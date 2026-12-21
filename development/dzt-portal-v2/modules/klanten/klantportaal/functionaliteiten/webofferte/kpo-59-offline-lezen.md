# KPO-59 Offline lezen van een geopende offerte

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor de klant registreert de pagina een servicewerker: netwerk eerst; wat hij opende staat in de cache voor als er geen verbinding is. Afmelden uit Mijn DZT wist die cache.
- **Stand in v1:** aan voor de rol `klant`.
- **Wie:** alleen rol `klant`; een gast of het team krijgt hem niet (`server.mjs:1545-1546`, `webofferte/webofferte.mjs:503`).
- **Schermen:** de webpagina (script in `metBanners`, `webofferte/webofferte.mjs:139`).
- **Routes, functie of taak:** `GET /offerte-sw.js` (`server.mjs:1545-1546`); `SERVICEWERKER` (`webofferte/webofferte.mjs:523-535`).
- **Regels:** scope `/offerte/` (`webofferte/webofferte.mjs:139`). Nooit `api/` en alleen GET van de eigen herkomst (`webofferte/webofferte.mjs:531`). Oude caches met een andere naam gaan weg bij activeren (`webofferte/webofferte.mjs:527-528`). Afmelden wist alle caches die met `dzt-offerte-` beginnen (`klantportaal/login.js:15-19`).
- **Gegevens:** cache op het toestel.
- **Toets:** geen eigen kop gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `SERVICEWERKER` | `webofferte/webofferte.mjs:523` |
