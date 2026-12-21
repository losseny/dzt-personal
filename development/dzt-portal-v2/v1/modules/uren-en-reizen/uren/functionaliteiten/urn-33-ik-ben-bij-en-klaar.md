# URN-33 Ik ben bij… en Klaar

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de medewerker start de tijd met waar hij is en op welk project; Klaar stopt de tijd en schrijft het uur en de rit in één keer; Weggooien schrijft niets.
- **Stand in v1:** aan; geen flag in de code van de routes (`urenapp/routes.mjs:308-334`). Alleen het deel `reis` bij Klaar staat achter de flag `uren.reisrij`, beginwaarde false (`migraties/1185-reisrij.sql:27`, `urenapp/routes.mjs:50`, `urenapp/routes.mjs:58`; zie URN-34). `[gecontroleerd]`.
- **Wie:** wie een eigen uur mag schrijven; de rit alleen met `rit.eigen`.
- **Schermen:** Uren-app, held-kaart (`heldActies` op `urenapp/urenapp.js:1310-1320`, `bijVenster` op `urenapp/urenapp.js:1323-1359`, `klaarVenster` op `urenapp/urenapp.js:1362-1464`).
- **Routes, functie of taak:** `GET /api/urenbij` (`urenapp/routes.mjs:308-309`), `POST /api/urenbij` (`urenapp/routes.mjs:310-316`), `POST /api/urenklaar` (`urenapp/routes.mjs:317-334`); Weggooien via `POST /api/timer` met `actie: 'weg'` (`urenapp/urenapp.js:1461`).
- **Regels:** starten is de timer van URN-12 met daarna `timer.plek` (waar en bij een klant de bestemming, `urenapp/routes.mjs:313-314`). Klaar zonder lopende timer geeft 404 (`urenapp/routes.mjs:318-319`); km is 1 tot 20000 hectometer (`urenapp/routes.mjs:320`); de notitie mag bij Klaar nog worden gezet (`urenapp/routes.mjs:322`); daarna stopt de timer en komt bij een plek de rit erbij, zonder km bij thuis (`urenapp/routes.mjs:323-327`); met `reis` volgt de reisrij (`urenapp/routes.mjs:328-332`). Het scherm stelt de plek van de afspraak van nu voor als die bij dezelfde klant hoort (`urenapp/logica.js:145-149`, `urenapp/urenapp.js:1324`) en vraagt het vervoer als er nog geen eerdere rit is (`urenapp/urenapp.js:1364-1366`, `urenapp/urenapp.js:1442`).
- **Gegevens:** schrijft `timer`, `uur`, `rit`.
- **Toets:** `urenapp/toets.mjs:358`, `urenapp/toets.mjs:365`, `urenapp/toets.mjs:333`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/urenbij'`, `'POST /api/urenklaar'`, `bijVenster`, `klaarVenster`, `UrenLogica.bestemmingBij` | `urenapp/routes.mjs:310`, `urenapp/routes.mjs:317`, `urenapp/urenapp.js:1323`, `urenapp/urenapp.js:1362`, `urenapp/logica.js:145` |
