# PDO-26 Plekken: lijst en samenvatting

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** documentatie per plek (een deur, een camerapositie, een rack) met een totaalstatus en een volgende stap; bovenaan de tellingen per status, daaronder per dek één regel per plek, uit te klappen naar kenmerken en apparaten.
- **Stand in v1:** achter de vlag `projectdoc.punten`, die uit begint (`werk/projectdoc.mjs:106`, `werk/projectdoc.mjs:266`, `migraties/1420-projectdoc-punten.sql:37-39`). Zonder de vlag geeft de route geen plekken en het scherm geen tegels. `[gecontroleerd]`.
- **Wie:** het team en de partner van het project (`werk/projectdoc.mjs:172-173`).
- **Schermen:** Werk `#doc/<project>` tegel Plekken en `#doc/<project>/plekken` (`werk/scherm.js:2395-2399`, `werk/scherm.js:2426-2427`); `plekkenBlok` met chips per status en zoeken, ook in kenmerken en de apparaten van de plek (`werk/scherm.js:2506-2545`). Een sectie-PDF van de plekken (`werk/scherm.js:2398`, PDO-40).
- **Routes, functie of taak:** het deel `punten`, `samenvatting` en `punt_statussen` van `GET /api/projectdoc/:id` (`werk/projectdoc.mjs:266`, `werk/projectdoc.mjs:275`); `puntSamenvatting` (`werk/projectdoc.mjs:136-139`).
- **Regels:** vijf statussen: storing, gedegradeerd, checken, ok, nvt (`werk/projectdoc.mjs:107`). De samenvatting telt per status, het totaal en het aantal plekken met een volgende stap; ze wordt niet opgeslagen (`werk/projectdoc.mjs:135-139`). Een apparaat hangt aan een plek via `projectdoc.punt_id` (`migraties/1420-projectdoc-punten.sql:21`).
- **Gegevens:** leest `projectdoc_punt`, `projectdoc`.
- **Toets:** `werk/toets-projectdoc.mjs:567`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `PUNT_VLAG`, `PUNT_STATUSSEN`, `puntSamenvatting`, `plekkenBlok` | `werk/projectdoc.mjs:106`, `werk/projectdoc.mjs:107`, `werk/projectdoc.mjs:136`, `werk/scherm.js:2506` |
