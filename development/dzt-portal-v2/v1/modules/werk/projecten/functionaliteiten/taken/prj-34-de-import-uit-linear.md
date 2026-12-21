# PRJ-34 De import van projecttaken uit Linear

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gespiegelde PRO-taken uit Linear (werkitem soort taak met een project) worden projectstap, op `linear_id`. Te herhalen: een bestaande taak krijgt de velden van Linear; een geannuleerde of dubbele taak gaat weg.
- **Stand in v1:** dicht zodra de vlag `werk.schrijver` aan staat: dan gooit de functie een fout (`werk/projecttaken.mjs:57-59`). De vlag begint uit (`migraties/1091-werk-schrijver.sql:6`).
- **Wie:** wie het script draait; geen route.
- **Schermen:** geen scherm; `npm run werk -- taken import` (`scripts/werk.mjs:129`).
- **Routes, functie of taak:** `importUitLinear` (`werk/projecttaken.mjs:56-103`).
- **Regels:** alles in één transactie (`werk/projecttaken.mjs:63`, `werk/projecttaken.mjs:100-102`); alleen taken van projecten die niet afgerond zijn (`werk/projecttaken.mjs:66`); de status van Linear wordt omgezet, geannuleerd en dubbel horen er niet bij (`werk/projecttaken.mjs:31`, `werk/projecttaken.mjs:72-75`); een fase die DZT gaf blijft als Linear er geen heeft (`werk/projecttaken.mjs:76`); nummers hooguit 999 (`werk/projecttaken.mjs:83`, `werk/projecttaken.mjs:91`). Audit `projecttaak.import` met tellingen (`werk/projecttaken.mjs:99`).
- **Gegevens:** leest `werkitem`, `project`; schrijft `projectstap`, `projectstap_weg`, `audit_event`.
- **Toets:** `werk/toets.mjs:988`, `werk/toets.mjs:1411`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `importUitLinear`, `UIT_LINEAR` | `werk/projecttaken.mjs:56`, `werk/projecttaken.mjs:31` |
