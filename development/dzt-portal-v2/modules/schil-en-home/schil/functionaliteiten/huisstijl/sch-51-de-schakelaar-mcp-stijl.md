# SCH-51 De schakelaar `mcp.stijl` zetten en de stand lezen

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een script op de server zet de schakelaar voor de huisstijl in de Claude-koppeling aan of uit en toont hoeveel documenten er zijn.
- **Stand in v1:** aan; een script op de opdrachtregel (`huisstijl/stijl-cli.mjs:6-8`). `[gecontroleerd]`.
- **Wie:** wie op de server het script kan draaien met de databaserol van de eigenaar (`huisstijl/stijl-cli.mjs:8`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `npm run stijl -- stand | aan | uit` (`package.json:162`, `huisstijl/stijl-cli.mjs:2`).
- **Regels:** een andere opdracht of een extra argument geeft de gebruiksregel en exitcode 1 (`huisstijl/stijl-cli.mjs:7`). `aan` en `uit` werken `feature_flag` bij voor de sleutel `mcp.stijl` (`huisstijl/stijl-cli.mjs:10`). De uitvoer toont de stand, een waarschuwing als `uren.mcp` uit staat, het aantal documenten, het aantal groene en het aantal makers; geen titels of inhoud (`huisstijl/stijl-cli.mjs:11-14`).
- **Gegevens:** schrijft `feature_flag`; leest `feature_flag` en `stijl_document`.
- **Toets:** geen toets gevonden voor het script; `huisstijl/toets.mjs:152` zet de vlag rechtstreeks in de database.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het script | `huisstijl/stijl-cli.mjs:1` |
