# HOM-39 Team: iedereen, het teambord, de eigen modus en de Morning sync

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Alle collega's als kaart. Met het teambord aan staat onder elke kaart plek, modus en waar iemand mee bezig is, plus een knop Bericht. De gebruiker zet zijn eigen modus en zijn plek. De knop Morning sync klapt per collega agenda, projecten en taken uit.
- **Stand in v1:** de lijst is aan; het bord, de modus en de sync alleen als `GET /api/ik` het veld `teambord` geeft (`portaal/portaal.js:1413`, `server.mjs:667`). `[gecontroleerd]`; of het bord in productie aan staat is `[onbekend]`.
- **Wie:** Het menu toont Team voor elke rol behalve finance, partner, marketing en klant (`dzt-schil.js:661`, `dzt-schil.js:684`).
- **Schermen:** `/#team`.
- **Routes, functie of taak:** Geen eigen route. `GET /api/profielen`, `GET /api/teambord`, `POST /api/teambord` met `{ modus }`, `GET /api/teambordsync`, `GET /api/supportdienst`, `POST /api/werk/:id/oppakken`, `POST /api/chat` (`portaal/portaal.js:1387`, `portaal/portaal.js:1413`, `portaal/portaal.js:1422`, `portaal/portaal.js:1426`, `portaal/portaal.js:1440`).
- **Regels:** Vijf modi (`portaal/portaal.js:1374`). Na het zetten van de modus laadt de pagina opnieuw (`portaal/portaal.js:1440`). De tekst op het scherm zegt dat vier van de modi na 90 minuten aflopen (`portaal/portaal.js:1445`); de afloop zelf staat niet in dit bestand. Het bord ververst elke 30000 ms zolang `#team` open staat en het tabblad zichtbaar is (`portaal/portaal.js:1458-1463`). Bericht opent het gesprek met die collega in `/werk#chat/<id>` (`portaal/portaal.js:1385-1388`). De sync toont bovenaan hooguit acht tickets die nog van niemand zijn met Ik pak hem op (`portaal/portaal.js:1423-1428`). De eigen kaart linkt naar `#profiel`, die van een ander naar `#profiel/<id>` (`portaal/portaal.js:1453`).
- **Gegevens:** Leest en schrijft via de modules Profiel, Teambord, Werk en Chat.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`. De routes zelf zijn niet gelezen; zij horen bij een andere module (zie [koppelingen](../../koppelingen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `team`, `bordStand`, `syncKaart` | `portaal/portaal.js:1411`, `portaal/portaal.js:1377`, `portaal/portaal.js:1394` |
| `MODUS`, `PLEK`, `bordKlok` | `portaal/portaal.js:1374-1376` |
