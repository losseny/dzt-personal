# KPO-55 Het webakkoord als bewijs bij Akkoord bevestigen

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** functies die Sales gebruikt: de kaart Webpagina leest de bundel, het laatste besluit, de vragen, de meekijkers en de links van de lopende versie; bij Akkoord bevestigen wordt het akkoord van de klant het bewijs en krijgt het besluit `bevestigd_op`. Daarna toont de pagina "Confirmed by DZ Technologies on ...".
- **Stand in v1:** aan.
- **Wie:** de statuswissel in Sales (niet in deze module).
- **Schermen:** Sales, de offerte (niet in deze module).
- **Routes, functie of taak:** `webVan`, `webBesluitVoorAkkoord`, `bevestigWebBesluit` (`webofferte/webofferte.mjs:149-178`), gebruikt in `sales.mjs:224`, `sales.mjs:247`, `sales.mjs:272`.
- **Regels:** alleen een accept op de lopende versie dat nog niet bevestigd is, anders 404 of 409 (`webofferte/webofferte.mjs:170-174`). De tekst van het bewijs komt van de server, nooit uit de browser, hooguit 300 tekens (`webofferte/webofferte.mjs:165-176`). Een besluit kan maar één keer bevestigd worden (`migraties/1232-webofferte.sql:75-76`). De banner (`webofferte/webofferte.mjs:138`, `webofferte/webofferte.mjs:502-503`).
- **Gegevens:** leest `offerte_web`, `offerte_web_besluit`, `offerte_web_opmerking`, `offerte_meekijker`, `gebruiker`, `offerte_link`; schrijft `offerte_web_besluit` (`bevestigd_op`, `bevestigd_door`).
- **Toets:** `webofferte/toets.mjs:211`.
- **Zekerheid:** `[gecontroleerd]` voor de functies; het gebruik in Sales niet verder gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `webVan`, `webBesluitVoorAkkoord`, `bevestigWebBesluit` | `webofferte/webofferte.mjs:149`, `:169`, `:178` |
