# PDO-32 Live overzicht uit de monitoring

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een overzicht van alle apparaten per dek als gekleurde stip, of een tekening met de stippen erop; de kleur komt uit de monitoring en het scherm ververst elke minuut.
- **Stand in v1:** aan; alleen een scherm (`werk/scherm.js:2945-3011`). `[gecontroleerd]`.
- **Wie:** wie de documentatie mag lezen; een partner ziet de stand van de documentatie in plaats van de monitoring (`werk/scherm.js:2938-2942`, `werk/scherm.js:3005-3010`).
- **Schermen:** Werk `#doc/<project>/live` (`werk/scherm.js:5005`); knop Live op het oude scherm (`werk/scherm.js:2381`) en de tegel "Tekeningen en live" (`werk/scherm.js:2433`).
- **Routes, functie of taak:** `GET /api/projectdoc/:id` en `GET /api/projectdoctekeningen/:id` (`werk/scherm.js:2950`).
- **Regels:** rood = gemeld in de laatste 24 uur, blauw = niet bekend in de monitoring, geel = storingen in 30 dagen, groen = geen melding (`werk/scherm.js:2940-2942`). De dekken van boven naar beneden, omgekeerd aan de volgorde in de documentatie (`werk/scherm.js:2965-2967`). Elke 60000 ms opnieuw, niet tijdens het plaatsen, niet in een tab die niet in beeld is en niet met een open venster (`werk/scherm.js:2955-2958`). De kleur wordt nergens opgeslagen (`migraties/1145-projectdoc-tekening.sql:3-4`).
- **Gegevens:** leest zoals PDO-10 en PDO-30.
- **Toets:** geen toets van het scherm gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `docLive`, `docKleur` | `werk/scherm.js:2948`, `werk/scherm.js:2940` |
