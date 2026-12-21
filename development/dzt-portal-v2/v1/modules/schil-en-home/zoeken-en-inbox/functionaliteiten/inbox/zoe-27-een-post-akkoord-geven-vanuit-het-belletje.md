# ZOE-27 Een post akkoord geven vanuit het belletje

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een melding dat een post van Marketing op review wacht, staat in de regel de knop Akkoord. Die doet hetzelfde als de knop op het scherm van de post.
- **Stand in v1:** aan.
- **Wie:** wie de melding krijgt; de server keurt wie het mag (`inbox/inbox.js:229-231`).
- **Schermen:** de knop Akkoord in een regel van het venster (`inbox/inbox.js:232-242`).
- **Routes, functie of taak:** routes van de module Marketing: `GET /api/marketing/:id` en `POST /api/marketing/:id/status` (`inbox/inbox.js:236-238`); daarna `POST /api/inbox` met het id (`inbox/inbox.js:239`).
- **Regels:**
  - De knop staat er alleen bij de soort `post`, de app `marketing`, een titel die met "Post wacht op je review" begint en een pad in de vorm `#post/<nummer>` (`inbox/inbox.js:232`).
  - Het scherm leest de post eerst opnieuw. Is de status niet meer `review_dennie`, dan komt de melding "Deze post staat niet meer op review." en gebeurt er verder niets (`inbox/inbox.js:236-237`).
  - Akkoord stuurt de status `akkoord` met de `row_version` van de gelezen post (`inbox/inbox.js:238`).
  - Daarna gaat de melding op gelezen en komt de melding "Post akkoord" (`inbox/inbox.js:239-240`).
  - Bij 404: "Dat kan hier niet; open de post." (`inbox/inbox.js:241`).
  - Aanpassen vraagt een opmerking: daarvoor opent de gebruiker de post zelf (`inbox/inbox.js:230-231`).
- **Gegevens:** geen eigen opslag.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor dit bestand. De routes van Marketing zijn niet nagelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Herkennen van de melding | `inbox/inbox.js:232` |
| Knop Akkoord | `inbox/inbox.js:233-242` |
