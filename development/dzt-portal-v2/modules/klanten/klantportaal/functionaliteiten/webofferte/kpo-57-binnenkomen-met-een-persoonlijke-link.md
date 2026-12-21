# KPO-57 Binnenkomen met een persoonlijke link

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de ontvanger opent de link. De eerste keer op een toestel tikt hij het e-mailadres waarnaar de offerte ging; daarna onthoudt het toestel de toegang tot het einde van de geldig-tot-datum. Hij ziet alleen de uitgegeven webpagina van die ene offerte; elk bezoek wordt vastgelegd.
- **Stand in v1:** aan; geen flag `klantportaal` nodig voor een gast (`webofferte/webofferte.mjs:327`).
- **Wie:** wie de link heeft en het juiste adres kent.
- **Schermen:** `/o` (`webofferte/link.html`, `webofferte/link.js`; `server.mjs:1380-1381`).
- **Routes, functie of taak:** `POST /api/offertelink` (`server.mjs:1382-1389`), `binnen` (`webofferte/link.mjs:52-82`); `gast` en `bezoek` (`webofferte/link.mjs:37-46`, `webofferte/link.mjs:85-86`), aangeroepen zonder login van Mijn DZT (`server.mjs:1488-1491`).
- **Regels:** een link werkt als hij niet is ingetrokken, de offerte nog geldig is en er een uitgegeven webpagina is (`webofferte/link.mjs:25-30`, `webofferte/link.mjs:57`). Zonder adres altijd `{ email: true }`, ook bij een onbekende link (`webofferte/link.mjs:65`). Een onbekende, ingetrokken of verlopen link en een fout adres geven dezelfde fout (`webofferte/link.mjs:9`, `webofferte/link.mjs:23`, `webofferte/link.mjs:66-73`). Hooguit 5 foute pogingen per uur per link (`webofferte/link.mjs:18`, `webofferte/link.mjs:69-70`); plus de limiet per IP (`server.mjs:1385`). Het toestelcookie `__Host-dzt_ol_<link>`, alleen de SHA-256 in de database, tot de dag na de geldig-tot-datum (`webofferte/link.mjs:21-22`, `webofferte/link.mjs:74-80`). Een bezoek (alleen index.html) legt IP en user-agent vast (`webofferte/link.mjs:85-86`, `webofferte/webofferte.mjs:501`). Audit `offerte.link.toestel` zonder actor (`webofferte/link.mjs:77`). Pogingen en bezoeken zijn een logboek dat nooit wijzigt (`migraties/1320-offerte-link.sql:48-57`).
- **Gegevens:** leest `offerte_link`, `offerte`, `offerte_web`, `offerte_versie`; schrijft `offerte_link_poging`, `offerte_link_toestel`, `offerte_link_bezoek`, `audit_event`.
- **Toets:** `webofferte/toets.mjs:294`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `binnen`, `gast`, `bezoek`, `LINK_SQL` | `webofferte/link.mjs:52`, `:37`, `:85`, `:26` |
| de pagina | `webofferte/link.js:3` |
