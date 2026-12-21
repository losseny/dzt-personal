# UIT-07 Uitrol-controle: alle modules inlezen en koppelen

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor het stoppen van de server leest `uitrol.mjs controle` elke module die vanaf de ingangen bereikbaar is en koppelt ze zoals Node dat bij de start doet, zonder eigen code uit te voeren. Een syntaxfout, een ontbrekend bestand of een ontbrekende export geeft rood.
- **Stand in v1:** aan.
- **Wie:** wie een terminal heeft; dit deel staat niet achter het slot op productie (`uitrol.mjs:130-139`).
- **Schermen:** geen scherm; `node uitrol.mjs controle`, eerste stap van `npm run uitrollen` en tweede van `npm run bijwerken` (`package.json:8`, `package.json:13`).
- **Routes, functie of taak:** geen route; `controle` (`uitrol.mjs:27-67`).
- **Regels:**
  - De ingangen zijn `herstart.mjs`, `server.mjs` en `wachter.mjs` (`uitrol.mjs:19`).
  - Statische imports en `import()` van een vast relatief pad worden gevolgd; een `import()` met een variabel pad niet (`uitrol.mjs:36-37`).
  - Pakketten (zoals `pg` of `node:fs`) worden echt geladen om hun exports te kennen; eigen code nooit (`uitrol.mjs:45-53`).
  - Een JSON-import wordt alleen geparsed (`uitrol.mjs:55`).
  - Het resultaat is de lijst fouten en het aantal gelezen modules (`uitrol.mjs:66`). Bij fouten: de melding "niets gestopt" en exitcode 1 (`uitrol.mjs:136`).
  - Nodig is `vm.SourceTextModule`; ontbreekt die, dan start het script zichzelf opnieuw met `--experimental-vm-modules` (`uitrol.mjs:131-134`).
  - Een optioneel argument geeft een andere map om te controleren (`uitrol.mjs:135`).
- **Gegevens:** geen tabellen.
- **Toets:** `uitrol-toets.mjs:18` (de echte server in de map leest en koppelt), `uitrol-toets.mjs:23` (elke soort fout in een wegwerpmap).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `controle`, `lees`, `koppel`, `pakket` | `uitrol.mjs:27`, `uitrol.mjs:30`, `uitrol.mjs:52`, `uitrol.mjs:45` |
| `INGANGEN` | `uitrol.mjs:19` |
| De opdracht `controle` in `main` | `uitrol.mjs:130-139` |
