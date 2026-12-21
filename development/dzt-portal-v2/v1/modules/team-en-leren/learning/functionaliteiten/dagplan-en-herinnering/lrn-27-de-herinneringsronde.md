# LRN-27 De herinneringsronde

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke vijf minuten kijkt de server wie een aangemeld toestel heeft en een ochtendtaak die nog openstaat; die krijgt hooguit één push per werkdag met "DZT Learning" en de titel van de taak. Een tik opent Learning.
- **Stand in v1:** schaduw: `learning.push` begint `false`, `learning.push.schaduw` begint `true` (`migraties/997-learning-push.sql:15-17`). In de schaduw legt de ronde vast wie een herinnering zou krijgen en stuurt niets (`learning/push.mjs:49`). Met beide uit doet de ronde niets (`learning/push.mjs:29`). Elke ronde leest de flags opnieuw (`learning/push.mjs:22`, `learning/push.mjs:28`). De stand in productie is `[onbekend]`.
- **Wie:** het systeem; alleen toestellen met `learning = true` van actieve accounts (`learning/push.mjs:34-37`).
- **Schermen:** geen scherm; de melding van de servicewerker (`learning/sw.js:25-33`, `learning/sw.js:35-45`).
- **Routes, functie of taak:** taak `learning-push` (soort `regel`, `achtergrond.mjs:43`), elke `5 * 60e3` ms (`server.mjs:2107-2111`); `learningPushRonde` (`learning/push.mjs:27-63`).
- **Regels:**
  - Alleen op een werkdag tussen 10:30 en 17:00 Nederlandse tijd (`learning/push.mjs:18`, `learning/push.mjs:31-32`).
  - Hooguit één per persoon per dag: de rij in `learning.push_dag` komt er voor het versturen, ook in de schaduw (`learning/push.mjs:47-48`, `migraties/997-learning-push.sql:7-13`).
  - Geen push als de ochtend af is of er geen dagplan is (`learning/push.mjs:41-46`).
  - Een verlopen toestel krijgt `verlopen`; een aangenomen `laatst_ok` (`learning/push.mjs:56-57`).
  - Log en opslag: alleen ids, de dag en codes (`learning/push.mjs:9`, `learning/push.mjs:63`, `server.mjs:2109`).
  - Geen sleutel met de stand aan: status `geen_sleutel` (`learning/push.mjs:30`).
- **Gegevens:** leest `push_toestel`, `app_users`, `gebruiker`, `learning.profiel` en het dagplan; schrijft `learning.push_dag`, `push_toestel` (`verlopen`, `laatst_ok`).
- **Toets:** `learning/toets.mjs:778`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `elke('learning-push', ...)` | `server.mjs:2107` |
| `learningPushRonde`, `pushStand`, `VLAG`, `SCHADUW`, `VANAF`, `TOT` | `learning/push.mjs:27`, `learning/push.mjs:22`, `learning/push.mjs:17`, `learning/push.mjs:18` |
| `stuurPush` (gedeeld) | `push.mjs` (module Achtergrond en AI) |
