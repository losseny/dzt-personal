# TPO-02 Eén keten tegelijk: het toetsslot

**Module:** [Toetsen en poorten](../toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op één computer draait hooguit één volle toetsketen. Een tweede `npm run toets` wacht tot de eerste klaar is.
- **Stand in v1:** aan (`package.json:16`).
- **Wie:** wie `npm run toets` draait. Geen rol of recht van het portaal.
- **Schermen:** geen scherm; meldingen op de opdrachtregel.
- **Routes, functie of taak:** geen route; het script `toets-slot.mjs` (43 regels, helemaal), aanroep `node toets-slot.mjs <commando ...>` (`toets-slot.mjs:4`).
- **Regels:**
  - Het slot is een map: `dzt-toets-slot` in de tijdelijke map van het systeem, of het pad uit de omgevingsvariabele `TOETS_SLOT` (`toets-slot.mjs:10`).
  - Pakken is de map aanmaken en het eigen proces-id in het bestand `pid` zetten (`toets-slot.mjs:14`).
  - Bestaat de map al, dan leest het script het proces-id. Bestaat dat proces niet meer, dan is het een weesslot: de map gaat weg en het script pakt het slot opnieuw (`toets-slot.mjs:17-23`). Een proces waar het script geen signaal naar mag sturen (`EPERM`) telt als levend (`toets-slot.mjs:11`).
  - Staat er nog geen proces-id in de map, dan telt het slot als bezet, tot de map ouder is dan `30_000` ms; daarna is het een weesslot (`toets-slot.mjs:19-22`).
  - Is het slot bezet, dan meldt het script één keer `toets-slot: een andere toetsketen draait; wachten tot hij klaar is…` en probeert het elke 5000 ms opnieuw (`toets-slot.mjs:33-37`).
  - Na `TOETS_SLOT_MAX_MIN` minuten wachten (zonder de variabele 120) stopt het script met exitcode 1 (`toets-slot.mjs:32-34`).
  - Zonder commando stopt het met exitcode 2 (`toets-slot.mjs:28-29`).
  - Het commando draait als kindproces via de shell (`toets-slot.mjs:42`). De exitcode van het kind wordt de exitcode van het script (`toets-slot.mjs:43`).
  - Het slot gaat terug bij het einde van het kind, bij het einde van het proces en bij `SIGINT`, `SIGTERM` en `SIGBREAK`, maar alleen als het bestand `pid` het eigen proces-id bevat (`toets-slot.mjs:39-41`, `toets-slot.mjs:43`).
- **Gegevens:** geen tabellen. Een map met het bestand `pid` op de schijf van de computer.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `SLOT`, `leeft` | `toets-slot.mjs:10-11` |
| `pak` | `toets-slot.mjs:13-26` |
| De wachtlus met `MAX_MIN` | `toets-slot.mjs:32-37` |
| `los` en de signalen | `toets-slot.mjs:39-41` |
| Het kindproces | `toets-slot.mjs:42-43` |
