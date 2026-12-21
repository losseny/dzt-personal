# KLA-28 Vorm: de laatste vijf tickets

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de tegel Tickets vijf stippen voor de laatste vijf gesloten tickets van de klant: opgepakt binnen of buiten de reactietijd, of onbekend.
- **Stand in v1:** achter de flag `werk`, als onderdeel van KLA-27 (`klanten/team.mjs:155-158`). `[gecontroleerd]`.
- **Wie:** alleen wie alles ziet (`werk.gebruiken`), niet een stagiair (`klanten/team.mjs:155`).
- **Schermen:** portaal `/werk#klant/<id>`, tegel Tickets (`werk/scherm.js:887-891`).
- **Routes, functie of taak:** onderdeel van `GET /api/werkklant/:id` (`klanten/team.mjs:152-158`, `klanten/team.mjs:193`).
- **Regels:** tickets met status `klaar` van de klant en zijn eindklanten, nieuwste vijf op `klaar_op` (`klanten/team.mjs:155-157`); binnen als de werkminuten tussen aanmaken en oppakken onder de eerste trap van de escalatieklok liggen, de helft daarvan bij een korte reactietijd (`klanten/team.mjs:158`, `GRENS`, `KORT_SQL` en `werkMinuten` uit `werk/escalatie.mjs`); zonder `opgepakt_op` onbekend (`klanten/team.mjs:158`). Per klant, nooit per collega (`klanten/team.mjs:154`).
- **Gegevens:** leest `werkitem`.
- **Toets:** geen toets gevonden in `klanten/toets.mjs`.
- **Zekerheid:** `[gecontroleerd]`. De waarde van `GRENS` en wat `KORT_SQL` als kort telt, staat in `werk/escalatie.mjs` (niet gelezen).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `vorm` | `klanten/team.mjs:155` |
| `vijfStippen` (scherm) | `werk/scherm.js:890` |
