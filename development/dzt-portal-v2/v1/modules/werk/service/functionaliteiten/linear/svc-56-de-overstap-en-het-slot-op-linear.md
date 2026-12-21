# SVC-56 De overstap en het slot op Linear

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de overstapdag: één laatste volle import van alle teams, de SER-nummering op het hoogste nummer en `werk.schrijver` aan, in één transactie. Daarna weigert het slot elke GraphQL-mutation van het portaal naar Linear; lezen blijft werken.
- **Stand in v1:** de overstap alleen met de hand (`npm run werk -- overstap`), nooit door de server (`werk/spiegel.mjs:397-398`, `werk/OVERSTAP.md:22-31`). Het slot staat altijd op het `linear`-object van de server en volgt `werk.schrijver` (`server.mjs:1715-1716`, `werk/spiegel.mjs:30-36`). `[gecontroleerd]`.
- **Wie:** wie het script draait; geen route.
- **Schermen:** geen. Zolang Linear schrijft, toont de schil dat status en toewijzing in Linear wijzigen (`werk/scherm.js:343`, `werk/scherm.js:1044`).
- **Routes, functie of taak:** `overstap` (`werk/spiegel.mjs:399-417`); `linearSlot` (`werk/spiegel.mjs:30-36`); het commando in `scripts/werk.mjs:175` (module uitrol-en-bewaking).
- **Regels:** met `werk` uit of `werk.schrijver` al aan gebeurt niets (`werk/spiegel.mjs:400-401`). Is de import niet compleet, dan blijft alles zoals het was (`werk/spiegel.mjs:402-403`). `werk_ser` op het hoogste SER-nummer, ook uit `werk_alias`; `overstap_op` = de start van die import (`werk/spiegel.mjs:407-411`). Het antwoord telt per soort en status (`werk/spiegel.mjs:414`). Het slot: een body met een query die met `mutation` begint, geeft 409 "Linear is sinds de overstap alleen-lezen; doe dit in DZT Service." (`werk/spiegel.mjs:31-34`). `werk/OVERSTAP.md` noemt welke schrijvers zo omgezet zijn en welke buiten het portaal niet afgedekt zijn (`werk/OVERSTAP.md:33-49`).
- **Gegevens:** schrijft `werk_spiegel` (`overstap_op`), `feature_flag`, sequence `werk_ser`.
- **Toets:** `werk/toets-service.mjs` (geen van de handelingen roept Linear aan) `[onbekend]` of de overstap zelf getoetst wordt.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `overstap`, `linearSlot`, `SCHRIJVER_VLAG` | `werk/spiegel.mjs:399`, `werk/spiegel.mjs:30`, `werk/spiegel.mjs:22` |
| het `linear`-object | `server.mjs:1716` |
| de tabel van schrijvers | `werk/OVERSTAP.md:35-46` |
