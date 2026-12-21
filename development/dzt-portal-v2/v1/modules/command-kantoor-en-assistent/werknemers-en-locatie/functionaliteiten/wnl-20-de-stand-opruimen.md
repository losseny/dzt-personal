# WNL-20 De stand opruimen

**Module:** [Werknemers en locatie](../werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de opgeslagen stand verdwijnt een etmaal na het laatste seintje, of meteen als de aanwezigheid uit staat.
- **Stand in v1:** aan.
- **Wie:** geen persoon; een achtergrondtaak.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** de taak `locatie-opruimen`, elke `3600e3` ms (`server.mjs:2222-2223`); functie `ruimStandOp` (`locatie/routes.mjs:81-84`).
- **Regels:**
  - Wist de rij als `gezien_op` 24 uur of ouder is, of als `aanwezig` `uit` staat of ontbreekt (`locatie/routes.mjs:82`, `locatie/kern.mjs:16`).
  - Geeft altijd `ok`, nooit een aantal, zodat het log niets over de stand zegt (`locatie/routes.mjs:80`, `locatie/routes.mjs:83`, `server.mjs:2222`).
  - Daarnaast wissen `uit aanwezig` en het intrekken van een toestel de stand direct ([WNL-13](wnl-13-een-toestel-inrichten-en-de-schakelaars-van-locatie.md)).
- **Gegevens:** wist uit `locatie_aanwezig`; leest `locatie_beleid`.
- **Toets:** `locatie/toets.mjs:234-248`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ruimStandOp` | `locatie/routes.mjs:81` |
| De taak `locatie-opruimen` | `server.mjs:2223` |
