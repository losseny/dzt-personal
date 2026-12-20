# GEH-01 Een geheim versleuteld bewaren

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het systeem bewaart een geheim onder een naam, versleuteld met Windows DPAPI, als bestand op de server.
- **Stand in v1:** aan.
- **Wie:** geen recht in de code; elke code op de server die `zetGeheim` aanroept (de sleutelscripts van deze module en scripts van andere modules, zie [koppelingen](../koppelingen.md)). Het bestand hoort bij het Windows-account op die machine (commentaar `geheimen.mjs:5`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** de functie `zetGeheim(n, waarde)` (`geheimen.mjs:39-52`).
- **Regels:** De naam krijgt `uren-` ervoor, gaat naar kleine letters en moet passen op `^[a-z0-9][a-z0-9-]{0,63}$`; anders een fout `ongeldige geheimnaam` (`geheimen.mjs:17-21`). Een waarde die geen tekst is of leeg is geeft `{ ok: false, reden: 'geen waarde opgegeven' }` (`geheimen.mjs:40`). De map wordt zo nodig gemaakt (`geheimen.mjs:42`). De waarde gaat via stdin naar `powershell.exe` en nooit op de opdrachtregel (`geheimen.mjs:3`, `geheimen.mjs:34`, `geheimen.mjs:43-44`). PowerShell start met `-NoProfile`, `-NonInteractive`, `-ExecutionPolicy Bypass`, verborgen venster en een timeout van 30.000 ms (`geheimen.mjs:27`); wat op stderr komt wordt weggegooid (`geheimen.mjs:30`). Een code ongelijk aan 0 of lege uitvoer geeft `versleutelen mislukte (code …)` (`geheimen.mjs:45`). Het resultaat gaat eerst naar een tijdelijk bestand en wordt daarna hernoemd (`geheimen.mjs:46-49`). De waarde in het geheugen van het proces voor dat pad wordt gewist (`geheimen.mjs:50`). Het antwoord is `{ ok: true, lengte }` zonder de waarde (`geheimen.mjs:51`).
- **Gegevens:** Bestanden `uren-<naam>.dpapi` in de map `ketting\geheimen` onder `%LOCALAPPDATA%` (`geheimen.mjs:15`, `geheimen.mjs:18-20`); geen tabel.
- **Toets:** de zelftoets `node geheimen.mjs --toets` (`geheimen.mjs:90-108`); die staat niet in `package.json` en dus niet in de keten.
- **Zekerheid:** `[gecontroleerd]`. Dat de versleuteling DPAPI met CurrentUser is, staat in het commentaar (`geheimen.mjs:1`) en volgt uit `ConvertFrom-SecureString` zonder sleutel (`geheimen.mjs:44`); niet op een Windows-machine nagegaan.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bestand`, `powershell`, `zetGeheim` | `geheimen.mjs:17`, `geheimen.mjs:24`, `geheimen.mjs:39` |
