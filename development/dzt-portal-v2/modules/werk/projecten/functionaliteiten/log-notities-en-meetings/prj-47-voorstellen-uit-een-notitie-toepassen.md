# PRJ-47 Voorstellen uit een notitie toepassen

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de voorstellen bij een verwerkte notitie staan aangevinkt; Toepassen voert de gekozen uit via de gewone routes: een veld bij een apparaat in de documentatie, een nieuwe taak, een status (met deadline) van een taak, of een opmerking bij een taak. Wat lukte wordt als verwerkt gemarkeerd.
- **Stand in v1:** aan achter de vlag `werk`; alleen met verbinding (`werk/scherm.js:4006`).
- **Wie:** wie de notitie mag zien (`werk/projectnotitie.mjs:151`); elke uitvoering keurt de route zelf (een partner mag bijvoorbeeld geen deadline zetten, `werk/scherm.js:4026-4028`).
- **Schermen:** Werk, Documentatie, Notitie: per notitie de lijst voorstellen met vinkjes en de knop Toepassen (n) (`werk/scherm.js:4000-4060`).
- **Routes, functie of taak:** in het scherm `PUT /api/projectdocrij/:id` (module Project-documenten), `POST /api/werkprojecten/:id/stappen`, `PUT /api/projectstappen/:id`, `POST /api/projectstappen/:id/opmerkingen` (`werk/scherm.js:4012-4029`); daarna `POST /api/projectnotitie/:id/verwerkt` (`werk/projectnotitie.mjs:149-157`, `werk/scherm.js:4033`).
- **Regels:**
  - Een nieuwe taak komt in de eerste fase die niet af is; de omschrijving noemt de notitie of de meeting waaruit hij komt (`werk/scherm.js:4009`, `werk/scherm.js:4017-4019`). De taak telt als verwerkt zodra hij bestaat (`werk/scherm.js:4018`).
  - Een instructie of notitie bij een apparaat wordt aan de bestaande tekst vastgeplakt (`werk/scherm.js:4014`).
  - Een status op een taak die intussen klaar is, wordt niet teruggezet (`werk/scherm.js:4024`).
  - `verwerkt`: alleen indexen van voorstellen van deze notitie; ze worden samengevoegd zonder dubbelen (`werk/projectnotitie.mjs:152-154`). Audit `projectnotitie.verwerkt` (`werk/projectnotitie.mjs:155`).
- **Gegevens:** schrijft `projectnotitie.verwerkt`, `audit_event`; via de andere routes `projectdoc`, `projectstap`, `projectstap_opmerking`.
- **Toets:** `werk/toets-projectdoc.mjs:408`, `werk/toets-projectdoc.mjs:514`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/projectnotitie/:id/verwerkt'` | `werk/projectnotitie.mjs:149` |
| `toepassen` in `notitieKaart` | `werk/scherm.js:4003` |
