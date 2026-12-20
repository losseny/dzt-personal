# URN-40 Meldingen per toestel aan- en uitzetten

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per toestel de herinnering van Uren, de seizoensmelding en de ticketmelding aan- of uitzetten.
- **Stand in v1:** aan; geen flag in de code van de routes (`urenapp/routes.mjs:430-458`). De instelling per toestel is te zetten; of de herinnering van Uren daarna ook wordt verstuurd, hangt af van de flag `uren.herinnering`, beginwaarde false (`migraties/998-uren-herinnering.sql:21`; zie URN-39). De flags van de seizoensmelding en de ticketmelding horen bij andere modules en zijn hier niet onderzocht. `[gecontroleerd]`.
- **Wie:** `uur.eigen`, niet het agent-account; de soort `werk` alleen met `werk.gebruiken` of `werk.eigen` (`urenapp/routes.mjs:431`, `urenapp/routes.mjs:437`, `urenapp/routes.mjs:441`).
- **Schermen:** Uren-app, Instellingen (`herinnerKaart`, `urenapp/urenapp.js:1473-1510`).
- **Routes, functie of taak:** `GET /api/urenpush` (`urenapp/routes.mjs:430-435`), `POST /api/urenpush` (`urenapp/routes.mjs:436-458`).
- **Regels:** uitzetten zet alleen de kolom van die soort op dat toestel uit (`urenapp/routes.mjs:443-446`). Aanzetten vraagt de publieke pushsleutel op de server (503 zonder, `urenapp/routes.mjs:448`), keurt de inschrijving (`urenapp/routes.mjs:449-450`), maakt zo nodig een rij in `app_users` (`urenapp/routes.mjs:451-452`) en schrijft het toestel; een toestel dat op een ander account staat geeft 409 (`urenapp/routes.mjs:453-456`). De servicewerker meldt een gewisselde inschrijving opnieuw aan met de soorten die aan stonden (`urenapp/sw.js:92-105`). De werker krijgt een eigen scope `/urenapp` buiten de host `uren.` (`urenapp/urenapp.js:1482`).
- **Gegevens:** schrijft `push_toestel`, `app_users`.
- **Toets:** `urenapp/toets.mjs:369`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/urenpush'`, `herinnerKaart`, `pushsubscriptionchange` | `urenapp/routes.mjs:436`, `urenapp/urenapp.js:1473`, `urenapp/sw.js:92` |
