# PDO-42 Een documentatiesheet importeren

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** eenmalig een documentatiesheet (als CSV uit Google Sheets) in de documentatie van een project zetten: servers, clients, camera's, controllers, intercom en spares, met logins en wachtwoorden in de kluis.
- **Stand in v1:** aan als opdracht `npm run projectdoc:import -- <project-id> <sheet.csv> <gebruiker-id>` op de server (`package.json:187`, `werk/projectdoc-import.mjs:1-3`). Geen route en geen scherm. `[gecontroleerd]`.
- **Wie:** wie op de server de opdracht draait; de audit staat op naam van de opgegeven gebruiker (`werk/projectdoc-import.mjs:9`, `werk/projectdoc-import.mjs:27`).
- **Schermen:** geen scherm; de opdrachtregel.
- **Routes, functie of taak:** `werk/projectdoc-import.mjs`; `rijenUitSheet` (`werk/projectdoc.mjs:805-835`), `parseCsv` (`werk/projectdoc.mjs:837-846`).
- **Regels:** weigert als het project al documentatie heeft (`werk/projectdoc-import.mjs:16`). Alles in één transactie; een foute rij noemt zijn nummer en draait alles terug (`werk/projectdoc-import.mjs:14-23`, `werk/projectdoc-import.mjs:32`). Elke rij door `keurRij`; wachtwoord hooguit 200 tekens (`werk/projectdoc-import.mjs:21-22`). De sheet wordt herkend aan kopregels die beginnen met `node`, `device name` of `name` met `ip` in de vierde kolom; de kolommen staan op vaste plekken (`werk/projectdoc.mjs:813-831`). Rijen met minder dan drie gevulde cellen vallen weg (`werk/projectdoc.mjs:811`). "n/a" en "to be filled in" tellen als leeg wachtwoord (`werk/projectdoc.mjs:815`). Een camera die in Milestone aan staat en online is, krijgt stand `ok`, anders `check` (`werk/projectdoc.mjs:827`). Het commentaar noemt een sheet bij naam (`werk/projectdoc.mjs:804`, `werk/projectdoc-import.mjs:1`, namen niet overgenomen). De uitvoer toont alleen aantallen per soort (`werk/projectdoc-import.mjs:30-31`). Audit `projectdoc.nieuw` met bron `import` per rij (`werk/projectdoc-import.mjs:27`).
- **Gegevens:** schrijft `projectdoc`; leest `project`.
- **Toets:** `werk/toets-projectdoc.mjs:18`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `werk/projectdoc-import.mjs`, `rijenUitSheet`, `parseCsv` | `werk/projectdoc-import.mjs:9`, `werk/projectdoc.mjs:805`, `werk/projectdoc.mjs:837` |
