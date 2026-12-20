# GEH-16 Oude back-ups op Drive naar de prullenbak

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het systeem bepaalt welke eigen back-ups in de map mogen blijven en zet de rest in de prullenbak van Drive.
- **Stand in v1:** aan.
- **Wie:** geen recht; `backup.mjs:196` roept `ruimOp` aan (module uitrol-en-bewaking).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `teWeg(bestanden, nu, { uren, dagen })` (`drive.mjs:161-172`), `ruimOp(token, mapId, opties)` (`drive.mjs:175-179`), `eigenBestanden` (`drive.mjs:150-154`), `naarPrullenbak` (`drive.mjs:181-185`).
- **Regels:** Alleen bestanden in de map waarvan de naam past op het patroon `EIGEN` tellen mee, nieuwste eerst (`drive.mjs:149-154`). Een tweede bestand met dezelfde naam gaat weg (`drive.mjs:165`). Alles jonger dan `uren` uur blijft; standaard 48 (`drive.mjs:161`, `drive.mjs:167`). Daarna blijft per dag het eerste bestand dat langskomt zolang het aantal dagen onder `dagen` blijft; standaard 30 (`drive.mjs:161`, `drive.mjs:168`). De dag komt uit de naam (`drive.mjs:164`). De rest krijgt `trashed: true` met `PATCH` (`drive.mjs:183`). Elk bestand wordt geprobeerd; pas daarna gooit de functie de eerste fout (`drive.mjs:180-184`). `ruimOp` geeft het aantal terug (`drive.mjs:178`). Het commentaar zegt: nooit definitief weg (`drive.mjs:174`).
- **Gegevens:** geen tabel.
- **Toets:** `toets.mjs:1512-1519` (`teWeg`), `toets.mjs:1520-1536` (`ruimOp` met nep-HTTP).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `teWeg`, `ruimOp`, `naarPrullenbak`, `EIGEN` | `drive.mjs:161`, `drive.mjs:175`, `drive.mjs:181`, `drive.mjs:149` |
