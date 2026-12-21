# GEH-02 Een geheim lezen

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het systeem geeft de waarde van een geheim terug aan code op de server, of `null` als het er niet is of niet te ontsleutelen valt.
- **Stand in v1:** aan.
- **Wie:** geen recht in de code; elke code op de server die `leesGeheim` aanroept. De importerende bestanden staan in [koppelingen](../koppelingen.md).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** de functie `leesGeheim(n)` (`geheimen.mjs:59-74`).
- **Regels:** Bestaat het bestand niet: `null` (`geheimen.mjs:61`). Staat de waarde in het geheugen van het proces met dezelfde wijzigingstijd van het bestand en is de termijn niet voorbij: die waarde zonder PowerShell (`geheimen.mjs:62-63`). De termijn is `GEHEUGEN_MS`, 5 minuten (`geheimen.mjs:55`). Een leeg bestand geeft `null` (`geheimen.mjs:65`). De versleutelde tekst gaat via stdin naar PowerShell; een code ongelijk aan 0 geeft `null` (`geheimen.mjs:66-69`). Eén regeleinde aan het eind gaat eraf; een lege waarde geeft `null` (`geheimen.mjs:70-71`). De waarde komt met wijzigingstijd en eindtijd in het geheugen (`geheimen.mjs:72`). De naam volgt dezelfde keuring als bij bewaren (`geheimen.mjs:17-21`).
- **Gegevens:** Bestanden `uren-<naam>.dpapi` in de map `ketting\geheimen` onder `%LOCALAPPDATA%` (`geheimen.mjs:15`, `geheimen.mjs:18-20`); geen tabel.
- **Toets:** de zelftoets `node geheimen.mjs --toets` (`geheimen.mjs:90-108`); die staat niet in `package.json` en dus niet in de keten.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesGeheim`, `GEHEUGEN_MS`, `geheugen` | `geheimen.mjs:59`, `geheimen.mjs:55`, `geheimen.mjs:56` |
