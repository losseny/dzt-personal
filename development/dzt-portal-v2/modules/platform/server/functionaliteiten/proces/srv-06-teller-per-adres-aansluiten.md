# SRV-06 De teller per adres aansluiten

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk verzoek wordt voor de afhandeling geteld per host. De teller zelf staat in `adresteller.mjs` (module ritten-en-reiskosten volgens de indeling, zie [open vragen](../../open-vragen.md)).
- **Stand in v1:** aan, alleen in het opstartblok.
- **Wie:** het proces zelf.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `maakAdresteller()` en `app.prependListener('request', …)` (`server.mjs:1770-1771`).
- **Regels:**
  - De teller krijgt alleen `req.headers.host` (`server.mjs:1771`).
  - Elke 5 minuten `adresteller.bewaar` en ook bij `exit` van het proces (`server.mjs:1772-1773`).
  - Verzoeken via de tweede luisteraar tellen mee doordat ze met `app.emit` binnenkomen (`server.mjs:1769`, `server.mjs:1800`).
- **Gegevens:** `[onbekend]`: waar `bewaar` schrijft staat in `adresteller.mjs` (niet gelezen).
- **Toets:** `adresteller.mjs` staat in de keten (`package.json:18`).
- **Zekerheid:** `[gecontroleerd]` voor de aansluiting.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Aansluiting | `server.mjs:1769-1773` |
| Import | `server.mjs:217` |
