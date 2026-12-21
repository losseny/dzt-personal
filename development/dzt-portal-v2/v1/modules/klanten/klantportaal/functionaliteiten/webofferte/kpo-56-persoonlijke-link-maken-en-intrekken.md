# KPO-56 Een persoonlijke link maken en intrekken

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar maakt per ontvanger een link naar één offerte (`mijn.dztechnologies.dev/o#<token>`) en zet die zelf in zijn mail. Hij kan een link intrekken. De kaart toont per link het adres, de datum, of hij ingetrokken is en het aantal bezoeken.
- **Stand in v1:** aan; geen flag in de routes.
- **Wie:** alleen de eigenaar (`webofferte/link.mjs:91`, `webofferte/link.mjs:102`).
- **Schermen:** Sales, kaart Webpagina (`sales/schermen.js:157`, `sales/schermen.js:166`).
- **Routes, functie of taak:** `POST /api/offertes/:id/links` (`webofferte/link.mjs:90-99`); `POST /api/offertelinks/:id/intrek` (`webofferte/link.mjs:101-107`); `linksVan` (`webofferte/link.mjs:113-115`).
- **Regels:** een geldig e-mailadres, opgeslagen in kleine letters (`webofferte/link.mjs:92`, `webofferte/link.mjs:96`). Het token alleen als SHA-256; het adres van de link zie je één keer (`webofferte/link.mjs:5-6`, `webofferte/link.mjs:94-98`). Intrekken kan één keer; toestellen met die link komen er daarna niet meer in (`webofferte/link.mjs:100-104`, `webofferte/link.mjs:26-30`). Een link alleen intrekken, nooit wissen (`migraties/1320-offerte-link.sql:48`). Er gaat geen mail weg (`webofferte/link.mjs:12`). Audit `offerte.link` en `offerte.link.intrek` (`webofferte/link.mjs:97`, `webofferte/link.mjs:105`).
- **Gegevens:** schrijft `offerte_link`, `audit_event`; leest `offerte_link_bezoek`.
- **Toets:** `webofferte/toets.mjs:294`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/offertes/:id/links'`, `'POST /api/offertelinks/:id/intrek'`, `linksVan` | `webofferte/link.mjs:90`, `:101`, `:113` |
