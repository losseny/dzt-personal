# SVC-31 Heropenen bij een klantmail

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een nieuw klantbericht op een ticket dat op Klaar staat, zet dat ticket terug op Te doen.
- **Stand in v1:** achter de flag `werk.intake.heropen`, beginwaarde false (`migraties/1186-overdracht-leider-heropen.sql:8-10`). Uit: het bericht komt bij het ticket en de status blijft (`werk/support.mjs:203`, `werk/support.mjs:212`). Het commentaar zegt dat de eigenaar de regel nog moet bevestigen (`werk/support.mjs:9-10`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de intake.
- **Schermen:** het werklog toont "heropend door een nieuwe klantmail" (`werk/scherm.js:1379`).
- **Routes, functie of taak:** `heropen` (`werk/support.mjs:242-248`), aangeroepen uit `intakeRonde` (`werk/support.mjs:227`).
- **Regels:** alleen bij een inkomend bericht op een ticket op Klaar (`werk/support.mjs:163`). Vers gelezen en vergrendeld; alleen als het nog Klaar is (`werk/support.mjs:243-244`). Alleen status Te doen en `wacht_op` leeg, `row_version + 1`, een gebeurtenis en audit `werkitem.heropend` (`werk/support.mjs:245-247`). Nooit vanaf Geannuleerd of Dubbel (alleen `klaar` telt, `werk/support.mjs:163`).
- **Gegevens:** schrijft `werkitem`, `werkbericht`, `audit_event`.
- **Toets:** `werk/toets-a.mjs` (heropenen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `heropen`, `HEROPEN` | `werk/support.mjs:242`, `werk/support.mjs:31` |
