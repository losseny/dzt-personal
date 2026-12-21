# RGL-06 Signaal: een Care-contract loopt af

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een Care-contract dat binnen een aantal dagen afloopt en geen vervolgcontract op hetzelfde project heeft, wordt een signaal op Open.
- **Stand in v1:** aan; regel `care-verloopt` met `dagen: 60`, alleen voorstel (`regels/werkstromen.json:30-36`). `[gecontroleerd]`.
- **Wie:** het systeem; het signaal is voor de eigenaar.
- **Schermen:** Open, groep Signalen; link `#klant/<klant_id>` (`regels/kern.mjs:70`).
- **Routes, functie of taak:** trigger `care_verloopt` (`regels/kern.mjs:66-72`); bron `leesCare` (`regels/routes.mjs:25-27`).
- **Regels:**
  - Veld `dagen`: geheel 7 tot 180, verplicht (`regels/kern.mjs:67`). Nooit een melding: de klantnaam staat in de titel (`regels/kern.mjs:67`, `regels/kern.mjs:70`).
  - De bron leest contracten met `tot` tussen vandaag en vandaag plus `CARE_MAX_DAGEN` (180) zonder contract op hetzelfde project dat na `tot` begint (`regels/routes.mjs:25-27`, `regels/kern.mjs:158`).
  - Treffer als `tot` op of na vandaag ligt en binnen `dagen` (`regels/kern.mjs:69`). Sleutel `care:<id>`.
- **Gegevens:** leest `care_contract`, `klant`.
- **Toets:** `regels/toets.mjs:25-29` (keuring), `regels/toets.mjs:70`, `regels/toets.mjs:147` (elke trigger tegen de CHECKs van `regel_treffer`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `TRIGGERS.care_verloopt`, `leesCare` | `regels/kern.mjs:66`, `regels/routes.mjs:25` |
