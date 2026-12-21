# PUI-02 De bron van Voortgang instellen

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de beheerder koppelt een Google Sheet met tabblad, kiest een ontvanger voor het mailvoorstel, de taal en of er elke dag een status komt.
- **Stand in v1:** achter de flag `voortgang` (true). `[gecontroleerd]`.
- **Wie:** de eigenaar of de projectleider (`voortgang/routes.mjs:165`, `voortgang/routes.mjs:146-147`).
- **Schermen:** knop Instellen of Sheet koppelen in het vak Voortgang, met het formulier `voortgangInstellen` (`werk/scherm.js:3696`, `werk/scherm.js:3713-3727`). Met plekken in Documentatie vraagt het formulier geen sheet (`werk/scherm.js:3720-3722`).
- **Routes, functie of taak:** `PUT /api/voortgang/:id/bron` (`voortgang/routes.mjs:162-183`).
- **Regels:**
  - De Drive-link moet een sheet- of bestandslink of een los id zijn (`voortgang/voortgang.mjs:126-129`); zonder link mag het alleen als het project plekken in Documentatie heeft (`voortgang/routes.mjs:167-168`).
  - Met een link is een tabblad van hooguit 100 tekens verplicht (`voortgang/routes.mjs:169-170`).
  - Taal `nl` of `en`, standaard `en`; dagstatus aan of uit, standaard uit (`voortgang/routes.mjs:171-172`, `voortgang/routes.mjs:180`).
  - De ontvanger moet een contactpersoon met e-mailadres zijn van de klant van het project of van zijn integrator (`via_klant_id`); vrije invoer geeft 400 (`voortgang/routes.mjs:173-175`, `voortgang/routes.mjs:57-59`). De naam komt uit het contact (`voortgang/routes.mjs:176`).
  - Een vorige fout blijft alleen staan als sheet en tabblad gelijk blijven (`voortgang/routes.mjs:179`).
  - Audit `voortgang.bron` met dagstatus en of er een ontvanger is (`voortgang/routes.mjs:181`).
- **Gegevens:** schrijft `voortgang_bron`; leest `klant_contact`, `projectdoc_punt`, `project`.
- **Toets:** `voortgang/toets.mjs:112`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/voortgang/:id/bron'`, `contactenVan`, `driveId` | `voortgang/routes.mjs:162`, `voortgang/routes.mjs:57`, `voortgang/voortgang.mjs:126` |
| `voortgangInstellen` | `werk/scherm.js:3713` |
