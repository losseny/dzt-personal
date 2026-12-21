# HAR-09 Alleen de uren van gekozen projecten

**Module:** [Harvest en overstap](../harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met `--project` gevolgd door Harvest-project-id's leest de import alleen de uren van die projecten, bijvoorbeeld de hele geschiedenis van één project met een vroege `--van`.
- **Stand in v1:** aan, als optie van de opdrachtregel.
- **Wie:** wie de opdracht draait (HAR-01).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** opdrachtregel `harvest.mjs:202-203`; `importeer` met `projecten` (`harvest.mjs:54`, `harvest.mjs:61-63`).
- **Regels:** de id's staan met komma's gescheiden; alleen cijfers tellen (`harvest.mjs:203`). Per project één lijst uit `/time_entries` met `project_id`, tegelijk opgehaald en samengevoegd (`harvest.mjs:62`). Gebruikers, klanten, taken, projecten en taken per project worden ook dan helemaal gelezen (`harvest.mjs:56-60`). Voorbeeld in het commentaar: `harvest.mjs:8`.
- **Gegevens:** zoals HAR-07.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De optie en de lijst | `harvest.mjs:202`, `harvest.mjs:62` |
