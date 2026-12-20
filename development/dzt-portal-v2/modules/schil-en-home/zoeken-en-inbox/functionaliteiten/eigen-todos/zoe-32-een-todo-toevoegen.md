# ZOE-32 Een todo toevoegen

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker zet een nieuwe todo op zijn privélijst, met of zonder datum.
- **Stand in v1:** aan.
- **Wie:** de eigen kring (`eigentodo/routes.mjs:22`).
- **Schermen:** het formulier bovenaan het paneel Mijn todo's op Home (`portaal/portaal.js:1005-1011`).
- **Routes, functie of taak:** `POST /api/eigentodo` (`eigentodo/routes.mjs:32-39`); de keuring in `keurTodo(b, true)` (`eigentodo/routes.mjs:13-19`).
- **Regels:**
  - De tekst is verplicht en na het weghalen van spaties aan de randen 1 tot 300 tekens, anders 400 "todo: 1 tot 300 tekens" (`eigentodo/routes.mjs:15`). De tabel dwingt hetzelfde af (`migraties/1130-eigen-todo.sql:7`).
  - De deadline is leeg of een geldige datum JJJJ-MM-DD, anders 400 (`eigentodo/routes.mjs:16`).
  - Hooguit 200 open todo's per persoon, anders 409 (`eigentodo/routes.mjs:37`).
  - Eén schrijver per persoon tegelijk: een slot in de database op de naam `eigentodo` en het id van de gebruiker, tot het eind van de transactie, zodat twee gelijktijdige verzoeken de grens niet samen passeren (`eigentodo/routes.mjs:35-36`).
  - Het antwoord is de nieuwe todo (`eigentodo/routes.mjs:38`).
  - Er komt geen regel in de audit (`eigentodo/routes.mjs:32-39`).
  - Een POST vraagt van de server een `Idempotency-Key`; het antwoord wordt bij die sleutel bewaard in `command_receipt` (`server.mjs:1138-1140`, `server.mjs:1166`). `/api/eigentodo` staat niet in `ZONDER_BON` (`server.mjs:1116`). Zie [knelpunten](../../knelpunten.md), punt 1.
  - Het scherm slaat één keer op, ook bij een dubbele klik of dubbele Enter: de knop gaat uit tijdens het opslaan (`portaal/portaal.js:1008-1010`).
- **Gegevens:** schrijft `eigen_todo`.
- **Toets:** `eigentodo/toets.mjs` (regels 23-28, 36-39).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `POST /api/eigentodo` | `eigentodo/routes.mjs:32` |
| `keurTodo` | `eigentodo/routes.mjs:13` |
| Het slot per persoon | `eigentodo/routes.mjs:36` |
| De grens van 200 | `eigentodo/routes.mjs:37` |
| Tabel `eigen_todo` | `migraties/1130-eigen-todo.sql:4-12` |
