# PDO-21 Het apparaatprofiel

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een eigen pagina per apparaat: modelfoto, identiteit, netwerk (IP, MAC, firmware, gezien door Neryx, login, wachtwoord), plek, bekabeling, betrouwbaarheid, software, notitie, storingen, vervangingen, foto's en installatie-instructie.
- **Stand in v1:** aan; alleen een scherm dat routes van andere functionaliteiten gebruikt (`werk/scherm.js:3028-3135`). `[gecontroleerd]`.
- **Wie:** wie de documentatie mag lezen (PDO-10); een partner ziet geen storingen, geen monitoringkleur, geen software en kan geen modelfoto of kabel toevoegen (`werk/scherm.js:3031`, `werk/scherm.js:3040`, `werk/scherm.js:3108`, `werk/scherm.js:3119`, `werk/scherm.js:3123`).
- **Schermen:** Werk `#doc/<project>/<regel>` (`werk/scherm.js:5005`).
- **Routes, functie of taak:** `GET /api/projectdoc/:id` (PDO-10), `GET /api/projectdocrij/:id/storingen` (PDO-20), `GET/PUT /api/projectdocmodel/:id` (PDO-19), `POST /api/projectdocrij/:id/wachtwoord` (PDO-14), `PUT /api/projectdocrij/:id` voor de instructie (PDO-12), `POST /api/projectdocrij/:id/vervang` (PDO-16), de foto's (PDO-18), de kabels (PDO-34). Het paneel Software roept `/api/projectdocsoftware/:id` aan; dat hoort bij een andere module (`werk/scherm.js:1440-1448`, zie [koppelingen](../../koppelingen.md)).
- **Regels:** de installatie-instructie hooguit 4000 tekens; een regel met - wordt een opsomming in het rapport (`werk/projectdoc.mjs:20`, `werk/scherm.js:3082`, `werk/projectdoc-rapport.mjs:16-27`). Bewerk bewaart eerst een gewijzigde instructie (`werk/scherm.js:3098-3103`). Een regel die zonder verbinding wacht, krijgt het label "wijziging wacht op verbinding" (`werk/scherm.js:3097`).
- **Gegevens:** zoals de genoemde functionaliteiten.
- **Toets:** geen toets van het scherm gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `docProfiel`, `paneel` | `werk/scherm.js:3028`, `werk/scherm.js:3055` |
