# KLA-24 Rapport openen via de klantkaart van het team

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een rapport van een klant of een van zijn eindklanten openen als PDF, of als webpagina met een balk (Bewerken, Opslaan, Print of PDF, Kopieer link) als het rapport uit HTML komt.
- **Stand in v1:** achter de flag `werk`: zonder die flag geeft de route 404 (`klanten/team.mjs:66-69`, `klanten/team.mjs:243`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken`, of `werk.eigen` voor een klant met eigen open werk; nooit het agent-account (`klanten/team.mjs:67`, `klanten/team.mjs:74-84`); met het zicht van KLA-23 (`klanten/team.mjs:246`).
- **Schermen:** portaal `/werk#klant/<id>`, Rapporten en Pakbonnen (`werk/scherm.js:741`, `werk/scherm.js:849-850`); het vak Reports bij een project met de link Webpagina (`werk/scherm.js:3638`, `werk/scherm.js:3647`).
- **Routes, functie of taak:** `GET /api/werkklant/:id/document?d=<id>` en `&vorm=web` (`klanten/team.mjs:242-256`), `bewerkPagina` (`klanten/team.mjs:43-61`).
- **Regels:** `d` is een id (`klanten/team.mjs:244-245`); het rapport hoort bij deze klant of een eindklant, anders 404 (`klanten/team.mjs:246-248`); `vorm=web` zonder HTML geeft 404 (`klanten/team.mjs:250`); de webpagina heeft een eigen nonce per verzoek en een CSP zonder verbindingen naar buiten en zonder frames (`klanten/team.mjs:251-253`); de knoppen Bewerken en Opslaan alleen als KLA-25 mag (`klanten/team.mjs:45`, `klanten/team.mjs:252`); de balk print niet mee (`klanten/team.mjs:50`); de PDF als bijlage met titel en datum (`klanten/team.mjs:255`).
- **Gegevens:** leest `klant_document`, `klant`, `project`.
- **Toets:** `klanten/toets.mjs:456`, `klanten/toets.mjs:461-480`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/werkklant/:id/document'`, `bewerkPagina` | `klanten/team.mjs:242`, `klanten/team.mjs:43` |
