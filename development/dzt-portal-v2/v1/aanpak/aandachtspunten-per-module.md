# Aandachtspunten per module

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Waarom dit bestand bestaat:** wat de schrijver van een module vooraf moet weten, los van de toewijzing in [indeling.md](indeling.md).
Tot 21 december 2026 stond dit als sectie in `indeling.md`; het staat nu apart omdat het een ander onderwerp is (besluit Losseny,
21 december 2026: *"ja"* op de vraag of deze sectie naar een eigen bestand moet).

**Hoe gemaakt:** met `scripts/indeling.py`, uit het veld `let_op` per module.

- `server`: `server.mjs` start bijna alle achtergrondtaken en bevat routes van andere modules; beschrijf hier de server zelf en wat bij geen andere module hoort.
- `identiteit`: De sloten per host en per rol staan in `server.mjs`.
- `geheimen-en-koppelingen`: Alleen de naam van de plek van een geheim, nooit een waarde.
- `toetsen-en-poorten`: `toets.mjs` is de hoofdtoets van veel modules; beschrijf hier de opzet, niet elke toets.
- `datamodel`: 469 migraties: lees het mechanisme en een steekproef en bouw de groepen op uit inventaris/tabellen. Een functionaliteit is hier een groep tabellen met zijn regels (sloten, triggers, rechten op de database).
- `samenwerking`: Van `docs/` en `CLAUDE.md` een overzicht: welk document of welke sectie waarover gaat en bij welke module het hoort. De inhoud van Strategie niet overnemen.
- `uren`: De proefmodule; al geschreven.
- `service`: Het scherm staat in `werk/scherm.js`; beschrijf daaruit het deel van Service en het Dev-bord.
- `projecten`: Het scherm staat in `werk/scherm.js`; beschrijf daaruit het deel van Projecten.
- `werk-scherm`: De functionaliteiten van Service en Projecten horen bij die modules; beschrijf hier het raamwerk van het scherm en wat overblijft.
- `mail-kern`: `mail/toets.mjs` is de gedeelde toets van de drie mailmodules.
- `command`: `app.js` bevat schermen van bijna elk domein; die horen bij hun module. Beschrijf hier de opbouw, de navigatie, offline en per scherm in één regel bij welke module het hoort.
- `hr-en-offboarding`: Alleen wat het scherm kan en wie erbij mag; geen inhoud en geen namen.
- `prive`: Alleen wat het scherm kan en wie erbij mag; niets van de inhoud (leerstof, doelen, bedragen, besluiten).
