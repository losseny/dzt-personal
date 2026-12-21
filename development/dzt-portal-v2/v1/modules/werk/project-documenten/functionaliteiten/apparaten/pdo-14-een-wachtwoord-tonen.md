# PDO-14 Een wachtwoord tonen

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het opgeslagen wachtwoord van een apparaat of toegangsregel op een klik ontsleutelen en tonen, met kopiëren.
- **Stand in v1:** aan (`werk/projectdoc.mjs:395-401`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken` of de partner van het project (`werk/projectdoc.mjs:396`, `server.mjs:343`, `werk/toets-partner.mjs:14`).
- **Schermen:** Werk: knop Toon in het apparaatprofiel (`werk/scherm.js:3049-3054`) en Toon wachtwoord bij Inloggen op afstand (`werk/scherm.js:2597-2601`, `werk/scherm.js:2617`).
- **Routes, functie of taak:** `POST /api/projectdocrij/:id/wachtwoord` (`werk/projectdoc.mjs:395`).
- **Regels:** zonder wachtwoord 404 (`werk/projectdoc.mjs:398`). Elke keer een audit `projectdoc.wachtwoord` zonder de waarde (`werk/projectdoc.mjs:399`). Ontsleutelen met de context `projectdoc:<project>`, zodat een envelop van een ander project niet opengaat (`werk/projectdoc.mjs:45`, `werk/projectdoc.mjs:400`). De kluis is `createVault` uit de mailmodule met het geheim `mail-sleutel` (`werk/projectdoc.mjs:7`, `werk/projectdoc.mjs:48-56`, `server.mjs:1066`). Deze route krijgt geen bon in `command_receipt` (`server.mjs:1137`). De route wordt nooit op het toestel bewaard en wacht nooit zonder verbinding (`werk/offline.js:42`).
- **Gegevens:** leest `projectdoc`; schrijft `audit_event`.
- **Toets:** `werk/toets-projectdoc.mjs:73`, `werk/toets-projectdoc.mjs:91`, `werk/toets-projectdoc.mjs:449`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/projectdocrij/:id/wachtwoord'`, `maakKluis`, `context` | `werk/projectdoc.mjs:395`, `werk/projectdoc.mjs:48`, `werk/projectdoc.mjs:45` |
