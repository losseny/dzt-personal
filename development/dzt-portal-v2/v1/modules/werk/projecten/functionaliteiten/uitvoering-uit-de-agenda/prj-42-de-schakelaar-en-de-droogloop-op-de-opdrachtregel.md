# PRJ-42 De schakelaar en de droogloop op de opdrachtregel

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de server de stand van de uitvoering uit de agenda lezen of zetten (`uit`, `schaduw`, `aan`) en een droogloop die de echte database en de agenda leest zonder te schrijven en op het scherm toont wat de ronde zou doen en hoe de standregel nu staat.
- **Stand in v1:** aan; alleen op de opdrachtregel.
- **Wie:** wie op de server de opdracht draait; zetten gebeurt met de databaserol `eigenaar` (`werk/projectauto.mjs:465`).
- **Schermen:** geen scherm; `node werk/projectauto.mjs stand | uit | schaduw | aan | droog [--titels]` (`werk/projectauto.mjs:420-472`).
- **Routes, functie of taak:** het blok onder de opdrachtregel (`werk/projectauto.mjs:422-472`); de zelftoets met `toets` (`werk/projectauto.mjs:475-597`).
- **Regels:** `droog` schrijft niets; titels van agenda-items alleen met `--titels` en alleen op het scherm (`werk/projectauto.mjs:427`, `werk/projectauto.mjs:439`, `werk/projectauto.mjs:447`). Vóór migratie 1331 leest hij leeg waar de kolommen ontbreken (`werk/projectauto.mjs:430-432`). Het e-mailadres van de eigenaar staat hard in het script (`werk/projectauto.mjs:425`; niet overgenomen). Zetten schrijft `instelling.project_auto` (`werk/projectauto.mjs:468`).
- **Gegevens:** leest alles wat de ronde leest; schrijft alleen `instelling`.
- **Toets:** de zelftoets zelf staat in de keten (`package.json:18`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| opdrachtregel, `standVanSchakelaar`, `leesInvoer` | `werk/projectauto.mjs:422`, `werk/projectauto.mjs:222`, `werk/projectauto.mjs:275` |
