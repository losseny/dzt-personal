# PRJ-41 Projecten die aandacht vragen

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een lijst van hooguit vijf lopende projecten met de kleur rood of oranje, rood eerst, dan op dagen tot de uitvoering, met het totaal erbij. De eigenaar ziet alle projecten; een collega alleen waar hij leider of uitvoerder is.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projectauto.mjs:363`).
- **Wie:** `werk.gebruiken`, geen agent, stagiair, partner of marketing (`werk/projectauto.mjs:361-363`).
- **Schermen:** niet in Werk; het portaal (Home) en het dashboard per onderdeel lezen de route (`portaal/portaal.js:196-201`, `sectie/sectie.mjs:67`; zie [koppelingen](../../koppelingen.md)).
- **Routes, functie of taak:** `GET /api/projectaandacht` (`werk/projectauto.mjs:366-377`).
- **Regels:** projecten die actief zijn, niet afgerond, niet on hold, geen demo, met een leider of een fase (`werk/projectauto.mjs:371`); alles voor de eigenaar op e-mailadres, anders leider of uitvoerder (`werk/projectauto.mjs:368`, `werk/projectauto.mjs:372`); groen valt weg; hooguit `HOME_MAX` = 5 (`werk/projectauto.mjs:20`, `werk/projectauto.mjs:374-376`).
- **Gegevens:** leest `project`, `klant`, `gebruiker` en via `standenVan` `projectfase`, `projectstap`, `project_auto`, `licentie`.
- **Toets:** `werk/toets-projectauto.mjs:83-87`; `sectie/toets.mjs:17`; `portaal/toets.mjs:511`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/projectaandacht'`, `HOME_MAX`, `KLEUR_RANG` | `werk/projectauto.mjs:366`, `werk/projectauto.mjs:20`, `werk/projectauto.mjs:205` |
