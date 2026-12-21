# UIT-32 Externe controle vanaf GitHub

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een workflow van GitHub Actions vraagt vier keer per dag van buitenaf `/api/health` op. Het commentaar zegt dat GitHub bij een fout zelf het account mailt dat de workflow pushte.
- **Stand in v1:** het bestand staat in de repo; of de workflow op GitHub draait en wie de mail krijgt is `[onbekend]` (instelling buiten de code).
- **Wie:** geen gebruiker; GitHub.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route in het portaal buiten `GET /api/health` (UIT-22); `.github/workflows/portaal-bereikbaar.yml`.
- **Regels:**
  - Rooster: `cron: '7 7,10,13,16 * * *'` in UTC; ook met de hand te starten (`workflow_dispatch`) (`.github/workflows/portaal-bereikbaar.yml:8-10`).
  - Geen rechten op de repo (`permissions: {}`) (`.github/workflows/portaal-bereikbaar.yml:11`).
  - Eén stap: `curl` op `https://mijn.dztechnologies.dev/api/health` met 3 herhalingen, 60 seconden ertussen en hooguit 20 seconden per poging; de job heeft een tijdslimiet van 6 minuten (`.github/workflows/portaal-bereikbaar.yml:15-17`).
  - Geen geheim in de workflow (`.github/workflows/portaal-bereikbaar.yml:3`).
- **Gegevens:** geen tabellen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor het bestand; de werking op GitHub is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De workflow | `.github/workflows/portaal-bereikbaar.yml:6-17` |
