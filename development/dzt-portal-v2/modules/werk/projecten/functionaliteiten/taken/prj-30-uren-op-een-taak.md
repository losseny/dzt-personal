# PRJ-30 Uren op een taak lezen

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een taak de uren die eraan hangen: wie, wanneer, hoe lang en de notitie, met het totaal. Alleen minuten, nooit een bedrag.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:972`).
- **Wie:** wie de taak mag zien, behalve een partner (`werk/projecten.mjs:972-973`).
- **Schermen:** Werk, taakvenster, blok Uren dat pas laadt bij openklappen (`urenBlok`, `werk/scherm.js:4293-4305`); het aantal uren per taak staat ook in de takenlijst (`werk/scherm.js:4110`, `werk/projecten.mjs:350`).
- **Routes, functie of taak:** `GET /api/projectstappen/:id/uren` (`werk/projecten.mjs:969-977`).
- **Regels:** de uren komen uit `projectstap_uur`; de koppeling legt de module Uren (zie [koppelingen](../../koppelingen.md)). Nieuwste eerst (`werk/projecten.mjs:974-975`).
- **Gegevens:** leest `projectstap_uur`, `uur`, `gebruiker`, `taak`.
- **Toets:** `urenapp/toets.mjs:854` (uren per taak, module Uren).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/projectstappen/:id/uren'` | `werk/projecten.mjs:971` |
| `urenBlok` | `werk/scherm.js:4295` |
