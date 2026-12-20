# HOM-03 De kaart Volgende met Doorgaan

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Bovenaan Home staat één ding om mee verder te gaan, met de knop Doorgaan.
- **Stand in v1:** aan in de oude Home (`portaal/portaal.js:794`); in de nieuwe Home staat hetzelfde ding in de Nu-kaart als er geen afspraak meer komt (`portaal/portaal.js:486-487`). `[gecontroleerd]`.
- **Wie:** Iedereen op Home; de zaken uit Open alleen voor de eigenaar (`portaal/portaal.js:252`, `portaal/portaal.js:265`).
- **Schermen:** Home, oude en nieuwe skin en de persoonlijke Home (`portaal/portaal.js:512`).
- **Routes, functie of taak:** Geen eigen route. Leest `GET /api/open?stil&kort=1`, `GET /api/mijnwerk`, `GET /api/learning?kort=1` (`portaal/portaal.js:257-258`, `portaal/portaal.js:265`). Functie: `home` (`portaal/portaal.js:291-308`).
- **Regels:** Volgorde: de eerste zaak uit Open met rang 0 of 1, anders het eerste ticket op Nu, anders de eerste doenbare projecttaak, anders het eerste open stuk van het leerplan van vandaag (`portaal/portaal.js:302-305`). Uit Open tellen alleen rijen van de soort `zaak` of `linear`, niet privé, niet uit de groepen Ter info en Je wacht op, niet wat al in de weg-rij zit; een dubbele titel telt één keer (`portaal/portaal.js:279-283`). Een projecttaak opent zelf; wie het project niet mag openen gaat naar Mijn werk (`portaal/portaal.js:294`). Doenbaar is een taak die niet op wacht staat en waarvan de deadline niet meer dan zeven dagen voorbij is (`portaal/portaal.js:297-299`). Een zaak opent als blad in het portaal (`portaal/portaal.js:308`; zie HOM-16). Zonder iets: de tekst dat er niets is dat nu moet (`portaal/portaal.js:307`).
- **Gegevens:** Leest via de routes van Open, Mijn werk en Learning; schrijft niets.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `volgende`, `doorgaan` | `portaal/portaal.js:302`, `portaal/portaal.js:306` |
| `openNu` | `portaal/portaal.js:279` |
| `taakHref`, `doenbaar` | `portaal/portaal.js:294`, `portaal/portaal.js:299` |
