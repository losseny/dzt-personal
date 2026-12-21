# CHT-26 Het teambord op het scherm Team

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op het scherm Team van het portaal staan met het bord aan de kaart Jouw modus en onder elk profiel de tegel van het teambord met de knop Bericht.
- **Stand in v1:** achter de flag `teambord` (false): het scherm vraagt `GET /api/teambord` alleen als `/api/ik` `teambord` geeft (`portaal/portaal.js:1413`).
- **Wie:** wie het bord heeft; zonder bord toont het scherm alleen de profielen (module `profiel-en-team`).
- **Schermen:** `portaal#team` (`team`, `portaal/portaal.js:1411-1465`).
- **Routes, functie of taak:** `GET /api/teambord` (CHT-20), `POST /api/teambord` (CHT-21), `GET /api/teambordsync` (CHT-25), `POST /api/chat` (CHT-03).
- **Regels:**
  - De kaart Jouw modus: de huidige modus met eindtijd, de vijf knoppen, de uitleg met de zin dat een modus na 90 minuten afloopt, het blok Waar ben je en de knop Morning sync (`portaal/portaal.js:1438-1448`). Waar ben je en de supportdienst horen bij andere modules (`portaal/portaal.js:1446-1448`).
  - Per tegel: een gekleurde stip en de modus met eindtijd, de plek en "bezig met"; zonder modus en plek "Buiten werktijd" (`portaal/portaal.js:1374-1384`).
  - De knop Bericht (niet bij jezelf) opent of maakt het gesprek met die collega en gaat naar `/werk#chat/<id>`; met ongelezen staat het aantal erbij (`portaal/portaal.js:1385-1388`).
  - Het bord ververst elke 30_000 ms zolang `#team` open is en het tabblad zichtbaar is (`portaal/portaal.js:1458-1464`).
- **Gegevens:** geen eigen; via de routes.
- **Toets:** geen toets van het scherm gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `team`, `bordStand`, `MODUS`, `PLEK` | `portaal/portaal.js:1411`, `portaal/portaal.js:1377`, `portaal/portaal.js:1374-1375` |
| `bordKlok` | `portaal/portaal.js:1458` |
