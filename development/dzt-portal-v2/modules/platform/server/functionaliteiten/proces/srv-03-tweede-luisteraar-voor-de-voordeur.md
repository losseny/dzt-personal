# SRV-03 De tweede luisteraar voor de voordeur

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een tweede HTTP-luisteraar op een eigen adres, alleen voor verzoeken van de voordeur van Mijn DZT. Hij geeft elk goedgekeurd verzoek door aan dezelfde server.
- **Stand in v1:** alleen als `config.json` de sleutels `voordeur.adres` en `voordeur.van` heeft (`server.mjs:1796`). Of die in productie gezet zijn is `[onbekend]`.
- **Wie:** het proces zelf.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `http.createServer` in het opstartblok (`server.mjs:1797-1804`).
- **Regels:**
  - Het adres van de afzender (zonder `::ffff:`) moet gelijk zijn aan `config.voordeur.van` en de host moet `KLANT` zijn; anders 404 zonder inhoud (`server.mjs:1798`).
  - Het verzoek krijgt `req.viaProxy = true` en gaat met `app.emit('request', …)` de gewone afhandeling in (`server.mjs:1799-1800`).
  - Met `viaProxy` komt het IP van de bezoeker uit het laatste adres in `x-forwarded-for` (`server.mjs:1263-1264`).
  - Luistert op `POORT` en `config.voordeur.adres`; bij een fout opnieuw na 60.000 ms (`server.mjs:1802-1803`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden in de gelezen bestanden.
- **Zekerheid:** `[gecontroleerd]`. De voordeur zelf (`voordeur/`) hoort bij module uitrol-en-bewaking en is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Tweede luisteraar | `server.mjs:1796-1805` |
| `bezoekerIp` | `server.mjs:1263` |
