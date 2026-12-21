# KLA-21 Rapport-PDF openen

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de PDF van een rapport openen of downloaden, met een bestandsnaam uit titel en datum.
- **Stand in v1:** aan, zonder flag (`klanten/documenten.mjs:79-84`). `[gecontroleerd]`.
- **Wie:** elk account behalve het agent-account (`klanten/documenten.mjs:80`), met het zicht van KLA-23 (`klanten/documenten.mjs:81`). Op het portaal alleen de eigenaar, voor een rapport bij een meeting op Home (`server.mjs:288`).
- **Schermen:** Command `#klant/<id>` (`app.js:8920`), Voorbereiden (`app.js:2515`). Het team opent rapporten via KLA-24.
- **Routes, functie of taak:** `GET /api/documenten/:id/pdf` (`klanten/documenten.mjs:79`), `pdfNaam` (`klanten/documenten.mjs:35-37`).
- **Regels:** 404 als het rapport niet bestaat of niet zichtbaar is (`klanten/documenten.mjs:82`); de bestandsnaam alleen uit letters, cijfers, punt, liggend streepje en koppelteken, tot 80 tekens (`klanten/documenten.mjs:35`). `pdfNaam` wordt ook gebruikt voor een bijlage bij een mailconcept (`klanten/documenten.mjs:36`, `mail/routes.mjs:22`).
- **Gegevens:** leest `klant_document`, `project` (zicht).
- **Toets:** `klanten/toets-documenten.mjs:90`, `klanten/toets-documenten.mjs:107`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/documenten/:id/pdf'`, `pdfNaam` | `klanten/documenten.mjs:79`, `klanten/documenten.mjs:37` |
