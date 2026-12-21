# RGL-09 Signaal: een inkoopfactuur moet betaald

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een open inkoopfactuur die binnen een aantal kalenderdagen vervalt of al te laat is, wordt een signaal Betalen op Open met een link naar Inkoop. Bij meer dan vijf wordt het één rij met het aantal.
- **Stand in v1:** aan; regel `inkoop-verval` met `dagen: 5`, alleen voorstel (`regels/werkstromen.json:58-64`). `[gecontroleerd]`.
- **Wie:** het systeem; het signaal is voor de eigenaar.
- **Schermen:** Open, groep Signalen; link `#inkoop` (`regels/kern.mjs:103-104`).
- **Routes, functie of taak:** trigger `inkoop_verval` (`regels/kern.mjs:96-107`); bron `leesInkoop` (`regels/routes.mjs:45-46`).
- **Regels:**
  - Veld `dagen`: geheel 0 tot 30, verplicht (`regels/kern.mjs:97`). Nooit een melding (`regels/kern.mjs:97`).
  - De bron leest facturen die niet `betaald` zijn, geen creditnota, geen schaduw en met een vervaldatum (`regels/routes.mjs:45-46`).
  - Treffer als de vervaldatum binnen `dagen` ligt of al voorbij is (`regels/kern.mjs:100`).
  - Meer dan `INKOOP_MAX` (5): één rij met een sleutel uit een hash van de factuur-id's (`regels/kern.mjs:102-103`, `regels/kern.mjs:140`). Anders per factuur `inkoop:<id>` met leverancier en factuurnummer in de titel, zonder bedrag (`regels/kern.mjs:104-105`).
- **Gegevens:** leest `inkoopfactuur`.
- **Toets:** `regels/toets.mjs:52-63`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `TRIGGERS.inkoop_verval`, `leesInkoop`, `INKOOP_MAX` | `regels/kern.mjs:96`, `regels/routes.mjs:45`, `regels/kern.mjs:140` |
