# SCH-22 Link naar het portaal op de oude adressen

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de adressen `learning.`, `uren.`, `service.` en `projecten.dztechnologies.dev` staat bovenin het menu een link naar dezelfde module in het portaal.
- **Stand in v1:** aan; geen flag; alleen op die vier hosts of met `localStorage` `dzt-oudadres` als nagebootste host (`dzt-schil.js:1301-1304`). `[gecontroleerd]`.
- **Wie:** iedereen met een rol, behalve de rollen partner, marketing, klant en kantoorscherm (`dzt-schil.js:1316`).
- **Schermen:** direct onder de merkkop in de zijbalk en de lade (`dzt-schil.js:1308`, `dzt-schil.js:1312`).
- **Routes, functie of taak:** `GET /api/ik` (`dzt-schil.js:1315`). Het blok op `dzt-schil.js:1300-1320`.
- **Regels:** het doel is `https://portal.dztechnologies.dev` met `/learning`, `/urenapp` of `/werk` en de hash van dit moment; bij de klik wordt de hash opnieuw gelezen (`dzt-schil.js:1303`, `dzt-schil.js:1310-1311`). De link wordt ten hoogste één keer per kop gezet (`dzt-schil.js:1309`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden die dit blok uitvoert (gezocht op `naar-portaal`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `DOEL`, `zet` | `dzt-schil.js:1303`, `dzt-schil.js:1306` |
