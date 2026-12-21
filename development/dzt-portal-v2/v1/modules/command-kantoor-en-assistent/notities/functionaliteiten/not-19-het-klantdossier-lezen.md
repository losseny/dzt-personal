# NOT-19 Het klantdossier lezen

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ziet op de klantkaart het dossier van een klant: afspraken, open en beantwoorde vragen, opmerkingen, stappen en mails te sturen, uit alle notities over die klant. Bovenaan staan de todo's uit notities met wie het oppakt en de soort.
- **Stand in v1:** aan (`notities.mjs:186-196`).
- **Wie:** alleen de eigenaar met `notitie.schrijven`; anders 404 of 403 (`notities.mjs:187-188`). Het scherm vraagt het dossier alleen voor de eigenaar op (`app.js:9037`).
- **Schermen:** klantkaart `#klant/<id>` in Command: ingeklapt "Klantdossier" met het aantal open punten, per project gegroepeerd; daarboven "Todo's uit notities" (`app.js:9036-9048`, `klantDossierKaart`, `app.js:2350-2444`).
- **Routes, functie of taak:** `GET /api/klanten/:id/dossier` (`notities.mjs:186-196`).
- **Regels:** regels van de klant waarvan de notitie ontbreekt of gedeeld en niet verwijderd is; de nieuwste 500 (`notities.mjs:189-192`). Daarbij `team`: de voornamen van de actieve accounts op het eigen e-maildomein, voor de keuze wie iets oppakt (`notities.mjs:193-195`). Het scherm telt als open: `voorstel`, `ja`, `open` en `later` (`app.js:9043`). In de kaart: Volgende stappen, Open vragen, Afgesproken, Deadlines (alleen op de klantkaart) en Gedaan (`app.js:2425-2440`).
- **Gegevens:** leest `dossier_item`, `notitie`, `project`, `gebruiker`.
- **Toets:** `toets.mjs:2374` (klantdossier), onder meer `toets.mjs:2407`, `toets.mjs:2465`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/klanten/:id/dossier'` | `notities.mjs:186` |
| `klantDossierKaart`, de klantkaart | `app.js:2350`, `app.js:9036` |
