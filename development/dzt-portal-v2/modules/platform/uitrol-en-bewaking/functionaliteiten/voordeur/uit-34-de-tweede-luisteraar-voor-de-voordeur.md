# UIT-34 De tweede luisteraar voor de voordeur

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** staat in `config.json` het blok `voordeur` met `adres` en `van`, dan luistert de server ook op dat adres, alleen voor verzoeken van de voordeur zelf en alleen voor de host van het klantportaal.
- **Stand in v1:** uit zolang `config.voordeur` niet is ingevuld (`server.mjs:1796`); `config.json` staat niet in de repo (`.gitignore:2`), dus de stand in productie is `[onbekend]`.
- **Wie:** alleen verzoeken waarvan het adres van de socket gelijk is aan `config.voordeur.van` en de kop `host` gelijk aan `KLANT`; al het andere krijgt 404 zonder inhoud (`server.mjs:1798`).
- **Schermen:** geen eigen scherm; het klantportaal (module klantportaal) loopt erover.
- **Routes, functie of taak:** geen eigen route; de luisteraar in `server.mjs:1796-1805`.
- **Regels:**
  - De luisteraar gebruikt dezelfde poort als de hoofdserver op het adres uit de configuratie en geeft het verzoek door aan dezelfde app (`app.emit('request', ...)`) met `req.viaProxy = true` (`server.mjs:1799-1802`).
  - Bij een fout (bijvoorbeeld het adres bestaat nog niet) logt de server de code en probeert het na 60.000 ms opnieuw (`server.mjs:1803`).
  - Voor een verzoek via de voordeur is het IP van de bezoeker het laatste adres in `X-Forwarded-For`; een kop van Cloudflare telt daar niet (`server.mjs:1261-1264`).
  - De host van het klantportaal telt altijd als https (`server.mjs:1319`).
  - De teller per adres telt ook verzoeken via de voordeur (`server.mjs:1769-1771`).
- **Gegevens:** geen tabellen.
- **Toets:** geen toets gevonden die `viaProxy` of `config.voordeur` raakt (gezocht in `toets.mjs` en de `toets*.mjs` in de mappen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De luisteraar | `server.mjs:1796-1805` |
| `bezoekerIp` | `server.mjs:1263` |
