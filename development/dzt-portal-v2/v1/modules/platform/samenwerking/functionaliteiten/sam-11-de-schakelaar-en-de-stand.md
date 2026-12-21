# SAM-11 De schakelaar `codex.publicatie` en de stand

**Module:** [Samenwerking](../samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de vlag `codex.publicatie` aan- of uitzetten op de opdrachtregel en de stand tonen: de vlag, of het venster nu open is en de laatste tien aanvragen.
- **Stand in v1:** gebouwd (`scripts/codex.mjs:93-103`). De vlag begint op `false` (`migraties/1506-codex-publicatie.sql:19-21`). `[gecontroleerd]`.
- **Wie:** aan en uit: wie het script draait zonder `DZT_AGENT=codex` (`scripts/codex.mjs:94`). De stand: iedereen die het script draait.
- **Schermen:** geen scherm in het portaal om de vlag te zetten; het portaal toont de vlag alleen in de tekst van het blok van SAM-07 (`portaal/portaal.js:1592`). Opdrachtregel: `npm run codex -- aan|uit` en `npm run codex -- stand` (`scripts/codex.mjs:3`, `scripts/codex.mjs:8`).
- **Routes, functie of taak:** `scripts/codex.mjs:93-103` (module uitrol-en-bewaking); de route `GET /api/codexpublicatie` geeft de vlag mee als `aan` (`codex/publicatie.mjs:33`).
- **Regels:** bestaat de rij van de vlag niet, dan weigert aan of uit (`scripts/codex.mjs:96`). Zonder opdracht of met een onbekende opdracht toont het script de stand (`scripts/codex.mjs:19`, `scripts/codex.mjs:98-103`). Het zetten van de vlag geeft een logregel in de uitvoer, geen audit (`scripts/codex.mjs:97`).
- **Gegevens:** leest en schrijft `feature_flag`; leest `codex_publicatie`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor de code; de waarde van de vlag in productie is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De opdrachten `aan`, `uit` en `stand` | `scripts/codex.mjs:93`, `scripts/codex.mjs:98` |
| De vlag | `migraties/1506-codex-publicatie.sql:19-21` |
