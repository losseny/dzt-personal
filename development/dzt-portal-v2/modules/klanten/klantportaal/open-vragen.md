# Klantportaal: open vragen en niet onderzocht

**Module:** [Klantportaal](klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Wat alleen een mens kan beantwoorden (Dennie, Losseny):

- Staan de flags `klantportaal`, `klantlogin.mail` en `offertelink.mail` in productie aan?
- Welke klanten hebben `portaal_alleen_offertes` aan? Hoe wordt die kolom gezet (in deze module geen route gevonden)?
- Hoeveel klantaccounts zijn er? Is een account na intrekken weer toegang gegeven (knelpunt 1)?
- Is de eigen voordeur (Caddy via WireGuard, `config.voordeur`) in gebruik, of loopt `mijn.` via de tunnel (`server.mjs:1793-1805`)?
- Welke apps staan in productie in `login_app` en wie heeft daar toegang?
- Hoe komen bundels van webpagina's tot stand buiten de repo (`webofferte.py` op een andere machine, `webofferte/webofferte.mjs:7`)?
- Is het lezen van de orders-mailbox voor de leverstatus nog gepland (`migraties/1189-klantportaal.sql:51`)?

Wat niet is onderzocht:

- De trigger van migratie 1222 die meldingen maakt bij portaalberichten en comments (`migraties/1222-mijn-gesprek.sql:20-60`).
- `installatieVan` en `rapportHtml` (de inhoud van de PDF System documentation), `opleveringVoorKlant`, `rijenVan` en `samenvatting`, `beveiliging/melding.mjs` `voorKlant`, `careUren`.
- `scripts/klantmail.mjs` na regel 15; `webofferte/sjabloon.mjs` regels 40-119 in detail; `klantportaal/login.html` en `klantportaal/mijn.html` buiten de ids en scripts (de CSS).
- De kaart Webpagina in `sales/schermen.js` buiten de vier aanroepen; `sales.mjs` rond het bevestigen.
- De toetsbestanden regel voor regel; alleen de koppen van de blokken zijn gelezen.
- `CLAUDE.md` buiten de secties Mijn DZT, De offerte als webpagina en Klant en invoer; `docs/onderzoek-eigen-login.md` niet gelezen.
- De stand in productie: aantallen accounts, mails, besluiten en links.
