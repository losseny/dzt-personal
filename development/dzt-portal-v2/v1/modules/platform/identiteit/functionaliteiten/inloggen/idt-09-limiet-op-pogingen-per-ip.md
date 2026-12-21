# IDT-09 Limiet op pogingen per IP

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** te veel inlogpogingen vanaf een IP-adres worden tijdelijk geweigerd.
- **Stand in v1:** aan (`server.mjs:1414`, `server.mjs:1524`).
- **Wie:** geldt voor elke bezoeker.
- **Schermen:** de inlogpagina toont de melding `te-vaak` (`server.mjs:1255`, `server.mjs:1414`); de ontgrendelpagina toont de foutmelding van de server (`eigenaarslot/slot.js:11`).
- **Routes, functie of taak:** geen route; `binnenLimiet` (`server.mjs:1265-1273`) en `bezoekerIp` (`server.mjs:1263-1264`).
- **Regels:** Per sleutel hooguit 20 pogingen in 600_000 ms (`server.mjs:1267`, `server.mjs:1272`). De telling staat in het geheugen van het proces (`server.mjs:1265`). Boven 10_000 sleutels worden alleen de verlopen sleutels verwijderd (`server.mjs:1271`). De limiet geldt voor `GET /auth/google` en `GET /auth/google/terug` op het IP (`server.mjs:1412-1414`) en voor `POST /api/eigenaarslot/ontgrendel` en `POST /api/eigenaarslot/codeapp/bevestig` op de sleutel `eigenaarslot` plus het IP (`server.mjs:1524`). Het IP komt uit `cf-connecting-ip` of de socket; via de eigen voordeur uit het laatste adres in `x-forwarded-for` (`server.mjs:1263-1264`). Dezelfde functie wordt ook door andere modules gebruikt (zie [koppelingen](../../koppelingen.md)).
- **Gegevens:** geen tabel.
- **Toets:** `toets.mjs:2885` (na 20 pogingen per 10 minuten stopt het).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `binnenLimiet`, `pogingen` | `server.mjs:1265-1273` |
| `bezoekerIp` | `server.mjs:1263` |
