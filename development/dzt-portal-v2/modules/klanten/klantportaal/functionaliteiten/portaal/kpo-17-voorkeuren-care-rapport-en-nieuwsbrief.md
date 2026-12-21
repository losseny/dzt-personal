# KPO-17 Voorkeuren: hoe vaak het Care-rapport komt en de nieuwsbrief

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de klant kiest per lopend Care-contract of het rapport elke maand of elk kwartaal komt. De route kan ook de keuze voor de nieuwsbrief opslaan; die keuze staat niet op het scherm.
- **Stand in v1:** frequentie aan, achter de flag `klantportaal`. Nieuwsbrief: de route bestaat, het scherm toont hem niet (`klantportaal/scherm.js:489-490`); de nieuwsbrief zelf is niet gebouwd volgens de migratie (`migraties/1310-care-maand-en-mail.sql:36`).
- **Wie:** opslaan alleen rol `klant` (`klantportaal/routes.mjs:523`); de voorvertoning ziet het paneel alleen-lezen (`klantportaal/scherm.js:494`, `klantportaal/scherm.js:507`).
- **Schermen:** `/mijn#maintenance`, paneel Your preferences (`klantportaal/scherm.js:492-508`).
- **Routes, functie of taak:** `POST /api/mijnvoorkeur` (`klantportaal/routes.mjs:521-536`).
- **Regels:** `maanden` 1 of 3 en het contract moet van deze klant zijn (`klantportaal/routes.mjs:525-527`). Nieuwsbrief: `nooit`, `kwartaal` of `updates`, per account (`klantportaal/routes.mjs:530-533`). Een nieuwe frequentie geldt vanaf het volgende rapport (`klantportaal/routes.mjs:518`, `klantportaal/scherm.js:504`). Audit `klantportaal.voorkeur` met alleen ids en de keuze (`klantportaal/routes.mjs:528`, `klantportaal/routes.mjs:533`). Het scherm stuurt alleen gewijzigde contracten (`klantportaal/scherm.js:503`).
- **Gegevens:** schrijft `care_contract.rapport_maanden`, `gebruiker.nieuwsbrief`, `audit_event`.
- **Toets:** geen eigen kop gevonden in `klantportaal/toets.mjs` `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/mijnvoorkeur'` | `klantportaal/routes.mjs:521` |
| `voorkeuren` | `klantportaal/scherm.js:492` |
