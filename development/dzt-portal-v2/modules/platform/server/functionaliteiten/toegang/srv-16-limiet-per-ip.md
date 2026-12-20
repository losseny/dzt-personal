# SRV-16 Limiet op pogingen per IP

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een teller in het geheugen die per sleutel (meestal een IP-adres met een voorvoegsel) bijhoudt hoeveel pogingen er in tien minuten waren.
- **Stand in v1:** aan.
- **Wie:** geldt voor de ingangen die hem aanroepen.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `binnenLimiet` en `bezoekerIp` (`server.mjs:1260-1273`).
- **Regels:**
  - Hooguit 20 pogingen per 600.000 ms per sleutel (`server.mjs:1267`, `server.mjs:1272`).
  - Boven 10.000 sleutels worden alleen de verlopen sleutels gewist (`server.mjs:1271`).
  - Het IP komt uit `x-forwarded-for` (laatste adres) als het verzoek via de voordeur kwam, anders uit `cf-connecting-ip` of het adres van de socket (`server.mjs:1263-1264`).
  - Gebruikt door: de upload van de webofferte (`server.mjs:1312`), de klantlogin (`server.mjs:1369`), de offertelink (`server.mjs:1385`), het opleverakkoord (`server.mjs:1395`), de Google-login (`server.mjs:1414`) en het slot van de eigenaar (`server.mjs:1524`).
  - De teller leeft in het proces en is weg na een herstart (`server.mjs:1260`, `server.mjs:1265`).
- **Gegevens:** geen tabellen.
- **Toets:** `toets.mjs:2884-2886` (na twintig pogingen op `/auth/google` vanaf één adres volgt `/?login=te-vaak`). Voor de andere ingangen die de teller gebruiken is in `toets.mjs` geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bezoekerIp` | `server.mjs:1263` |
| `binnenLimiet` | `server.mjs:1266` |
