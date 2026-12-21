# PUI-04 De items uit Documentatie in plaats van de sheet

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** heeft een project plekken in Documentatie, dan zijn die plekken de items van Voortgang en wordt de sheet niet meer gelezen.
- **Stand in v1:** achter de flag `voortgang` (true); geldt vanzelf zodra er een plek is (`voortgang/routes.mjs:41-53`). `[gecontroleerd]`.
- **Wie:** iedereen die Voortgang leest (PUI-01) en Mijn DZT (PUI-07).
- **Schermen:** het vak Voortgang zegt dat de bron Documentatie is (`werk/scherm.js:3701`).
- **Routes, functie of taak:** `rijenVan` (`voortgang/routes.mjs:41-54`), gebruikt door alle routes van Voortgang, de dagronde en `klantportaal/routes.mjs:365`.
- **Regels:**
  - Sleutel is `nr` of het id, groep is `dek` of `plek` (`voortgang/routes.mjs:43`).
  - De stand komt uit de status van de plek: `ok` en `nvt` gelijk, `gedegradeerd` wordt bezig, `storing` en `checken` worden open; de diagnose is een vaste Engelse tekst per status; de actie is `volgende_stap` (`voortgang/routes.mjs:39-40`, `voortgang/routes.mjs:47-48`).
  - Zonder plekken komen de items uit `voortgang_rij` met `in_bron` (`voortgang/routes.mjs:50-52`).
  - Bijwerken uit de sheet geeft dan 409 (`voortgang/routes.mjs:188`); de dagronde leest dan geen sheet (`voortgang/routes.mjs:225-230`).
- **Gegevens:** leest `projectdoc_punt`, `voortgang_rij`.
- **Toets:** `voortgang/toets.mjs:184`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `rijenVan`, `STAND_PUNT`, `DIAG_PUNT` | `voortgang/routes.mjs:41`, `voortgang/routes.mjs:39`, `voortgang/routes.mjs:40` |
