# KNS-13 Kansen zoeken en filteren

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de lijst van kansen, alle of per klant (ook als partner), per project, per fase, alleen open, of op een zoekterm in de naam van de kans, de klant, de partner of het documentnummer. Per klant komen de klant zelf en zijn projecten mee.
- **Stand in v1:** aan voor de eigenaar; voor anderen achter de flag `sales.eigen_pipeline` (beginwaarde false, `migraties/006-koppelingen-en-flags.sql:9`; `salesdb/kansen.mjs:258`). `[gecontroleerd]`.
- **Wie:** de eigenaar (`cc.eigenaar` en het adres van de eigenaar) altijd; een ander alleen met de flag `sales.eigen_pipeline` aan en het recht `deal.lezen` (lezen) of `deal.schrijven` (schrijven); nooit het agent-account (`salesdb/kansen.mjs:255-260`). `schrijven` in het antwoord zegt of de vrager mag schrijven (`salesdb/kansen.mjs:287`).
- **Schermen:** het klantdossier in DZT Sales (KNS-23); de kaart Kansen in Werk en `/#kansen` op het portaal (KNS-24).
- **Routes, functie of taak:** `GET /api/kansen?klant=&project=&fase=&open=1&q=` (`salesdb/kansen.mjs:278-295`); de lezing `leesRijen` met `SELECT` (`salesdb/kansen.mjs:80-89`, `salesdb/kansen.mjs:123-125`).
- **Regels:** `klant` en `project` zijn een id van 1 tot 9 cijfers; `fase` een van de zes fases; `q` hooguit 100 tekens, met `%`, `_` en de backslash ontsnapt (`salesdb/kansen.mjs:282-286`). `open=1` = niet Closed of Lost (`salesdb/kansen.mjs:285`). Een onbekende klant geeft 404 (`salesdb/kansen.mjs:290-291`). Per kans de eerstvolgende open actie (vroegste deadline, dan oudste) als volgende actie en opvolgdatum (`salesdb/kansen.mjs:89`). Het e-mailadres gaat niet mee, alleen `heeftEmail`; de waarde in euro's (`salesdb/kansen.mjs:91-104`).
- **Gegevens:** leest `deal`, `klant`, `project`, `gebruiker`, `deal_actie`, `externe_ref`.
- **Toets:** `salesdb/toets-kansen.mjs:54` (G: rechten), `salesdb/toets-kansen.mjs:119` (eindklant en partner).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/kansen'`, `poort`, `leesRijen`, `SELECT`, `naarKans` | `salesdb/kansen.mjs:278`, `salesdb/kansen.mjs:255`, `salesdb/kansen.mjs:123`, `salesdb/kansen.mjs:80`, `salesdb/kansen.mjs:92` |
