# Rinkel: open vragen

**Module:** [Rinkel](rinkel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens (Dennie, Losseny)

1. Is de webhook in productie ingesteld in Rinkel? Welke sleutels zijn actief? Het script toont dat (`scripts/rinkel.mjs:28-32`); de stand
   in productie is niet bekend.
2. Kloppen de twee adressen in `RINKEL_IPS` (`rinkel/routes.mjs:13`) nog met wat Rinkel nu gebruikt?
3. Wat staat er in P11 van het plan `plannen/portaal-en-modules-30okt.md` (genoemd in `rinkel/routes.mjs:2`, `migraties/1082-rinkel.sql:1`)?
   Het plan staat niet in de repo.
4. Is de bedoeling dat de regel de tickets of de klantkaart opent (`rinkel/routes.mjs:5` tegenover `rinkel/routes.mjs:38`)?
5. Moeten ook collega's die niet opnemen een melding krijgen? De code meldt alleen aan wie opneemt (`rinkel/routes.mjs:35-38`).

## Niet onderzocht

- Welk antwoord de server precies geeft na een weigering in `sleutel` (de rest van de afhandeling na `server.mjs:1452`).
- Of `/api/rinkel/` op elke host werkt; het eerste slot voor het portaal (`server.mjs:1404`) staat vóór deze route. Het script geeft de host
  `PUBLIEK` (`scripts/rinkel.mjs:8`).
- Wat `#klant/<id>` in `/werk` toont (`werk/scherm.js`).
- De vorm van `telefoon` in de data uit `crm_pagina` (`klanten/crm-db.mjs`, niet gelezen).
- Hoe vaak `onbekend_gesprek` door de volgorde van gebeurtenissen optreedt (zie knelpunt 3).
