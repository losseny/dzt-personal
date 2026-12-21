# HAR-01 De import vanaf de opdrachtregel starten

**Module:** [Harvest en overstap](../harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met `npm run import` haalt de server in één keer gebruikers, klanten, taken, projecten, taken per project, verkooptarieven en uren vanaf een datum uit Harvest; daarna altijd ook alle facturen (HAR-10). De uitkomst is een telling op het scherm van de opdrachtregel.
- **Stand in v1:** aan; geen flag. Zonder Harvest-sleutel stopt het met een melding (`harvest.mjs:196-197`). Of de sleutel op het meetpunt nog in de kluis staat, is `[onbekend]` (zie HAR-15).
- **Wie:** wie de opdracht op de server kan draaien. De import werkt als eigenaar van de database, omdat alleen die vergrendelde regels mag bijwerken (`harvest.mjs:198-199`).
- **Schermen:** geen scherm; alleen de opdrachtregel.
- **Routes, functie of taak:** `npm run import` (`package.json:10`); `npm run eerste-keer` draait setup, sleutel, import en herstart achter elkaar (`package.json:6`). Het blok onder `if (process.argv[1]?.endsWith('harvest.mjs'))` (`harvest.mjs:191-208`) roept `importeer` (`harvest.mjs:54`) en `importeerFacturen` (`harvest.mjs:174`) aan.
- **Regels:** zonder `--van` begint de import op 1 januari van het huidige jaar (`harvest.mjs:194`); `--van` moet de vorm JJJJ-MM-DD hebben, anders stopt de opdracht (`harvest.mjs:193-195`). Eerst draaien de migraties (`harvest.mjs:200`). Met `--project` alleen de uren van die projecten (HAR-09, `harvest.mjs:202-203`). Met `--facturen` slaat hij `importeer` over en leest hij alleen facturen (`harvest.mjs:204-205`). De hele import van stamdata, tarieven en uren is één transactie: bij een fout gaat alles terug (`harvest.mjs:66-68`, `harvest.mjs:152-156`). In die transactie staat `app.import` op `aan` (`harvest.mjs:69`). Aan het eind één regel in `audit_event` met actie `harvest.import`, zonder actor, met de telling en de begindatum (`harvest.mjs:151`). De telling bevat `gebruikers`, `klanten`, `taken`, `projecten`, `projecttaken`, `tarieven`, `uren`, `overgeslagen` en `week_vast` (`harvest.mjs:65`) en komt op het scherm (`harvest.mjs:207`). De melding bij een ontbrekende sleutel noemt een vaste map op de server (`harvest.mjs:197`).
- **Gegevens:** schrijft `gebruiker`, `klant`, `taak`, `project`, `project_taak`, `tarief`, `uur`, `audit_event`, `harvest_factuur`; leest `uur_week`.
- **Toets:** `toets.mjs:94-154` roept `importeer` aan met een nep-Harvest; de opdrachtregel zelf heeft geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`. Hoe vaak de import in productie gedraaid heeft, is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Opdrachtregel, `importeer`, telling, audit | `harvest.mjs:191`, `harvest.mjs:54`, `harvest.mjs:65`, `harvest.mjs:151` |
| npm-opdrachten | `package.json:6`, `package.json:9`, `package.json:10` |
