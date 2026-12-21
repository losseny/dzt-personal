# TPO-03 De keten weigert een andere Node-versie

**Module:** [Toetsen en poorten](../toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de keten begint niet als Node op de computer een andere hoofdversie heeft dan in `.nvmrc` staat.
- **Stand in v1:** aan (`toets-keten.mjs:18-23`).
- **Wie:** wie `npm run toets` draait.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; het begin van `toets-keten.mjs`.
- **Regels:**
  - De gewenste versie komt uit `.nvmrc`, zonder een `v` vooraan (`toets-keten.mjs:19`). Op het meetpunt staat daar `24.19.0` (`.nvmrc:1`).
  - Alleen het eerste getal wordt vergeleken met dat van het draaiende Node (`toets-keten.mjs:20`).
  - Bij een verschil: de melding een kruisje (teken U+2717) en dan `keten rood: node <versie>, maar productie draait <versie> (.nvmrc). Gebruik die versie.` en exitcode 1, voordat er een stap draait of een regel in het log komt (`toets-keten.mjs:21-22`).
  - `package.json` noemt daarnaast `"node": ">=24.19.0 <25"` onder `engines` (`package.json:190-191`); de keten leest dat veld niet.
- **Gegevens:** leest `.nvmrc`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`. Welke versie in productie draait is `[onbekend]`: het commentaar zegt dat `.nvmrc` de versie van productie is (`toets-keten.mjs:18`).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De versiecontrole | `toets-keten.mjs:18-23` |
| De vastgezette versie | `.nvmrc:1`, `package.json:190-191` |
