# WSC-02 Starten: account, rechten en naam

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij het openen haalt de schil het eigen account en de profielfoto's op, zet de naam van de app (Service of Projecten), bepaalt wat de gebruiker mag zien, start de offline-opslag, registreert de servicewerker, verwerkt een gedeeld bericht en tekent het eerste scherm.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** iedere ingelogde gebruiker.
- **Schermen:** alle; de titel van de app in de kop, de lade en de zijbalk (`.merknaam`, `werk/werk.html:415`, `werk/werk.html:417`).
- **Routes, functie of taak:** `GET /api/ik` en `GET /api/profielen` (`werk/scherm.js:5028`); de start staat in `werk/scherm.js:5026-5067`.
- **Regels:**
  - De naam is Projecten op `projecten.dztechnologies.dev` of met `?projecten` in het adres, anders Service (`werk/scherm.js:273-276`). De tabtitel wordt `DZT <naam>` (`werk/scherm.js:5037`).
  - Uit `/api/ik`: `schrijver` (Linear of het portaal), `alles` = `werk.gebruiken`, `beheer` = `werk.beheren`, `partner` = rol partner (`werk/scherm.js:5029-5033`); `baas` = `cc.eigenaar` (`werk/scherm.js:267`).
  - Mislukt `/api/profielen`, dan tonen de rondjes alleen initialen (`werk/scherm.js:5028`, `werk/scherm.js:1729`).
  - Daarna in deze volgorde: `OFFLINE.begin` met het account (`werk/scherm.js:5038`), `OFFLINE.zetAltijd` met `portaal_offline` (`werk/scherm.js:5040`), `dztOffline.na` en `dztOffline.wachtrijen` (`werk/scherm.js:5041-5042`), de servicewerker (`werk/scherm.js:5052-5053`), `ontvangDelen` (`werk/scherm.js:5054`), de luisteraars op het blad en op `hashchange` (`werk/scherm.js:5057-5065`) en `toon()` (`werk/scherm.js:5066`).
  - Mislukt `/api/ik` zonder verbinding, dan start de opslag met het laatst bekende account om een gedeeld bericht in de wachtrij te zetten; de pagina toont de fout met een link naar Wacht op verbinding (`werk/scherm.js:5043-5048`). Er wordt dan geen scherm getekend.
  - Tot `/api/ik` er is, staan Projecten, Tickets, Beheer, Wie doet wat en Dev verborgen in het menu (`werk/scherm.js:4952`).
- **Gegevens:** geen tabellen.
- **Toets:** geen toets gevonden voor de volgorde; `werk/toets-offline.mjs:135` (de start zonder verbinding met het vorige account).
- **Zekerheid:** `[gecontroleerd]`; wat `dztOffline.na` doet, is niet gelezen (`dzt-schil.js`, module schil).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De start | `werk/scherm.js:5026` |
| `OP_PROJECTEN`, `MERK` | `werk/scherm.js:273`, `werk/scherm.js:275` |
| De staat van het scherm (`ik`, `alles`, `beheer`, `partner`, `schrijver`) | `werk/scherm.js:266-271`, `werk/scherm.js:342` |
