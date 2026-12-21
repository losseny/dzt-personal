# HAR-16 De overstapcheck: route en uitkomst

**Module:** [Harvest en overstap](../harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één route die een lijst punten teruggeeft met per punt klaar of niet, een uitleg, voorbeelden en of het punt blokkeert. Het geheel is klaar als elk blokkerend punt klaar is. De route leest alleen.
- **Stand in v1:** aan; geen flag (`overstap.mjs:10-68`, `server.mjs:964`).
- **Wie:** `beheer.accounts` of `factuur.schrijven`; anders 403 (`overstap.mjs:13`). `factuur.schrijven` houdt alleen het account van de eigenaar (`server.mjs:322`, `server.mjs:524`).
- **Schermen:** het blok Overstap in Instellingen (HAR-19). Niet op de host van het portaal (`server.mjs:278-279`, `portaal/toets.mjs:39-43`).
- **Routes, functie of taak:** `GET /api/overstap` (`overstap.mjs:12`), via `maakOverstapRoutes` (`overstap.mjs:10`, `server.mjs:61`, `server.mjs:964`).
- **Regels:** elk punt heeft `id`, `titel`, `ok`, `uitleg`, `items` (hooguit de eerste tien), `aantal` (alle), `blokkeert` (standaard waar) en eventueel `bewerk` (hooguit veertig, met id en naam om meteen in te vullen) (`overstap.mjs:16-17`). Het antwoord is `{ klaar, punten }`; `klaar` is waar als elk punt met `blokkeert` ook `ok` is (`overstap.mjs:66`). De tien punten staan in HAR-17 en HAR-18. Volgens het commentaar blokkeert een punt als factureren zonder dat misgaat; de rest is advies (`overstap.mjs:2-3`).
- **Gegevens:** leest `instelling`, `klant`, `project`, `uur`, `tarief`, `care_contract`, `gebruiker`, `rit_doorbelasting`, `factuur_teller`, `harvest_factuur`.
- **Toets:** `toets.mjs:2676-2696`; `portaal/toets.mjs:41`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakOverstapRoutes`, `punt` | `overstap.mjs:10`, `overstap.mjs:17` |
