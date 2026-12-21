# TPO-06 Tijd per stap vastleggen en de traagste stappen tonen

**Module:** [Toetsen en poorten](../toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de keten legt van elke stap vast hoe lang hij duurde en of hij slaagde. Aan het eind toont hij de traagste stappen.
- **Stand in v1:** aan.
- **Wie:** wie `npm run toets` draait.
- **Schermen:** geen scherm; een regel op de opdrachtregel en een bestand op schijf.
- **Routes, functie of taak:** geen route; `toets-keten.mjs:13`, `toets-keten.mjs:41-48`, `toets-keten.mjs:54`.
- **Regels:**
  - Het log is `logs/toets-tijden.jsonl` in de map van de repo; de map `logs/` wordt aangemaakt als hij ontbreekt (`toets-keten.mjs:13`, `toets-keten.mjs:41`).
  - Na elke stap komt er één regel JSON bij met `run` (het tijdstip van de start van deze run), `commit`, `schoon`, `i` (het stapnummer), `cmd`, `ms` en `ok` (`toets-keten.mjs:26`, `toets-keten.mjs:48`). Ook een rode stap wordt vastgelegd, voordat het script stopt.
  - Het bestand wordt alleen aangevuld; het script ruimt het niet op (`toets-keten.mjs:48`).
  - Na de laatste stap toont het script de acht stappen met de langste duur van deze run (`toets-keten.mjs:54`).
  - Een duur onder de 60 seconden staat als seconden met één decimaal, daarboven als minuten en seconden (`toets-keten.mjs:16`).
  - `logs/` staat in `.gitignore` (`.gitignore:9`).
- **Gegevens:** schrijft `logs/toets-tijden.jsonl`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`. De inhoud van het log op de computer van productie is `[onbekend]`: het staat buiten de repo.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `LOG` | `toets-keten.mjs:13` |
| De logregel per stap | `toets-keten.mjs:48` |
| De traagste stappen, `duur` | `toets-keten.mjs:54`, `toets-keten.mjs:16` |
