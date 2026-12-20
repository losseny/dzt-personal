# UIT-05 Het slot op productie

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** scripts die de productiedatabase of poort 8096 raken, stoppen met een melding als ze buiten de productiemap draaien of als de omgevingsvariabele `DZT_AGENT` op `codex` staat.
- **Stand in v1:** aan.
- **Wie:** geldt voor iedereen die een van de ingangen start.
- **Schermen:** geen scherm; de melding "Geweigerd (...)" op stderr (`productieslot.mjs:33`).
- **Routes, functie of taak:** geen route; `eisProductie` en `slotReden` (`productieslot.mjs:19-35`).
- **Regels:**
  - De productiemap is de vaste waarde `C:\dzt-uren`; vergelijken gaat hoofdletterongevoelig en genormaliseerd (`productieslot.mjs:13-16`).
  - `DZT_AGENT=codex` (met spaties of hoofdletters) sluit overal, ook in de productiemap en met `UREN_PG` (`productieslot.mjs:20-22`).
  - In de productiemap mag het altijd (`productieslot.mjs:23`).
  - Buiten de productiemap mag het alleen met `UREN_PG` gezet en alleen in de gewone vorm; in de strenge vorm nooit (`productieslot.mjs:24-26`).
  - Bij weigeren: exitcode 1 en de zin "Er is niets gestopt, gestart of gewijzigd" (`productieslot.mjs:33-34`).
  - Waar het slot staat: `herstart.mjs:9` (streng), `setup.mjs:17` (streng), `backup.mjs:285` (alleen bij `--nu`), `server.mjs:1696` (start van de server), `uitrol.mjs:141` (herstart, streng), `uitrol.mjs:143` (terugrollen, streng), `uitrol.mjs:156` (terugmigratie, gewoon).
  - Niet achter het slot: `uitrol.mjs controle` (`uitrol.mjs:130-139`), `wachter.mjs`, `herstelproef.mjs`, `backup.mjs --ontsleutel` en `backup.mjs --toets` (`backup.mjs:293`, `backup.mjs:301`); in die bestanden staat geen aanroep van `eisProductie`.
- **Gegevens:** geen tabellen.
- **Toets:** `productieslot-toets.mjs` (in de keten, `package.json:18`): schrijfwijzen van de map (`:10`), worktree met en zonder `UREN_PG` (`:18`), `DZT_AGENT=codex` (`:22`), het slot staat in de brontekst voor het gevaarlijke deel van vier ingangen (`:29-35`), echt starten weigert (`:37`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `PRODUCTIE`, `isProductiemap` | `productieslot.mjs:13-16` |
| `slotReden` | `productieslot.mjs:19` |
| `eisProductie` | `productieslot.mjs:30` |
