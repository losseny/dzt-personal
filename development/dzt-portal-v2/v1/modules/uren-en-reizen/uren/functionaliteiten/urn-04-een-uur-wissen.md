# URN-04 Een uur wissen

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een regel verwijderen; de rit die de Uren-app bij dat uur schreef gaat mee weg.
- **Stand in v1:** aan; geen flag in de code van de route (`server.mjs:721-731`). De knop in Command hoort bij het scherm `#uren`, dat is doorgestuurd (`app.js:121`, `app.js:389-390`, `app.js:129-143`; zie URN-45). `[gecontroleerd]`.
- **Wie:** als bij URN-03.
- **Schermen:** Command (knop Wissen of Ongedaan, `app.js:1090-1093`); de Uren-app via URN-29.
- **Routes, functie of taak:** `DELETE /api/uren/:id?row_version=` (`server.mjs:721-731`).
- **Regels:** `row_version` verplicht en gelijk (`server.mjs:722-725`); niet vergrendeld en week open (`uren.mjs:102-108`). De rit met `agenda_id = 'uur:<id>'` van dezelfde medewerker wordt gewist (`server.mjs:727-728`). De koppelingen aan taak of ticket vervallen via de database (`migraties/1520-uren-per-taak.sql:7`, `migraties/1020-werk.sql:92`); `uur_assistent.uur_id` en `uur.reis_van` worden leeg (`migraties/029-uren-assistent.sql:12`, `migraties/1185-reisrij.sql:11`). Audit `uur.gewist` (`server.mjs:729`).
- **Gegevens:** schrijft `uur`, `rit`.
- **Toets:** `urenapp/toets.mjs:389`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'DELETE /api/uren/:id'` | `server.mjs:721` |
