# URN-03 Een uur wijzigen

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een bestaande regel aanpassen (medewerker, project, taak, datum, duur, notitie, kwalificatie, taakkoppeling).
- **Stand in v1:** aan voor de route; geen flag in de code van de route (`server.mjs:708-720`). Het enige scherm, het venster Uren bijwerken, hoort bij Command `#uren`, dat is doorgestuurd (`app.js:121`, `app.js:389-390`, `app.js:129-143`; zie URN-45). `[gecontroleerd]`.
- **Wie:** als bij URN-02; een regel van een ander die je niet mag wijzigen geeft 404.
- **Schermen:** Command (venster Uren bijwerken, `app.js:1070`). De Uren-app gebruikt deze route niet (zie URN-28).
- **Routes, functie of taak:** `PUT /api/uren/:id` (`server.mjs:708-720`).
- **Regels:** `row_version` is verplicht en moet gelijk zijn aan de opgeslagen versie, anders 409 (`server.mjs:709-711`). De regel mag niet vergrendeld zijn en de week van de oude datum moet open zijn (`wijzigbaarUur`, `uren.mjs:102-108`); daarna geldt de hele keuring van URN-02 voor de nieuwe waarden, waarbij de regel zelf niet meetelt voor het dagtotaal (`server.mjs:712`, `uren.mjs:63`). Met `koppel` in het verzoek wordt de taak zo gezet; zonder blijft hij staan, behalve een projecttaak van een ander project (`server.mjs:715-717`). Audit `uur.gewijzigd` (`server.mjs:718`).
- **Gegevens:** schrijft `uur`, `projectstap_uur`, `werk_uur`.
- **Toets:** `toets.mjs:453` (DATA-004 in de kop van het blok).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/uren/:id'`, `wijzigbaarUur` | `server.mjs:708`, `uren.mjs:102` |
