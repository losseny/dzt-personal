# HAR-06 Verkooptarieven uit Harvest overnemen

**Module:** [Harvest en overstap](../harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het verkooptarief per uur uit Harvest wordt een verkooptarief in het portaal, per project of per taak van een project, maar alleen voor een project dat nog geen verkooptarief heeft.
- **Stand in v1:** aan, als deel van de import (HAR-01).
- **Wie:** de import (eigenaar van de database).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `importeer` (`harvest.mjs:111-122`), één `INSERT ... SELECT`.
- **Regels:** rekent Harvest per project (`bill_by` = `Project`), dan één tarief zonder taak uit `hourly_rate` van het project (`harvest.mjs:117`). Rekent Harvest per taak (`bill_by` = `Tasks`), dan een tarief per factureerbare taak van het project uit `hourly_rate` van de koppeling (`harvest.mjs:119-120`). Per persoon (`People`) of zonder tarief neemt hij niets over (`harvest.mjs:112-113`). Alleen projecten met een `harvest_id`, alleen een bedrag boven nul en alleen als het project nog geen tarief van soort `verkoop` heeft (`harvest.mjs:121-122`). Het bedrag wordt afgerond naar centen (`harvest.mjs:115`). Ingangsdatum: de aanmaakdatum van het project in Harvest, anders vandaag (`harvest.mjs:113`, `harvest.mjs:115`). Een tweede import voegt daarom geen tarieven toe voor projecten die er al een hebben.
- **Gegevens:** schrijft `tarief`; leest `project.harvest`, `project_taak.harvest`.
- **Toets:** `toets.mjs:113-117`, `toets.mjs:128` (alleen de eerste keer).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De tariefquery | `harvest.mjs:114` |
| De tabel | `migraties/009-uren-week.sql:50` |
