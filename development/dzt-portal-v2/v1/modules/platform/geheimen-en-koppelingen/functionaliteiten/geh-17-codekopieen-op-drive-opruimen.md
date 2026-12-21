# GEH-17 Oude codekopieën op Drive naar de prullenbak

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het systeem houdt van de kopieën van de code op Drive een vast aantal dagen en zet de rest in de prullenbak.
- **Stand in v1:** aan.
- **Wie:** geen recht; `backup.mjs:225` roept haar aan (module uitrol-en-bewaking).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `ruimCodeOp(token, mapId, { haal, houd })` (`drive.mjs:189-195`).
- **Regels:** Alleen bestanden in de map met een naam op het patroon `CODE` tellen mee, nieuwste eerst (`drive.mjs:188`, `drive.mjs:190-191`). De eerste `houd` verschillende namen blijven; standaard 14 (`drive.mjs:189`, `drive.mjs:192`). Een dubbele naam en alles daarna gaat naar de prullenbak (`drive.mjs:192-193`). Het antwoord is het aantal (`drive.mjs:194`).
- **Gegevens:** geen tabel.
- **Toets:** geen toets gevonden voor `ruimCodeOp` zelf.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ruimCodeOp`, `CODE` | `drive.mjs:189`, `drive.mjs:188` |
