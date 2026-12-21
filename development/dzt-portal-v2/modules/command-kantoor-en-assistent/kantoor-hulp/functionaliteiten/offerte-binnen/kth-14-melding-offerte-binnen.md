# KTH-14 Melding "offerte binnen" van de secretaris

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een herkende leveranciersofferte (KTH-13) schrijft de secretaris in het Kantoor een vaste vraag: of de calculator er een DZT-offerte van moet maken, met een knop waarbij de eigenaar de klant kiest.
- **Stand in v1:** achter de flag `kantoor.offerte`, beginwaarde `false` (`kantoor/motor.mjs:1122`, `migraties/507-kantoor-offerte.sql:8`). De push erbij staat achter `kantoor.push.offerte` (beginwaarde `false`, `migraties/507-kantoor-offerte.sql:9`) en een push-configuratie (`kantoor/motor.mjs:1128`); de server geeft `push: null` (`server.mjs:1814-1816`), dus er gaat geen push. `[gecontroleerd]`.
- **Wie:** het bericht is aan de eigenaar (`kantoor/offerte-binnen.mjs:69`); de knop is van de eigenaar.
- **Schermen:** het gesprek van de secretaris in het Kantoor (module kantoor-motor).
- **Routes, functie of taak:** `meldingOfferteBinnen` (`kantoor/offerte-binnen.mjs:68-72`) in `meldRonde` (`kantoor/motor.mjs:1120-1130`); de knop via `POST /api/kantoor` (`kantoor/routes.mjs:130-170`) en `doeZelf` (`kantoor/motor.mjs:567-572`).
- **Regels:** één melding per gesprek per versie (`kantoor_gemeld` soort `offerte`, sleutel thread-id, versie, `kantoor/motor.mjs:1123-1124`); een nieuwe mail van de leverancier is een nieuwe versie en dus een nieuwe melding. De tekst is vast, zonder model (`kantoor/offerte-binnen.mjs:67`, `kantoor/offerte-binnen.mjs:70`). De knop draagt alleen het gesprek en het onderwerp (`kantoor/offerte-binnen.mjs:71`). Bij Ja moet een klant gekozen zijn, anders 400 (`kantoor/routes.mjs:152-154`); dan zet het Kantoor een opdracht voor de calculator klaar en antwoordt met een vaste zin (`kantoor/motor.mjs:567-572`). Bij Nee gebeurt er niets (`kantoor/routes.mjs:136-143`). De pushtekst noemt de afzender en het onderwerp (`kantoor/motor.mjs:1167-1168`).
- **Gegevens:** schrijft `kantoor_gemeld`, `kantoor_bericht` (via `schrijf`), `kantoor_open`.
- **Toets:** `kantoor/toets-offerte.mjs:55-115`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `meldingOfferteBinnen` | `kantoor/offerte-binnen.mjs:68` |
| Meldronde, blok leveranciersofferte | `kantoor/motor.mjs:1120` |
| `pushOfferte` | `kantoor/motor.mjs:1167` |
