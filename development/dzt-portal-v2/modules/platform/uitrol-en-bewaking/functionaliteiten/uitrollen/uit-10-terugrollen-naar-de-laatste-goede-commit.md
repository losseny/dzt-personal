# UIT-10 Terugrollen naar de laatste goede commit

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** `uitrol.mjs terugrollen` zet de bestanden van de tak `module-1-uren` terug naar een eerdere commit (als één nieuwe commit bovenop de huidige) en herstart daarna het portaal. Zonder `--ja` toont het alleen wat er zou gebeuren.
- **Stand in v1:** aan.
- **Wie:** wie een terminal heeft in de productiemap; achter het slot in de strenge vorm (`uitrol.mjs:143`).
- **Schermen:** geen scherm; `npm run terugrollen`, met `-- <commit>` en `-- --ja` (`package.json:14`).
- **Routes, functie of taak:** geen route; `rolTerug` (`uitrol.mjs:86-99`), `doelVan` (`uitrol.mjs:80-83`), de opdracht in `main` (`uitrol.mjs:142-154`).
- **Regels:**
  - De huidige tak moet `module-1-uren` zijn, anders "niets gedaan" (`uitrol.mjs:144`).
  - Zonder opgegeven commit is het doel de nieuwste regel in `logs/laatste-goed.txt` die niet de huidige commit is; is er geen, dan stopt het met een aanwijzing (`uitrol.mjs:82`, `uitrol.mjs:145-146`).
  - Ongecommit werk in de map: weigeren (`uitrol.mjs:87`).
  - Het doel moet een bestaande commit zijn die niet de huidige is en die in de geschiedenis van de huidige ligt: "alleen terug, nooit opzij" (`uitrol.mjs:89-91`).
  - Het toont de commits tussen doel en huidige stand (de eerste 15) en de migraties die sinds het doel zijn toegevoegd, met de melding dat die in de database blijven staan (`uitrol.mjs:92-93`, `uitrol.mjs:148-150`).
  - Met `--ja`: `git read-tree -u --reset <doel>` en één commit met een vaste tekst; de geschiedenis blijft (`uitrol.mjs:94-97`).
  - Daarna één regel in `logs/uitrol.log` met tijd en de drie commits, dan de herstart van UIT-08 (`uitrol.mjs:152-153`).
  - De database wordt niet geraakt (`uitrol.mjs:150`).
- **Gegevens:** geen tabellen; `logs/laatste-goed.txt`, `logs/uitrol.log`, de git-repo.
- **Toets:** `uitrol-toets.mjs:46` (`doelVan`), `uitrol-toets.mjs:58` (terugrollen op een wegwerprepo), `uitrol-toets.mjs:84` (een commit van een andere tak weigert).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `rolTerug` | `uitrol.mjs:86` |
| `doelVan` | `uitrol.mjs:80` |
| De opdracht `terugrollen` in `main` | `uitrol.mjs:142-154` |
