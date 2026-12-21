# DEL-05 Herstel na een herstart

**Module:** [Gedeeld uit WhatsApp](../gedeeld-uit-whatsapp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij de start van de server gaan berichten die op `bezig` stonden terug in de rij, zodat de ronde ze opnieuw oppakt.
- **Stand in v1:** aan (`server.mjs:2306`). `[gecontroleerd]`.
- **Wie:** het systeem.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `deelHerstart` (`deel/routes.mjs:55-56`), aangeroepen vóór het starten van de taak `deel` (`server.mjs:2306`).
- **Regels:**
  - Alle berichten met status `bezig` krijgen `wacht` en `bezig_op = NULL` (`deel/routes.mjs:56`).
  - De reden in het commentaar: alleen dit proces draait de ronde (`deel/routes.mjs:55`).
  - Een fout bij het herstel wordt genegeerd (`server.mjs:2306`).
- **Gegevens:** schrijft `deelbericht`.
- **Toets:** `deel/toets.mjs:145-149`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `deelHerstart` | `deel/routes.mjs:56` |
| De aanroep bij de start | `server.mjs:2306` |
