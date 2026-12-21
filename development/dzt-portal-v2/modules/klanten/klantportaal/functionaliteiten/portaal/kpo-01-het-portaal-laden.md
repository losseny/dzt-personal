# KPO-01 Het portaal laden: alles in één verzoek

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Mijn DZT haalt alles voor één klant in één keer op: projecten, acties, tickets met berichten, offertes, orders met zendingen, onderhoud, documenten, links, logins, facturen, contact, oplevering, voortgang, beveiligingsupdates, apparaten, tekeningen en kabels. Het scherm tekent daarna elke pagina uit dat ene antwoord.
- **Stand in v1:** achter de flag `klantportaal` (false, `migraties/1189-klantportaal.sql:72`); uit geeft 404 voor iedereen (`klantportaal/routes.mjs:228`).
- **Wie:** een klantaccount (rol `klant`) voor zijn eigen klant; de eigenaar en een meekijker van het team als voorvertoning (zie KPO-02 en KPO-03).
- **Schermen:** `/mijn` (`klantportaal/mijn.html`, script `/mijn.js` = `klantportaal/scherm.js`, `server.mjs:1236`); op de host `mijn.dztechnologies.dev` is `/` dezelfde schil (`server.mjs:1567`, `server.mjs:1577`).
- **Routes, functie of taak:** `GET /api/mijn` (`klantportaal/routes.mjs:250-388`); `laad` in het scherm (`klantportaal/scherm.js:761-768`).
- **Regels:** tickets alleen met `klant_ziet` en niet `dubbel`, hooguit 60, open eerst (`klantportaal/routes.mjs:257-258`). Offertes alleen uitgegeven versies, hooguit 60 (`klantportaal/routes.mjs:267-271`). Orders: een offerte met akkoord of PO, niet afgewezen of vervallen, hooguit 40 (`klantportaal/routes.mjs:273-277`). Documenten alleen `zicht = 'openbaar'`, een opleverrapport alleen getekend, hooguit 100, van een titel met " v2" en hoger alleen de nieuwste (`klantportaal/routes.mjs:309-310`, `klantportaal/routes.mjs:100-104`). Voortgang alleen met de flag `voortgang` (`klantportaal/routes.mjs:365`). Het scherm haalt de stand opnieuw op als de klant na meer dan vijf minuten terugkomt op het tabblad en niets aan het typen is (`klantportaal/scherm.js:771-775`). Bij 404 zegt het scherm dat er geen portaal voor dit account is; bij een andere fout staat er een knop Try again (`klantportaal/scherm.js:763-767`). Alle tekst op het scherm is Engels (`klantportaal/scherm.js:3`).
- **Gegevens:** leest `klant`, `project`, `werkitem`, `werkbericht`, `gebruiker`, `offerte`, `offerte_versie`, `offerte_web`, `zending`, `care_contract`, `werk_terugkerend`, `factuur`, `klant_document`, `oplevering`, `projectstap`, `projectfase`, `projectstap_opmerking`, `projectdoc`, `apparaat`, `apparaat_melding`, `projectdoc_vervanging`, `projectdoc_tekening`, `projectdoc_pin`, `projectdoc_kabel`, `klant_toegang`, `rol_permissie`.
- **Toets:** `klantportaal/toets.mjs:154` (wat de klant ziet en nooit ziet), `klantportaal/toets.mjs:138` (de vlag uit).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/mijn'` | `klantportaal/routes.mjs:250` |
| `laatsteVersies` | `klantportaal/routes.mjs:100` |
| `laad`, `teken`, `SCHERM` | `klantportaal/scherm.js:761`, `klantportaal/scherm.js:753`, `klantportaal/scherm.js:752` |
