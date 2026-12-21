# CAR-19 De gegevens van het rapport verzamelen

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor een periode haalt het systeem uit de database de Care-uren per taak, de tickets die klaar gingen met hun oplossing, de open tickets en het aantal storingen per apparaat. Dit is de `bron` naast het rapport, ter controle.
- **Stand in v1:** aan, een regel zonder AI (`care/rapport.mjs:6-8`). `[gecontroleerd]`.
- **Wie:** geen recht; gebruikt door CAR-18, CAR-22 en door het klantportaal (`klantportaal/routes.mjs:17`, `klantportaal/routes.mjs:294`).
- **Schermen:** het blok "Uit de systemen" in het rapport (`care/rapport-scherm.js:139-146`).
- **Routes, functie of taak:** `verzamel` (`care/rapport.mjs:187-207`), `careUren` (`care/rapport.mjs:177-185`), `voorKlant` (`care/rapport.mjs:169`).
- **Regels:** uren zonder kwalificatie `intern`; vóór `UREN_VANAF` telt een Harvest-uur, of een DZT-uur als dezelfde persoon die dag op dat project geen Harvest-uur heeft; vanaf `UREN_VANAF` alleen DZT-uren (`care/rapport.mjs:178-182`). Alleen totalen per taak, nooit per persoon of als bedrag (`care/rapport.mjs:160`). Care-uren zijn taken waarvan de naam past op `CARE_TAAK` (support, onderhoud, maint, check-up, care); heeft geen enkele taak zo'n naam, dan tellen alle uren (`care/rapport.mjs:162`, `care/rapport.mjs:183-184`). Tickets van de klant, ook zonder klant als hun Linear-project bij precies deze ene klant hoort (`VAN_KLANT`, `care/rapport.mjs:164-165`). Eigen regelwerk valt weg op de titel (`INTERN`) of het label `projectwerk` (`care/rapport.mjs:168-169`). Tickets van het rapport zelf tellen niet (`care/rapport.mjs:193`, `care/rapport.mjs:197`). Het cijfer opgelost telt alles, de lijst houdt de eerste 60 (`care/rapport.mjs:195`); de query leest hooguit 1000 opgeloste en 60 open tickets (`care/rapport.mjs:193`, `care/rapport.mjs:198`). Van de open meldingen met bron `storing` telt alleen de nieuwste (`care/rapport.mjs:200-201`). Storingen zijn meldingen `offline` en `neemt_niet_op` van apparaten van de klant in de periode (`care/rapport.mjs:202-204`). De inbegrepen uren worden naar de lengte van het rapport omgerekend (`care/rapport.mjs:205`). `harvest_tot` geeft aan tot wanneer Harvest-uren zijn bijgewerkt als die datum vóór het einde van de periode ligt (`care/rapport.mjs:190`, `care/rapport.mjs:206`).
- **Gegevens:** leest `uur`, `taak`, `werkitem`, `apparaat`, `apparaat_melding`.
- **Toets:** `care/toets-rapport.mjs:28`, `care/toets-rapport.mjs:113`, `care/toets-rapport.mjs:285`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `verzamel`, `careUren`, `CARE_TAAK`, `VAN_KLANT`, `INTERN`, `voorKlant`, `WERKPUNTEN` | `care/rapport.mjs:187`, `care/rapport.mjs:177`, `care/rapport.mjs:162`, `care/rapport.mjs:164`, `care/rapport.mjs:168`, `care/rapport.mjs:169`, `care/rapport.mjs:170` |
