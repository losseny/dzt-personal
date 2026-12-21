# ORD-28 Het PO-formulier op een inkooptaak

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op een inkooptaak opent het team een formulier waarin leverancier, artikelen en aantallen al klaarstaan uit de taak; het team vult het offertenummer van de leverancier, de gewenste leverdatum, de taal, het afleveradres en een opmerking in.
- **Stand in v1:** achter de flag `werk`, beginwaarde false (`inkooporder/inkooporder.mjs:119`, `migraties/1020-werk.sql:135`). `[gecontroleerd]`.
- **Wie:** het team, zoals ORD-27.
- **Schermen:** `/inkooporder#stap/<id>` (`inkooporder/scherm.js:27-76`); de knop PO maken op een taak met orderstatus in Werk, niet voor een stagiair (`werk/scherm.js:4257`). Bij een afgerond project alleen de tekst "Het project is afgerond." (`inkooporder/scherm.js:65`).
- **Routes, functie of taak:** `GET /api/inkoopordertaak/:id` (`inkooporder/inkooporder.mjs:137-145`); `leverancierUit` (`inkooporder/inkooporder.mjs:42-46`); `artikelenUit` (`inkooporder/inkooporder.mjs:33-39`).
- **Regels:**
  - Alleen een projecttaak met een orderstatus, anders 404 (`inkooporder/inkooporder.mjs:139-140`).
  - Leverancier: het veld Leverancier uit de tabel in de omschrijving, anders de naam uit de titel "Inkoop: <naam> (…)", niet "leverancier kiezen"; hooguit 200 tekens (`inkooporder/inkooporder.mjs:42-46`).
  - Artikelen: regels "- 3x CODE · naam" uit de omschrijving, hooguit 200 (`inkooporder/inkooporder.mjs:33-39`, `inkooporder/inkooporder.mjs:26`); zonder artikelen begint het formulier met één lege regel (`inkooporder/scherm.js:30`).
  - Het kantooradres komt uit de instelling `bedrijf` (`inkooporder/inkooporder.mjs:125`, `inkooporder/inkooporder.mjs:141-143`); kiest het team Ander adres, dan toont het formulier een waarschuwing dat een adres bij de klant de klant tegenover de leverancier noemt (`inkooporder/scherm.js:42-45`).
  - Leverdatum niet voor vandaag; taal Nederlands of Engels (`inkooporder/scherm.js:40-41`).
  - Ook de PO's van deze taak met Intrekken (`inkooporder/inkooporder.mjs:144`, `inkooporder/scherm.js:75`).
- **Gegevens:** leest `projectstap`, `project`, `klant`, `instelling`, `inkooporder`, `gebruiker`.
- **Toets:** `inkooporder/toets.mjs:75-86`, `inkooporder/toets.mjs:9-34` (puur).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/inkoopordertaak/:id'`, `STAP`, `artikelenUit`, `leverancierUit`, `stap` (scherm) | `inkooporder/inkooporder.mjs:137`, `inkooporder/inkooporder.mjs:120`, `inkooporder/inkooporder.mjs:33`, `inkooporder/inkooporder.mjs:42`, `inkooporder/scherm.js:27` |
