# PDO-09 De schakelaar van de documentatiemap zetten

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de server de stand van de automatische documentatiemap lezen of op `uit`, `schaduw` of `aan` zetten.
- **Stand in v1:** aan als opdracht `npm run docmap -- stand|uit|schaduw|aan` (`package.json:36`, `docmap/cli.mjs:1-13`). `[gecontroleerd]`.
- **Wie:** wie op de server de opdracht draait; de opdracht opent de database met de rol `eigenaar` (`docmap/cli.mjs:6`).
- **Schermen:** geen scherm; de opdrachtregel.
- **Routes, functie of taak:** `zetSchakelaar` en `standVanSchakelaar` (`docmap/docmap.mjs:93-106`).
- **Regels:** de eerste keer dat de stand niet `uit` is, wordt `vanaf_id` het hoogste project-id op dat moment; alleen projecten daarna gaan vanzelf (`docmap/docmap.mjs:98-104`). `vanaf_id` blijft daarna staan, ook na `uit` (`docmap/docmap.mjs:102`). Een onbekende opdracht geeft de uitleg en exitcode 1 (`docmap/cli.mjs:8`).
- **Gegevens:** schrijft `instelling` met de sleutel `project_docmap`.
- **Toets:** `docmap/toets.mjs:72`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zetSchakelaar`, `docmap/cli.mjs` | `docmap/docmap.mjs:99`, `docmap/cli.mjs:10` |
