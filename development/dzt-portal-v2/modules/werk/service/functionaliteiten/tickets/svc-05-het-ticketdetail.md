# SVC-05 Het ticketdetail

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één ticket of dev-item met alles erbij: kop met Stand van zaken (SVC-06), In het kort (SVC-07), knoppen, omschrijving, bijlagen, werklog, uren, kennissuggesties, Care-contract, samenhang (ouder, onderdelen, relaties), oude sleutels, Wat we al weten, Troubleshoot en een open verzoek om een update.
- **Stand in v1:** achter `werk`. `[gecontroleerd]`.
- **Wie:** wie het item mag zien (SVC-01). Een stagiair ziet van andere items alleen sleutel en status (`werk/routes.mjs:337`). Het Care-contract alleen met `factuur.lezen` (`werk/routes.mjs:341`).
- **Schermen:** `#<sleutel>` of `#id/<n>` (`werk/scherm.js:998-1080`). Een sleutel van een overgenomen projecttaak stuurt door naar het project (`werk/scherm.js:1000-1003`).
- **Routes, functie of taak:** `GET /api/werk/:id` (`werk/routes.mjs:317-404`); het scherm haalt ook `GET /api/werk/:id/kennis` (SVC-25), `GET /api/werk/:id/troubleshoot` (SVC-27) en `GET /api/werk/:id/weten` (module Vraag DZT) (`werk/scherm.js:1012`, `werk/scherm.js:1288`).
- **Regels:** het werklog toont alle `werkbericht`-regels op tijd (`werk/routes.mjs:321-322`). Uren komen uit `werk_uur` met totaal (`werk/routes.mjs:326-327`, `werk/routes.mjs:401`). Het Care-contract: dat van het project, of zonder project dat van de klant als die er precies één lopend heeft (`werk/routes.mjs:338-347`). Een taak uit Linear is alleen-lezen archief en wijst naar de projectstap met hetzelfde `linear_id` (`werk/routes.mjs:390`, `werk/scherm.js:1042-1043`). `mijn_dzt` zegt of de klant het ticket in Mijn DZT kan lezen: team, soort ticket, klant, `klant_ziet`, vlag `klantportaal` en een actief klantaccount, ook via de integrator (`werk/routes.mjs:393-394`). De link naar Linear wordt gebouwd uit de sleutel (`werk/routes.mjs:396`). Links naar binnengehaalde bijlagen worden omgezet naar de eigen route (`werk/routes.mjs:334-335`, `werk/routes.mjs:396-399`). Markdown wordt als DOM opgebouwd, nooit als HTML (`werk/scherm.js:223-259`). Zolang Linear schrijft, staat er "Status, toewijzing en opmerkingen wijzig je nog in Linear" (`werk/scherm.js:1044`).
- **Gegevens:** leest `werkitem`, `werkbericht`, `werkrelatie`, `werk_alias`, `werk_uur`, `uur`, `taak`, `werkbijlage`, `werkbijlage_item`, `care_contract`, `apparaat`, `apparaat_melding`, `projectdoc`, `werk_uitleg`, `projectstap`, `klant_toegang`, `opmerking_foto`, `werk_antwoord`, `werk_updatevraag`, mailtabellen.
- **Toets:** `werk/toets.mjs`; `werk/toets-service.mjs`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/werk/:id'`, `mailVan` | `werk/routes.mjs:317`, `werk/routes.mjs:51` |
| `detail` | `werk/scherm.js:998` |
| `md`, `mdInline` | `werk/scherm.js:239`, `werk/scherm.js:226` |
