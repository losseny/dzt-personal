# KTH-12 De dagmelding van de secretaris over dossiers

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** eens per werkdag schrijft de secretaris in het Kantoor welke offertedossiers vandaag aandacht vragen: per dossier het nummer, de klant, de volgende stap en of de streefdatum voorbij is.
- **Stand in v1:** aan met de motor van het Kantoor (flag `kantoor.motor`, `kantoor/motor.mjs:1192`). `[gecontroleerd]`.
- **Wie:** het bericht is aan de eigenaar (`kantoor/motor.mjs:1159`).
- **Schermen:** het gesprek van de secretaris in het Kantoor (module kantoor-motor).
- **Routes, functie of taak:** in `meldRonde` (`kantoor/motor.mjs:1155-1161`), na `dossierRonde`.
- **Regels:** alleen op een werkdag vanaf 08:00 (`STIL_VOOR`, `push.mjs:16`, `kantoor/motor.mjs:1156`). Alleen de dossiers met `vandaag` uit KTH-11 (`kantoor/motor.mjs:1157`). Eén keer per dag: een rij in `kantoor_gemeld` met soort `dossier` en de dag als sleutel (`kantoor/motor.mjs:1158`, `migraties/510-offertedossier.sql:34`).
- **Gegevens:** leest via `dossierLijst`; schrijft `kantoor_gemeld` en een bericht in het Kantoor (`schrijf`, module kantoor-motor).
- **Toets:** geen toets gevonden die deze melding toetst.
- **Zekerheid:** `[gecontroleerd]`. De code staat in `kantoor/motor.mjs` (module kantoor-motor) maar gaat alleen over het dossier.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Dagmelding in `meldRonde` | `kantoor/motor.mjs:1155` |
