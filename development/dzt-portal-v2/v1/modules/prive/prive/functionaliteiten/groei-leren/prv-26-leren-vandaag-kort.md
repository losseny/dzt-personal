# PRV-26 Leren vandaag: de korte kaart

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een kaart met alleen de titel en de leestijd van het stuk van vandaag en een link naar Learning.
- **Stand in v1:** achter de flags `cc.groei` en `groei.leren` (beide false); het scherm toont de kaart alleen met `ik.leren`
  (`app.js:9667`, `server.mjs:659`).
- **Wie:** de eigenaar.
- **Schermen:** Command `#groei`, kaart Leren vandaag (`lrSectie`, `app.js:9666-9676`); Je dag in Command (`app.js:3642`, module Vandaag
  en dag).
- **Routes, functie of taak:** `GET /api/lerenkort` (`groei/leren.mjs:620-623`).
- **Regels:**
  - Alleen titel en leestijd, nooit tekst, bron of antwoord; niet in `/api/moment` of de MCP-tool `dag_lezen` (`groei/leren.mjs:619`).
  - Het scherm haalt het met `fetch` zonder cache, zodat het niet in de kopie op het toestel komt (`app.js:9664`, `app.js:9672`).
  - `#groei/l` en `#groei/l<id>` sturen door naar `/learning#ceo` (`app.js:9668-9670`).
- **Gegevens:** leest `personal_groei.leer_stuk`.
- **Toets:** `groei/toets.mjs:352`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/lerenkort'` | `groei/leren.mjs:620` |
| `lrSectie`, `LEREN_ADRES` | `app.js:9666`, `app.js:9665` |
