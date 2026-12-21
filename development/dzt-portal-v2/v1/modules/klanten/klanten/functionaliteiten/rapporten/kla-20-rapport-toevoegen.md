# KLA-20 Rapport toevoegen

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een PDF bij een klant zetten, eventueel bij een locatie, met soort (Health Check, Rapport of Overig), titel, datum en zicht. Uit de bestandsnaam komt een voorstel voor soort, titel en datum.
- **Stand in v1:** aan, zonder flag (`klanten/documenten.mjs:60-78`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`cc.eigenaar` en het adres van `EIGENAAR`), ook via zijn lokale koppeling (`klanten/documenten.mjs:49-50`, `klanten/documenten.mjs:61`).
- **Schermen:** Command `#klant/<id>`, knop + Rapport per klant en per eindklant (`app.js:9095`, `app.js:9098`, `app.js:9152`), venster `rapportVenster` (`app.js:8811-8837`). De lokale koppeling `rapport_opslaan` in twee stappen: eerst een voorstel, pas na zijn ja opslaan (`mcp.mjs:215-247`).
- **Routes, functie of taak:** `POST /api/documenten` (`klanten/documenten.mjs:60`), `voorstelUit` (`klanten/documenten.mjs:19-25`), `pdfUit` (`klanten/documenten.mjs:28-33`).
- **Regels:** `klant_id` nodig; soort `health-check`, `rapport` of `overig`; titel tot 200 tekens; datum als JJJJ-MM-DD; bron `upload` of `mcp`; zicht `openbaar`, `intern` of `vertrouwelijk`, standaard `intern` (`klanten/documenten.mjs:62-68`, `klanten/documenten.mjs:75`); de PDF als base64 die met `JVBERi0` begint, hooguit 10 MB (`klanten/documenten.mjs:16`, `klanten/documenten.mjs:28-33`); het verzoek mag hooguit 14500000 bytes zijn (`server.mjs:1621`); de klant bestaat en het project hoort bij die klant (`klanten/documenten.mjs:70-71`); dezelfde PDF (sha256) bij dezelfde klant geeft het bestaande id met `bestond: true` (`klanten/documenten.mjs:72-73`, `migraties/1021-klant-document.sql:19`); een trigger zet het zicht op `openbaar` bij bron `care`, `oplevering`, `pakbon` of `voortgang` (`migraties/1430-klantstand-en-zicht.sql:13-19`). Audit `document.opgeslagen` met klant, soort en grootte (`klanten/documenten.mjs:76`). Het voorstel uit de bestandsnaam: het vaste patroon van een Health Check geeft soort, titel en datum; anders "rapport" bij rapport, report of check (niet checklist) (`klanten/documenten.mjs:19-25`); het scherm heeft een eigen kopie van die regel, zonder de uitzondering voor checklist (`app.js:8806-8810`).
- **Gegevens:** schrijft `klant_document` (`migraties/1021-klant-document.sql:7-20`), `audit_event`; leest `klant`, `project`.
- **Toets:** `klanten/toets-documenten.mjs:6-15` (voorstel), `klanten/toets-documenten.mjs:77`, `klanten/toets-documenten.mjs:85`, `klanten/toets-documenten.mjs:101`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/documenten'`, `voorstelUit`, `pdfUit` | `klanten/documenten.mjs:60`, `klanten/documenten.mjs:19`, `klanten/documenten.mjs:28` |
| `rapportVenster`, `rapportVoorstel` | `app.js:8811`, `app.js:8806` |
| `rapport_opslaan` | `mcp.mjs:216` |
