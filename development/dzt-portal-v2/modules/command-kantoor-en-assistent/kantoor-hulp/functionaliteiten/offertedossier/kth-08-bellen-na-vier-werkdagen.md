# KTH-08 Bellen na vier werkdagen zonder antwoord

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** vier werkdagen na de verzending zonder antwoord legt het systeem één keer vast dat de leverancier gebeld moet worden en biedt een push "Bel de leverancier" aan. Er komt geen concept.
- **Stand in v1:** de stap loopt met de motor (zie KTH-04), alleen op een werkdag van 08:00 tot 20:00 buiten de rust (`kantoor/dossier.mjs:81`). De push zelf gaat niet: de motor krijgt `push: null` (`server.mjs:1814-1816`, `kantoor/motor.mjs:1153`). `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen eigen scherm. De kaart van KTH-01 en de lijst van KTH-11 tonen rood "te laat: bellen", berekend uit de datum en los van deze stap (`kantoor/dossier.mjs:137-138`).
- **Routes, functie of taak:** `dossierRonde`, stap 4 (`kantoor/dossier.mjs:96-103`).
- **Regels:** inkoopvraag op `wacht`, `bellen_op` leeg, offerte in concept (`kantoor/dossier.mjs:97-98`); vandaag op of na verzending plus `BELLEN_NA` = 4 werkdagen (`kantoor/dossier.mjs:99`, `kantoor/dossier.mjs:33`). Eerst `bellen_op` vastleggen, dan de push (`kantoor/dossier.mjs:100-102`). De pushtekst noemt de naam van de leverancier en het offertenummer (`kantoor/dossier.mjs:102`).
- **Gegevens:** leest `offerte_inkoop`, `offerte`; schrijft `offerte_inkoop.bellen_op`.
- **Toets:** `kantoor/toets-dossier.mjs:121-134`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `dossierRonde` stap 4 | `kantoor/dossier.mjs:96` |
| `BELLEN_NA` | `kantoor/dossier.mjs:33` |
