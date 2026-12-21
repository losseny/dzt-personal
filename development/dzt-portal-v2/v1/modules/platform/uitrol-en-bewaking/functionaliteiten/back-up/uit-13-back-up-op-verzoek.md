# UIT-13 Back-up op verzoek

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** `node backup.mjs --nu` maakt meteen een back-up, met dezelfde stappen als de taak (UIT-12, UIT-14, UIT-15, UIT-16). Daarna toont het de uitkomst.
- **Stand in v1:** aan.
- **Wie:** wie een terminal heeft in de productiemap, of elders met `UREN_PG`; achter het slot in de gewone vorm (`backup.mjs:285`).
- **Schermen:** geen scherm; `npm run backup` (`package.json:26`); ook een stap in `uitrollen`, `bijwerken` en `herstelproef` (`package.json:8`, `package.json:13`, `package.json:41`).
- **Routes, functie of taak:** geen route; het blok `--nu` (`backup.mjs:284-290`).
- **Regels:**
  - De uitvoer noemt de dag, het aantal tabellen, de grootte in bytes, de map en de uitkomst van Drive, of de fout (`backup.mjs:287-288`).
  - Exitcode 0 alleen als de dump lukte en de uitkomst van Drive niet met `fout` begint (`backup.mjs:289`).
  - Het script draait in een eigen proces; de grendel "één tegelijk" (`backup.mjs:67-70`) geldt binnen één proces. Of een back-up op verzoek en de taak in de server tegelijk kunnen lopen is niet afgedwongen in de gelezen code.
- **Gegevens:** als UIT-12.
- **Toets:** `productieslot-toets.mjs:34` (het slot staat voor `maakBackup`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het blok `--nu` | `backup.mjs:284-290` |
