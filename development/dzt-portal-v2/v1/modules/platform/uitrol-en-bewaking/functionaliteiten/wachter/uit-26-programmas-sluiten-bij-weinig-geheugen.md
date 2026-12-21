# UIT-26 Programma's sluiten bij weinig geheugen

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** is het geheugen krap, of is het portaal traag met weinig geheugen vrij, dan sluit de wachter geforceerd een vaste lijst programma's op de server.
- **Stand in v1:** aan, tenzij het bestand `logs/wachter.sluiten-uit` bestaat (UIT-31).
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm; de actie staat in de mail (UIT-27) en in het log.
- **Routes, functie of taak:** geen route; `ronde` (`wachter.mjs:393-407`); `teSluiten` (`wachter.mjs:83-88`).
- **Regels:**
  - Voorwaarde: soort `krap`, of soort `traag` met minder dan 1000 MB vrij (`wachter.mjs:395`, `wachter.mjs:42`).
  - Hooguit eens per 60 minuten; de tijd van de laatste keer staat in `logs/wachter-stand.json` onder `gesloten` (`wachter.mjs:396`, `wachter.mjs:403`).
  - De lijst is `copilotapp.exe` en `chrome.exe` (`wachter.mjs:43`).
  - Alleen het hoofdproces: geen proces met `--type=` of `--headless` in de opdrachtregel, geen kind van een ander proces uit de lijst, geen proces met `node` hoger in de keten van ouders (`wachter.mjs:83-88`).
  - Sluiten gaat per proces-id met `taskkill /F /T`, nooit op naam (`wachter.mjs:401-402`).
  - De lijst van alle processen met ouder en opdrachtregel komt uit PowerShell en wordt alleen dan opgevraagd (`wachter.mjs:318-326`, `wachter.mjs:397`).
  - De actie wordt `gesloten: <naam> (<MB>)` en gaat in de meting, het log en de mail (`wachter.mjs:404-405`).
- **Gegevens:** geen tabellen; `logs/wachter-stand.json`.
- **Toets:** `wachter-toets.mjs:58` (alleen wat de gebruiker opende; nooit headless, nooit onder node, nooit een kind).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `SLUITEN`, `teSluiten` | `wachter.mjs:43`, `wachter.mjs:83` |
| `alleProcessen` | `wachter.mjs:319` |
| Het sluitblok in `ronde` | `wachter.mjs:393-407` |
