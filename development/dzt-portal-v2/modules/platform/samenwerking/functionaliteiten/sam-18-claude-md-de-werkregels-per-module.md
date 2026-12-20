# SAM-18 `CLAUDE.md`: de werkregels per module

**Module:** [Samenwerking](../samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één bestand in de hoofdmap van 4012 regels met de werkregels van de repo: vaste ontwikkelafspraken, besluiten, de opbouw, de commando's en daarna per onderwerp een sectie met wat er is gebouwd, wie wat besloot en welke grenzen gelden.
- **Stand in v1:** het document bestaat, met 140 secties op niveau twee. Het overzicht per sectie, met de module waar hij bij hoort, staat in [documentatie/claude-md-secties.md](../documentatie/claude-md-secties.md). `[gecontroleerd]` voor de koppen en regelnummers.
- **Wie:** volgens `AGENTS.md:57` is Claude de eigenaar van het bestand.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen; geen code van de server leest dit bestand. `server.mjs:3` verwijst ernaar in commentaar.
- **Regels:** het bestand verwijst naar plannen buiten de repo, in een map `plannen` op de pc van de eigenaar (bijvoorbeeld `CLAUDE.md:121`); die map staat niet in de repo. Het bevat persoonsgegevens (`CLAUDE.md:133-155`) en secties over Privé, HR en Strategie (`CLAUDE.md:615-688`, `CLAUDE.md:1839-1867`, `CLAUDE.md:3430-3449`): namen en inhoud niet overgenomen. De regels over deze module zelf: de release note bij elke uitrol (`CLAUDE.md:90-98`) en de samenwerking met Codex (`CLAUDE.md:117-131`).
- **Gegevens:** geen tabellen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor de opbouw; gelezen zijn de regels 1-193 en de eerste regel van elke sectie. De rest is bron voor de andere modules en hier niet tegen de code gelegd.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het overzicht per sectie | [documentatie/claude-md-secties.md](../documentatie/claude-md-secties.md) |
| De regels over deze module | `CLAUDE.md:90-98`, `CLAUDE.md:117-131` |
