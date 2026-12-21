# SVC-04 Tickets zoeken

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een ticket vinden op sleutel (ook een oude), op woorden of per klant. Met een zoekwoord van twee tekens of meer zoekt het scherm breed via Zoeken (klanten, projecten, taken, tickets, kennisbank, rapporten); zonder zoekwoord de ticketlijst met klantfilter en Open, Mijn of Alles.
- **Stand in v1:** achter `werk`. `[gecontroleerd]`.
- **Wie:** iedereen met toegang; een stagiair alleen zijn eigen items (`werk/routes.mjs:258`, `werk/scherm.js:662`).
- **Schermen:** `#zoek` (`werk/scherm.js:638-684`).
- **Routes, functie of taak:** `GET /api/werk` met `zoek`, `klant`, `soort` (`werk/routes.mjs:256-286`); het brede zoeken is `GET /api/zoek` met `team=1` (module zoeken, `werk/scherm.js:650`).
- **Regels:** zoekterm hooguit 100 tekens (`werk/routes.mjs:261`). Zonder `soort` zoekt hij over tickets en dev samen; een taak uit Linear alleen op zijn exacte sleutel (`werk/routes.mjs:264`, `werk/routes.mjs:268`). Een sleutel zoekt ook in `werk_alias` (`werk/routes.mjs:276`). Anders moet elk woord (hooguit 6) in titel, klantnaam of omschrijving staan (`werk/routes.mjs:278`). Het scherm wacht 250 ms na typen en laat een ouder antwoord nooit een nieuwer overschrijven (`werk/scherm.js:644-670`).
- **Gegevens:** leest `werkitem`, `werk_alias`, `klant`.
- **Toets:** `werk/toets.mjs` (aliassen); `werk/toets-service.mjs` (terugvinden).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `SLEUTEL`, het woordfilter | `werk/routes.mjs:26`, `werk/routes.mjs:274-279` |
| `zoek`, `zoekNu` | `werk/scherm.js:638`, `werk/scherm.js:645` |
