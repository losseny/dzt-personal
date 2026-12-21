# ACH-10 De meetregel ai-meting in het serverlog

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per aanroep van het model waarvan de CLI tokens teruggaf, komt er één regel `ai-meting` in het serverlog met alleen getallen en codes: model, taak, de vier soorten tokens, de rekenwaarde in dollars van de CLI en de telling van het privacyfilter. Een los script telt die regels op.
- **Stand in v1:** aan.
- **Wie:** het script draait wie op de server een opdrachtregel heeft.
- **Schermen:** geen scherm; uitvoer op de opdrachtregel.
- **Routes, functie of taak:** geen route; `meetRegel(model, taak, u, usd, f)` (`achtergrond.mjs:99-101`), geschreven in `telModel` (`achtergrond.mjs:104`). Optellen: `node scripts/ai-meting.mjs [dagen]` (`scripts/ai-meting.mjs:1-2`).
- **Regels:**
  - De regel komt er alleen als `tokensVan(usage)` een getal boven nul geeft (`achtergrond.mjs:104`).
  - De taak is de naam van de lopende ronde of `klik` (`achtergrond.mjs:104`).
  - Het deel van het filter (`filter=`, `codes=`, `soorten=`, `fms=`, `onbekend=`, `mis=`) komt erbij als de startfunctie de meting van ACH-25 meegaf (`achtergrond.mjs:101`).
  - Het script leest de bestanden `logs/server-JJJJ-MM-DD.log` vanaf het aantal dagen terug (standaard 7) en telt per model, per taak en per dag (`scripts/ai-meting.mjs:5-6`, `scripts/ai-meting.mjs:23-29`).
- **Gegevens:** geen tabel; het serverlog is de opslag (commentaar `achtergrond.mjs:95`).
- **Toets:** `achtergrond.mjs:482-486`.
- **Zekerheid:** `[gecontroleerd]` voor `meetRegel`; `scripts/ai-meting.mjs` is gelezen tot regel 30. Hoe lang het log wordt bewaard staat alleen in een commentaar (`achtergrond.mjs:95`) `[alleen documentatie]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `meetRegel` | `achtergrond.mjs:99` |
| Het optelscript | `scripts/ai-meting.mjs:1` |
