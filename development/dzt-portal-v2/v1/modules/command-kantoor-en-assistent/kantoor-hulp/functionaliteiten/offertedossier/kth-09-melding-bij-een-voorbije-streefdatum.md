# KTH-09 Melding bij een voorbije streefdatum

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** is de streefdatum van een dossier (vijf werkdagen na de aanvraag van de klant) voorbij en staat de offerte nog op concept, dan legt het systeem dat één keer vast en biedt een push "Offerte over de streefdatum" aan.
- **Stand in v1:** loopt met de motor op werkdagen van 08:00 tot 20:00 buiten de rust (`kantoor/dossier.mjs:81`); de push gaat niet (`server.mjs:1814-1816`). `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen eigen scherm. De kaart van KTH-01 toont "streefdatum voorbij" (`sales/schermen.js:2223`); de lijst van KTH-11 zet `rood` (`kantoor/dossier.mjs:193`).
- **Routes, functie of taak:** `dossierRonde`, stap 5 (`kantoor/dossier.mjs:105-110`).
- **Regels:** offerte in concept, `streef_op` vóór vandaag, `streef_push_op` leeg (`kantoor/dossier.mjs:106`). Eerst `streef_push_op` vastleggen, dan de push (`kantoor/dossier.mjs:107-109`). De streefdatum ontstaat bij het koppelen van de klantaanvraag (KTH-02) of bij het maken van het dossier uit een prijsaanvraag (KTH-18) (`kantoor/dossier.mjs:236`, `kantoor/prijsaanvraag.mjs:186`).
- **Gegevens:** leest en schrijft `offerte.streef_push_op`.
- **Toets:** `kantoor/toets-dossier.mjs:121-134`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `dossierRonde` stap 5 | `kantoor/dossier.mjs:105` |
| `streef_op`, `streef_push_op` | `migraties/510-offertedossier.sql:6-7` |
