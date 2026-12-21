# PDO-30 Tekeningen toevoegen, openen en weghalen

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een afbeelding van een dekplan of plattegrond bij een project zetten, met een naam en een dek; openen en weghalen.
- **Stand in v1:** aan (`werk/projectdoc.mjs:526-555`, `werk/projectdoc.mjs:587-595`). `[gecontroleerd]`.
- **Wie:** toevoegen, lijst en openen: het team en de partner van het project (`werk/projectdoc.mjs:528`, `werk/projectdoc.mjs:535`, `werk/projectdoc.mjs:552`, `server.mjs:343`). Weghalen: alleen de eigenaar (`werk/projectdoc.mjs:591`).
- **Schermen:** Werk `#doc/<project>/live`: tab per tekening, knop + Tekening (`tekeningBlad`, `werk/scherm.js:2962-2964`, `werk/scherm.js:3013-3023`), knop Tekening weghalen met `cc.eigenaar` (`werk/scherm.js:2995-2996`). Het scherm verkleint tot hooguit 3200 px (`werk/scherm.js:3020`).
- **Routes, functie of taak:** `GET /api/projectdoctekeningen/:id` (`werk/projectdoc.mjs:527`), `POST /api/projectdoctekeningen/:id` (`werk/projectdoc.mjs:534`), `GET /api/projectdoctekening/:id` (`werk/projectdoc.mjs:550`), `DELETE /api/projectdoctekening/:id` (`werk/projectdoc.mjs:587`).
- **Regels:** naam 1 tot 120 tekens, dek hooguit 80 (`werk/projectdoc.mjs:538-539`); JPEG, PNG of WebP op de eerste bytes, hooguit 6.000.000 bytes (`werk/projectdoc.mjs:540-543`); hooguit `MAX_TEKENINGEN` (20) per project (`werk/projectdoc.mjs:23`, `werk/projectdoc.mjs:544`). Het verzoek mag hooguit 9.000.000 bytes zijn (`server.mjs:1621`). De lijst geeft per tekening de stippen, zonder het beeld (`werk/projectdoc.mjs:526-531`). Openen met cache `private, max-age=86400` (`werk/projectdoc.mjs:554`). Weghalen neemt de stippen mee (`migraties/1145-projectdoc-tekening.sql:18`). Audit `projectdoc.tekening` en `projectdoc.tekeningweg` (`werk/projectdoc.mjs:547`, `werk/projectdoc.mjs:593`).
- **Gegevens:** schrijft en leest `projectdoc_tekening`, `projectdoc_pin`.
- **Toets:** `werk/toets-projectdoc.mjs:364`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| de vier routes, `MAX_TEKENINGEN`, `tekeningBlad` | `werk/projectdoc.mjs:527`, `werk/projectdoc.mjs:23`, `werk/scherm.js:3013` |
