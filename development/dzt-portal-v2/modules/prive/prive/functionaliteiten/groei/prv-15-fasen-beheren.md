# PRV-15 Groei: fasen beheren

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een fase toevoegen, de naam, het doel of het plaatje wijzigen, een plaats omhoog of omlaag schuiven of een lege fase weghalen.
- **Stand in v1:** achter de flag `cc.groei` (false, `migraties/605-groei.sql:74`).
- **Wie:** de eigenaar.
- **Schermen:** Command `#groei`: Bewerk, omhoog en omlaag per fase (`app.js:9791-9793`); een nieuwe fase onderaan (`app.js:9804`);
  het venster Nieuwe fase of Fase bewerken met Weghalen (`grFaseVenster`, `app.js:9401-9425`).
- **Routes, functie of taak:** `POST /api/groei` met `{ fase }` (`groei/routes.mjs:145-151`), `{ faseWijzig }` (`groei/routes.mjs:152-173`)
  of `{ faseWeg }` (`groei/routes.mjs:174-181`); `faseVelden` (`groei/routes.mjs:54-60`).
- **Regels:**
  - Naam 1 tot 80 tekens, doel hooguit 300, plaatje uit `BEELDEN` (`groei/routes.mjs:56-58`, `groei/start.mjs:11`); zonder plaatje
    `kompas` (`groei/routes.mjs:149`).
  - Wijzigen vraagt id en `row_version`; verouderd = 409 (`groei/routes.mjs:153-155`); alleen `naam`, `doel`, `beeld` en `richting`
    (`groei/routes.mjs:157`).
  - Schuiven met `richting` -1 of 1 nummert alle fasen opnieuw (`groei/routes.mjs:162-169`).
  - Weghalen alleen zonder stappen, anders 409 (`groei/routes.mjs:177-178`).
- **Gegevens:** schrijft `personal_groei.fase`; leest `personal_groei.stap`.
- **Toets:** `groei/toets.mjs:317`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `faseVelden`, `faseVan` | `groei/routes.mjs:54`, `groei/routes.mjs:77` |
| `case 'fase'`, `'faseWijzig'`, `'faseWeg'` | `groei/routes.mjs:145`, `152`, `174` |
| `grFaseVenster` | `app.js:9401` |
