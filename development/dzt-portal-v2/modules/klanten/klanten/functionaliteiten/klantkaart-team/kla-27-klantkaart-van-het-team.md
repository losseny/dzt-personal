# KLA-27 Klantkaart van het team

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de klantkaart in het portaal met een vaste lijst velden: kop met logo, plaats, sector en Care, tegels (tickets, projecten, documentatie, laatste contact, offertes, contactpersonen, Care), Wat doen ze, contactpersonen, Care, gepland onderhoud, eindklanten, lopende projecten met fase, documentatie, open tickets en taken met toewijzen en sluiten, rapporten, pakbonnen, kansen en offertes zonder bedrag. Nooit bedragen, facturen, deals, inkoop, het dossier, notities of mail.
- **Stand in v1:** achter de flag `werk` (`klanten/team.mjs:66-69`, `klanten/team.mjs:111`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken` alle klanten; een stagiair (`werk.eigen`) alleen een klant of integrator waar hij eigen open werk heeft en daarvan alleen zijn eigen tickets en taken (`klanten/team.mjs:74-84`, `klanten/team.mjs:126`, `klanten/team.mjs:130`); nooit het agent-account (`klanten/team.mjs:67`).
- **Schermen:** portaal `/werk#klant/<id>` (`klantKaart`, `werk/scherm.js:735-921`). Via de teamkoppeling `klant_kaart` (`urenmcp/mcp.mjs:1406`, `urenmcp/mcp.mjs:441-446`). Command opent op het portaal deze kaart in plaats van zijn eigen lijst (`app.js:8854`).
- **Routes, functie of taak:** `GET /api/werkklant/:id` (`klanten/team.mjs:110-201`).
- **Regels:** het antwoord wordt veld voor veld opgebouwd, nooit "alles behalve" (`klanten/team.mjs:4-6`); Care alleen of er een loopt en tot wanneer (`klanten/team.mjs:117-118`); tickets zonder omschrijving (`klanten/team.mjs:121-127`); offertes zonder bedrag, alleen met een project van deze klant, niet voor een stagiair en niet voor een klant via een integrator (`klanten/team.mjs:132-136`); van meetings alleen de datum van de laatste gedeelde (`klanten/team.mjs:137-139`); projectdocumentatie als aantallen per soort en documenten met naam en link, nooit IP of login, niet voor een stagiair (`klanten/team.mjs:140-144`); het team om toe te wijzen alleen voor wie alles ziet (`klanten/team.mjs:145-146`); gepland onderhoud met titel, ritme en de volgende datum (`klanten/team.mjs:147-149`, `klanten/team.mjs:197`); van een Notion-project alleen naam, status, fase en links (`klanten/team.mjs:160-161`); contactpersonen zonder notities en zonder automatische afzenders (`klanten/team.mjs:180-182`); eindklanten alleen via `klant.via_klant_id` (`klanten/team.mjs:25`, `klanten/team.mjs:115`). Het scherm ververst elke 60000 ms, niet bij een open venster of tijdens typen (`werk/scherm.js:909-914`); toewijzen en sluiten alleen met de schrijver op het portaal (`werk/scherm.js:813`); de melding Geen servicecontract (`werk/scherm.js:917`).
- **Gegevens:** leest `klant`, `project`, `care_contract`, `klant_document`, `werkitem`, `projectstap`, `gebruiker`, `offerte`, `notitie`, `projectdoc`, `werk_terugkerend` en de klantgegevens van KLA-10; `projectStanden` van de module Projecten (`klanten/team.mjs:151`).
- **Toets:** `klanten/toets.mjs:418-455`, `klanten/toets.mjs:485-500`.
- **Zekerheid:** `[gecontroleerd]`. Kansen (`/api/kansen`), het mailblok en de knoppen voor tickets op deze kaart horen bij andere modules; zie [koppelingen](../../koppelingen.md).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/werkklant/:id'`, `klantVoor` | `klanten/team.mjs:110`, `klanten/team.mjs:74` |
| `klantKaart` | `werk/scherm.js:735` |
