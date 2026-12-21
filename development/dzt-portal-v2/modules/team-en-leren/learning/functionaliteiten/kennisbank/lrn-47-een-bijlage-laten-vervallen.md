# LRN-47 Een bijlage laten vervallen

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar zet een bijlage op vervallen. Hij blijft te downloaden maar telt niet meer als de laatste versie in de lijst en de export.
- **Stand in v1:** achter `learning.kennis.bijlagen` `[gecontroleerd]`.
- **Wie:** alleen de eigenaar: het e-mailadres van de aanvrager gelijk aan `EIGENAAR` (`learning/kennis.mjs:499`). Hier geen controle op `cc.eigenaar`, anders dan `isFitEigenaar` (`fit/routes.mjs:17`).
- **Schermen:** onder een artikel, knop Vervallen met een browservraag (`learning.js:1221-1223`).
- **Routes, functie of taak:** `POST /api/learningkennisbijlage/:id/vervallen` (`learning/kennis.mjs:497-504`).
- **Regels:** idempotent: een al vervallen bijlage geeft ok zonder nieuwe audit; een onbekende 404 (`learning/kennis.mjs:500-503`). Audit `kennis.bijlage.vervallen` met het item (`learning/kennis.mjs:502`). De databaserol mag alleen de kolom `vervallen` wijzigen (`migraties/1415-kennis-bijlagen.sql:28`).
- **Gegevens:** schrijft `kennis_bijlage.vervallen`, `audit_event`.
- **Toets:** `learning/toets.mjs:895`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/learningkennisbijlage/:id/vervallen'` | `learning/kennis.mjs:497` |
