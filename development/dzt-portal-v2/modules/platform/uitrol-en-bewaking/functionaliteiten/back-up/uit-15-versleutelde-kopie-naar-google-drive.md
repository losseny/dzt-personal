# UIT-15 Versleutelde kopie naar Google Drive

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na elke geslaagde dump gaat een versleutelde kopie van `dzt_uren.dump` naar een map in Google Drive, met dag en tijd in de naam. Daarna ruimt de code oude kopieën op Drive op.
- **Stand in v1:** aan als de wachtwoordzin en de Drive-aanmelding in de geheimenstore staan; anders `niet ingericht` in de uitkomst. Of dat in productie zo is: `[onbekend]`.
- **Wie:** geen gebruiker; deel van elke back-up.
- **Schermen:** geen eigen scherm; de uitkomst staat in Instellingen › Achtergrond (UIT-20).
- **Routes, functie of taak:** geen route; `naarDrive` (`backup.mjs:185-202`), `versleutelBestand` (`backup.mjs:86-93`), `uploadVersleuteld` (`backup.mjs:95-102`).
- **Regels:**
  - Zonder Drive-object: `overgeslagen`. Zonder wachtwoordzin (plek `backup-zin`) of zonder Drive-token: `niet ingericht (...)`; dat telt niet als fout (`backup.mjs:186-191`, `backup.mjs:47-49`).
  - De naam op Drive is `dzt_uren-<dag>-<uumm>.dump.enc` (`backup.mjs:193`).
  - Formaat: de tekens `DZTU1`, 16 bytes zout, 12 bytes iv, 16 bytes tag, dan AES-256-GCM over de dump; de sleutel komt met scrypt uit de wachtwoordzin (`backup.mjs:72`, `backup.mjs:75-76`).
  - Versleutelen gaat van bestand naar bestand in stukken, via een tijdelijke map die daarna weggaat; de tag wordt na het laatste stuk op zijn plek geschreven (`backup.mjs:86-102`).
  - Na de upload: `drive.ruimOp`. Mislukt het opruimen, dan telt de kopie toch als gelukt met "opruimen mislukt" in de uitkomst (`backup.mjs:194-198`). Wat op Drive blijft, bepaalt `teWeg` in `drive.mjs:161` (module geheimen-en-koppelingen).
  - Een fout geeft `fout: ...` (hooguit 160 tekens) in `laatste.json`; de lokale back-up blijft geldig, maar de taak meldt `mislukt` en probeert het na een uur opnieuw (`backup.mjs:199-201`, `server.mjs:2405`, `backup.mjs:46`).
- **Gegevens:** geen tabellen; een bestand op Google Drive.
- **Toets:** `backup.mjs:344-367` (versleutelen en ontsleutelen, verkeerde zin, beschadigd bestand); `toets.mjs:1511` met een nep-Drive, en `toets.mjs:1560` (een Drive-fout).
- **Zekerheid:** `[gecontroleerd]`; `drive.mjs` is alleen op de namen van de functies bekeken.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `naarDrive` | `backup.mjs:185` |
| `versleutel`, `versleutelBestand`, `sleutelUit`, `MAGIE` | `backup.mjs:77`, `backup.mjs:86`, `backup.mjs:76`, `backup.mjs:75` |
| `toegang`, `zorgVoorMap`, `upload`, `ruimOp`, `teWeg` | `drive.mjs:63`, `drive.mjs:91`, `drive.mjs:101`, `drive.mjs:175`, `drive.mjs:161` |
